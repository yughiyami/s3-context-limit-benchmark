idf_component_register(
    SRCS "main.c" "protocol.c" "features.c" "asr.cpp"
    INCLUDE_DIRS "."
    REQUIRES esp_driver_uart esp_driver_usb_serial_jtag esp_timer mbedtls esp_system esp_psram espressif__esp-dl
)
