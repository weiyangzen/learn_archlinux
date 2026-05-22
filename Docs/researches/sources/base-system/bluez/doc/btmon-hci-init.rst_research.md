# Research: sources/base-system/bluez/doc/btmon-hci-init.rst

## Purpose
Explains how Linux initializes Bluetooth controllers during power-on, as observed in btmon traces. It maps trace traffic to kernel sync init stages (`hci_power_on_sync` -> `hci_dev_open_sync` -> `hci_init_sync`) so startup traffic is not misdiagnosed as runtime failures.

## Important symbols/config
- Stage model: Stage 0 (unconfigured-only), Stages 1-4 (full init), post-init (`hci_powered_update_sync`).
- Core HCI command groups: reset/identity, capability/buffer reads, event masks, LE host feature setup, key cleanup, codec/PHY defaults.
- Key commands called out: `HCI_Reset`, `Read_Local_Supported_Features`, `LE_Read_Buffer_Size`, `LE_Set_Event_Mask`, `Set_Event_Mask_Page_2`, `LE_Set_Default_PHY`.

## Dependencies
- Kernel behavior in `net/bluetooth/hci_sync.c`.
- HCI specification features (BR/EDR, LE, SSP, CIS/BIS/CS capability flags).
- btmon decoding fidelity for command complete/status fields.

## Integration role
Serves as a reference include for btmon docs and directly supports trace triage. It helps engineers separate expected boot command bursts from genuine adapter/firmware regressions.

## Risks
- Stage details track kernel implementation and can drift as `hci_sync.c` evolves.
- Vendor-specific command insertion (`OGF 0x3f`) can hide assumptions in generic stage ordering.
- If operators over-assume strict sequences, they may false-positive on variant controllers.

## Study notes
- Practical debugging anchors: missing expected command, non-zero status, tiny buffer counts, event mask mismatch.
- Strong guidance for LE-only vs dual-mode trace shape differences.
- Good bridge between raw HCI and kernel policy decisions (what is sent only when features are advertised).
