# Research: sources/base-system/bluez/tools/6lowpan-tester.c

## Purpose
Automated test program for BlueZ 6LoWPAN kernel integration using `tester` framework and HCI emulation.

## Important Symbols and Config
- Core structs: `test_data`, `client_data`.
- Debugfs controls: `write_6lowpan()` writes `6lowpan_enable` and `6lowpan_control`.
- Test actions: connect, disconnect, terminate L2CAP, disable-on-connect, packet receive checks.
- Packet fixtures: `dgram_data`, `iphc_dgram_data`, `iphc_uncompressed_dgram_data`.

## Dependencies
- BlueZ emulator stack: `hciemu`, `bthost`.
- BlueZ test/mgmt helpers: `src/shared/tester.h`, `src/shared/mgmt.h`.
- Linux packet sockets for interface sniffing (`PF_PACKET`, `PACKET_MR_PROMISC`).

## Integration Role
- Verifies kernel/userspace behavior for 6LoWPAN over IPSP (`PSM 0x23`), including IPHC decompression path and control path behavior.

## Risks
- Assumes debugfs paths exist and are writable.
- Hardcoded interface name `bt0` can fail on nonstandard setups.
- Timing is asynchronous (idle/timeout callbacks), so race conditions can produce flaky results.

## Study Notes
- Pre-setup powers on emulated LE controller and enables LE/bondable settings.
- `step` counter gates pass/fail for multi-stage cases.
- Comments document a kernel address-type inconsistency in disconnect control.
