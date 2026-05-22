# Research: sources/base-system/bluez/doc/btattach.rst

- Purpose: Man page for attaching serial UART-based Bluetooth controllers to BlueZ stack.
- Important symbols/config: Controller attach modes (`--bredr`, `--amp`), protocol selection (`h4`, `bcsp`, `3wire`, `h4ds`, `ll`, `ath3k`, `intel`, `bcm`, `qca`), baud rate, flow control.
- Dependencies: Correct UART transport wiring and protocol matching between host and controller firmware.
- Integration role: Hardware bring-up utility bridging raw serial transport into kernel Bluetooth subsystem.
- Risks: Protocol mismatch or wrong baud/flow control settings prevent controller initialization.
- Study notes: Validate chipset-specific protocol choice first; this tool is foundational for non-USB controller environments.
