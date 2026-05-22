# Research: sources/base-system/bluez/tools/ioctl-tester.c

## Purpose
Automated BlueZ test program validating Linux Bluetooth HCI ioctl behavior against an emulated controller (`hciemu`) and mgmt event orchestration.

## Important symbols and config
- Core test context: `struct test_data` (socket fd, hciemu handles, mgmt channels, condition counter, etc.).
- Test case descriptor: `struct ioctl_data` defines ioctl command, param generation, expected errno, expected output buffer, optional check callbacks.
- Setup/teardown flow:
  - `test_pre_setup` creates mgmt channels and requests index list.
  - `read_index_list_callback` creates emulator and opens HCI socket.
  - `test_post_teardown` closes socket and unrefs emulator.
- Generic executor: `test_ioctl_common`.
  - Allocates command-specific request buffers via `test_alloc_cmd_param`.
  - Applies custom param synthesis callbacks (e.g., conn/auth info).
  - Executes ioctl and validates expected errors/data.
- Connection-dependent path:
  - `test_ioctl_connection` triggers emulated connection via `bthost_hci_connect` and runs ioctl on `MGMT_EV_DEVICE_CONNECTED`.
- Registered tests in `main` cover:
  - Device up/down/list/info, stat reset, link mode/pkt/MTU setters.
  - Block/unblock address semantics.
  - Connection list/info and auth info (with and without active links).

## Dependencies
- GLib + BlueZ testing infrastructure: `src/shared/tester.h`, `src/shared/mgmt.h`, emulator stack (`emulator/hciemu.h`, `emulator/bthost.h`).
- Kernel HCI ioctl interface constants/structs.

## Integration role
- Regression safety net for ioctl contract correctness and kernel/userspace interoperability.
- Supports CI/lab validation without physical hardware by emulation.

## Risks and edge cases
- Assumes one emulated device in some checks (`update_hci_dev_id` expects dev count == 1).
- Test correctness depends on emulator behavior parity with real kernels/controllers.
- Some comments/TODO indicate cleanup completeness is still evolving.
- Event-driven conditions can be timing-sensitive if environment is heavily loaded.

## Study notes
- `test_alloc_cmd_param` + `test_ioctl_common` are the essential abstraction points.
- For adding new ioctl coverage, define `ioctl_data` + optional callbacks, then register with `test_ioctl(...)`.
