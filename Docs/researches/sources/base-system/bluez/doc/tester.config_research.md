# File Research: sources/base-system/bluez/doc/tester.config

## Purpose
Kernel `.config` fragment used by BlueZ tester workflows, capturing virtualization, Bluetooth stack, debug, and driver requirements.

## Important Symbols / Config
- VM/test infra: `VIRTIO`, `9P`, serial console, tmpfs, debugfs, KVM guest time sync.
- Bluetooth core and protocol flags: BR/EDR, LE, RFCOMM, BNEP, HIDP, 6LoWPAN.
- Extensive debug hardening: lockdep, spinlock/lock alloc checks, KASAN.
- Broad device-driver coverage enabled (Intel/BCM/RTL/QCA/MTK/USB/UART/virtio, etc.).

## Dependencies
- Used with test-runner-based kernel builds and BlueZ test suites.
- Requires toolchain/kernel supporting all selected options.

## Integration Role
Acts as a canonical, reproducible kernel feature baseline for BlueZ test environments.

## Risks
- Large always-on debug set can significantly impact performance/timing-sensitive tests.
- Driver breadth increases build complexity and potential config conflicts on older kernels.

## Study Notes
- Good starting point for CI kernels; trim drivers/features only when test scope is clearly bounded.
