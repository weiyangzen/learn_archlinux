# Research: sources/base-system/bluez/doc/ci.config

## Purpose
Kernel `.config` fragment used for Bluetooth build/testing environments (CI-oriented), enabling broad protocol and transport coverage plus debug features.

## Important symbols/config
- Core stack: `CONFIG_BT`, `CONFIG_BT_BREDR`, `CONFIG_BT_LE`, `CONFIG_BT_FEATURE_DEBUG`.
- Profiles/transports: RFCOMM, BNEP, HIDP, HS, CMTP, 6LoWPAN.
- Host-controller drivers: USB (`BTUSB`, vendor variants), UART (`HCIUART_*`), SDIO, PCMCIA, VirtIO, QCOM SMD.
- Test/virtualization support: `CONFIG_BT_HCIVHCI`, `CONFIG_BT_VIRTIO`, KVM/virtio infra, debug lock/dependency options.

## Dependencies
- Linux kernel Kconfig options and selected subsystems (USB, serial, crypto, tmpfs, net).
- CI runtime capable of loading enabled transports/drivers.

## Integration role
Acts as a maximal-feature test baseline to catch build/runtime regressions across BlueZ-supported adapter families and protocol features.

## Risks
- Broad enablement can increase boot noise and unrelated failures in constrained CI environments.
- Config age can miss newer options or renamed symbols.
- Security/debug settings may not reflect production kernels.

## Study notes
- Particularly useful for reproducing heterogeneous controller bugs with one kernel config.
- Presence of lockdep/proving options suggests emphasis on race/deadlock surfacing in CI.
