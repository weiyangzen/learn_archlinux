# Research: sources/base-system/bluez/tools/hciattach.c

## Purpose
Primary UART bring-up utility for classic BlueZ HCI line discipline attachment (`N_HCI`), with broad vendor/device initialization support and daemonizable runtime.

## Important Symbols / Config
- `struct uart_t`: per-device profile (type IDs, protocol, init/switch speed, flow flags, PM mode, init/post hooks).
- `uart[]` table: maps device names/IDs (e.g., `csr`, `texas`, `bcm43xx`, `ath3k`, `intel`, `qualcomm`, `3wire`).
- Core runtime:
- `init_uart()`: open tty, set raw mode/speeds, call vendor hooks, set line discipline, set UART proto/flags ioctls.
- `read_hci_event()`: low-level event frame reader used across vendor init hooks.
- Signals + poll loop to keep attached line discipline alive unless `-n` foreground mode chosen.
- Vendor hooks implemented inline or delegated to companion files:
- inline examples: `ericsson`, `digi`, `bcsp`, `csr`, `swave`, `st`, `bcm2035`.
- external hooks: TI/Atheros/Broadcom43xx/Intel/Qualcomm/STLC/BGB.
- CLI: `-n -p -b -r -t <timeout> -s <init_speed> -l` plus tty/type/speed/flow/sleep/bdaddr args.

## Dependencies
- BlueZ libs (`hci_lib`) and tty helper (`src/shared/tty.h`).
- Kernel ioctls: `TIOCSETD`, `HCIUARTSETPROTO`, `HCIUARTSETFLAGS`.

## Integration Role
- Core userspace attach utility historically used before systemd/serdev-centric bring-up paths.

## Risks
- Legacy code paths include many vendor-specific assumptions and fragile timing behavior.
- Some table entries use mutable global struct fields (`u->speed`, `u->bdaddr`), making repeated invocations stateful if reused in-process.
- Error handling often exits hard from utility context; not library-safe.

## Study Notes
- `-l` option provides quick discovery of supported type strings and numeric vendor/product IDs.
