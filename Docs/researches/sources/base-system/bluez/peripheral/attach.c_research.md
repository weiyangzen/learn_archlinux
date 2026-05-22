# sources/base-system/bluez/peripheral/attach.c

- Purpose: BR/EDR UART attachment helper that configures a serial TTY as an HCI UART transport and keeps one global attachment FD alive across runtime.
- Important symbols/config:
  - `serial_dev` default path `/dev/ttyS1`.
  - `open_serial()` sets raw mode, `B115200`, `CRTSCTS`, and line discipline `N_HCI`.
  - `attach_proto()` issues `HCIUARTSETFLAGS`, `HCIUARTSETPROTO`, `HCIUARTGETDEVICE` ioctls.
  - Public lifecycle: `attach_start()` and `attach_stop()` with static `serial_fd` guard.
- Dependencies:
  - BlueZ kernel/user headers: `bluetooth/hci*.h`, `tools/hciattach.h`.
  - POSIX serial/ioctl stack: `open`, `tcsetattr`, `ioctl`, `close`.
- Integration role:
  - Used by `main.c` only when process is PID 1 (init mode), after GAP startup, to attach legacy controller over UART.
- Risks:
  - Hard-coded UART path and speed/flow-control assumptions can fail on other boards.
  - Minimal recovery: any ioctl failure aborts without retries/backoff.
  - Uses `printf`/`perror` only; no structured log routing.
- Study notes:
  - This module is intentionally stateful (single global FD) and designed for embedded boot flows, not multi-controller environments.
