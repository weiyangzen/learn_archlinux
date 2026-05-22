# Research: sources/base-system/bluez/doc/intel-variants.txt

## Purpose
Inventory of Intel Bluetooth hardware variants, USB IDs, boot/ROM classes, quirks, and associated linux-firmware file names with sampled tested firmware revisions.

## Important symbols/config
- Variant families: WP/StP/SdP/SfP/WsP/JfP/ThP/QsR/HrP/CcP/TyP/GfP.
- Key metadata per family:
  - USB IDs (`0x8087:*`),
  - device type (legacy ROM/bootloader/TLV bootloader),
  - HCI quirks (`HCI_QUIRK_WIDEBAND_SPEECH_SUPPORTED`, `HCI_QUIRK_VALID_LE_STATES`),
  - firmware artifacts (`intel/ibt-*.sfi`, `*.bseq`).
- Includes test coverage themes (cold boot, restart, discovery, LE mouse, A2DP, HFP, firmware update).

## Dependencies
- linux-firmware repository contents.
- Kernel Intel BT driver handling by variant and quirks.

## Integration role
Reference table for selecting correct firmware and understanding adapter-specific behavior during bring-up/debug.

## Risks
- File appears truncated at Garfield Peak variant heading (no listed firmware entries), indicating incomplete inventory.
- Static firmware commit pointers can age quickly.

## Study notes
- Useful mapping between marketing codenames and technical identifiers used by tooling/logs.
- Distinguishes legacy bootloader families from newer TLV-based devices.
