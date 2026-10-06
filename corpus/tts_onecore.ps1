# Offline Windows OneCore TTS batch synthesizer (no text leaves the machine).
# Input: UTF-8 TSV lines "<out_wav_path>\t<voice_substring>\t<ssml>". Writes RIFF WAV files.
param([Parameter(Mandatory = $true)][string]$Jobs)

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = [System.WindowsRuntimeSystemExtensions].GetMethods() |
    Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
                   $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' } |
    Select-Object -First 1

function Wait-Op($op, [Type]$resultType) {
    $task = $asTaskGeneric.MakeGenericMethod($resultType).Invoke($null, @($op))
    $task.Wait(-1) | Out-Null
    $task.Result
}

[Windows.Media.SpeechSynthesis.SpeechSynthesizer, Windows.Media.SpeechSynthesis, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.DataReader, Windows.Storage.Streams, ContentType = WindowsRuntime] | Out-Null

$synth = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$synth.Options.IncludeWordBoundaryMetadata = $true
$voices = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices

$done = 0
foreach ($line in [IO.File]::ReadAllLines($Jobs, [Text.Encoding]::UTF8)) {
    if (-not $line) { continue }
    $out, $voiceName, $ssml = $line.Split("`t", 3)
    $voice = $voices | Where-Object { $_.DisplayName -like "*$voiceName*" } | Select-Object -First 1
    if (-not $voice) { throw "voice not found: $voiceName" }
    $synth.Voice = $voice
    $stream = Wait-Op ($synth.SynthesizeSsmlToStreamAsync($ssml)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
    $size = [uint32]$stream.Size
    $reader = New-Object Windows.Storage.Streams.DataReader($stream.GetInputStreamAt(0))
    Wait-Op ($reader.LoadAsync($size)) ([uint32]) | Out-Null
    $bytes = New-Object byte[] $size
    $reader.ReadBytes($bytes)
    [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($out)) | Out-Null
    [IO.File]::WriteAllBytes($out, $bytes)
    $cues = foreach ($track in $stream.TimedMetadataTracks) {
        if ($track.Id -eq 'SpeechWord') {
            foreach ($cue in $track.Cues) { "{0}`t{1}" -f $cue.StartTime.TotalSeconds.ToString('F3', [Globalization.CultureInfo]::InvariantCulture), $cue.Text }
        }
    }
    [IO.File]::WriteAllLines("$out.words.tsv", [string[]]@($cues), (New-Object Text.UTF8Encoding($false)))
    $reader.Dispose(); $stream.Dispose()
    $done++
    if ($done % 200 -eq 0) { Write-Host "synthesized $done" }
}
Write-Host "DONE $done"
