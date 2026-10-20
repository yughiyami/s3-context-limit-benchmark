"""Phase F0: run Oído's file-mode firmware on the ESP32-S3 from Windows and measure real-time factor and WER.

Windows replacement for oido/esp32/tools/flash.sh + board_bench.py: builds nothing (run the idf.py build first),
packs model + LM + clips with Oído's mkimages.py, flashes with esptool, and reuses board_bench's own
capture() / parse() / wer_counts() so the numbers are read exactly as the authors read them.

  .venv/Scripts/python f0/board_f0.py --port COM9 --clips data/f0/board_clips.json --out results/f0/board_es.json
"""

import argparse
import json
import os
import subprocess
import sys
import time

OIDO = r"D:\proyectos\proyecto\third_party\oido"
TOOLS = os.path.join(OIDO, "esp32", "tools")
sys.path.insert(0, TOOLS)
import board_bench  # noqa: E402  (capture, parse, wer_counts)
import mkimages  # noqa: E402

LAYOUT = "nemo16lm"
BUILD = os.path.join(OIDO, "esp32", "firmware", "build_nemo16lm_file")
IMAGES = os.path.join(OIDO, "esp32", "build_images", "nemo16lm_file_win")


def esptool(port, *args, tries=4):
    """Windows sometimes keeps the port locked for a moment after the previous capture closed it: retry."""
    cmd = [sys.executable, "-m", "esptool", "--chip", "esp32s3", "-p", port, "-b", "921600", *args]
    for attempt in range(tries):
        if subprocess.run(cmd, stdout=subprocess.DEVNULL).returncode == 0:
            return
        print(f"esptool failed (attempt {attempt + 1}), retrying", flush=True)
        time.sleep(3 + 3 * attempt)
    raise subprocess.CalledProcessError(1, cmd)


def boot(port):
    """Boot the application. On the UART bridge a hard reset is enough; native USB needs a watchdog reset."""
    after = "watchdog-reset" if port.upper() != "COM9" else "hard-reset"
    subprocess.run([sys.executable, "-m", "esptool", "--chip", "esp32s3", "-p", port, "--after", after, "read-mac"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def pack(model, lm, batch):
    """model.bin / lm.bin / audio.bin via Oído's mkimages. Its --merge step shells out to 'esptool.py', which does
    not exist on Windows, so the parts are flashed one by one at the layout's offsets instead (see flash_all)."""
    cmd = [sys.executable, os.path.join(TOOLS, "mkimages.py"), model, IMAGES, "--layout", LAYOUT,
           "--wavs", *[c["path"] for c in batch], "--refs", *[c["ref"] for c in batch], "--lm", lm]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)


def flash_all(port):
    lay = mkimages.LAYOUTS[LAYOUT]
    esptool(port, "write-flash", "--flash-mode", "keep",
            "0x0", os.path.join(BUILD, "bootloader", "bootloader.bin"),
            "0x8000", os.path.join(BUILD, "partition_table", "partition-table.bin"),
            "0x10000", os.path.join(BUILD, "tinyasr_fw.bin"),
            hex(lay["MODEL"][0]), os.path.join(IMAGES, "model.bin"),
            hex(lay["LM"][0]), os.path.join(IMAGES, "lm.bin"),
            hex(lay["AUDIO"][0]), os.path.join(IMAGES, "audio.bin"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM9")
    ap.add_argument("--model", default=os.path.join(OIDO, "models", "oido_es.tnm"))
    ap.add_argument("--lm", default=os.path.join(OIDO, "models", "oido_es.tlm"))
    ap.add_argument("--clips", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--batch", type=float, default=22.0)
    ap.add_argument("--no_lm", action="store_true", help="flash an empty LM partition: greedy decoding")
    ap.add_argument("--limit", type=int, default=0, help="only the first N clips")
    a = ap.parse_args()
    if a.no_lm:
        a.lm = ""

    clips = json.load(open(a.clips, encoding="utf-8"))
    if a.limit:
        clips = clips[: a.limit]
    batches, cur, tot = [], [], 0.0
    for c in clips:
        if cur and tot + c["dur"] > a.batch:
            batches.append(cur)
            cur, tot = [], 0.0
        cur.append(c)
        tot += c["dur"]
    batches.append(cur)
    audio_off = mkimages.LAYOUTS[LAYOUT]["AUDIO"][0]

    results, mem, log = [], None, ""
    for bi, b in enumerate(batches):
        pack(a.model, a.lm, b)
        if bi == 0:
            flash_all(a.port)
        else:
            esptool(a.port, "write-flash", hex(audio_off), os.path.join(IMAGES, "audio.bin"))
        text = ""
        for attempt in range(3):
            boot(a.port)
            text = board_bench.capture(a.port, "DONE", 120 + 6.0 * sum(c["dur"] for c in b), boot_timeout=60)
            if "Calling app_main" in text or "UTT " in text:
                break
            print(f"batch {bi}: application did not start (attempt {attempt + 1})", flush=True)
        log += f"\n===== batch {bi} =====\n{text}"
        utts, m = board_bench.parse(text)
        mem = m or mem
        if len(utts) != len(b):
            print(f"batch {bi}: expected {len(b)} utterances, got {len(utts)}\n{text[-1500:]}", flush=True)
        for c, u in zip(b, utts):
            results.append(dict(c, **u))
            print(f"{os.path.basename(c['path'])} {c['dur']:5.1f}s RTF {u['rtf']:.2f}  "
                  f"{'==host' if c.get('host_hyp') == u.get('hyp') else '!=host'}", flush=True)
        time.sleep(0.5)

    report = {"model": os.path.basename(a.model), "clips": results, "min_free_psram_internal": mem}
    for key in ("hyp", "host_hyp"):
        e = n = 0
        for c in results:
            if c.get(key) is not None:
                d, k = board_bench.wer_counts(c["ref"], c[key])
                e, n = e + d, n + k
        report[f"wer_{key}"] = 100 * e / max(n, 1)
        report["words"] = n
        print(f"WER vs reference, {key}: {report[f'wer_{key}']:.2f}% ({n} words)")
    tot_a = sum(c["audio"] for c in results)
    report["rtf_mean"] = sum(c["rtf"] * c["audio"] for c in results) / max(tot_a, 1e-9)
    report["audio_s"] = tot_a
    print(f"TOTAL {tot_a:.1f} s audio, mean RTF {report['rtf_mean']:.3f}, board == host on "
          f"{sum(c.get('hyp') == c.get('host_hyp') for c in results)}/{len(results)}; min free PSRAM/internal {mem}")
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(report, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(a.out + ".log", "w", encoding="utf-8").write(log)


if __name__ == "__main__":
    main()
