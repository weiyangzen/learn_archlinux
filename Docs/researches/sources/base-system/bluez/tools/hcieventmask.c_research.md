# Research: sources/base-system/bluez/tools/hcieventmask.c

## Purpose
Small helper that computes and prints a recommended classic HCI event mask command based on controller version/features.

## Important symbols and config
- Seed event mask: `uint8_t events[8] = { ff ff ff ff ff 1f 00 00 }`.
- Reads controller info/version (`hci_devinfo`, `hci_read_local_version`) and conditionally enables bits:
  - Sniff subrating, pause encryption, extended inquiry, non-flush packets, LSTO.
  - Secure Simple Pairing event set.
  - LE meta-event bit when LE-capable.
- Output is not applied directly; it prints an `hcitool cmd ...` line for `OCF_SET_EVENT_MASK`.

## Dependencies
- BlueZ HCI APIs (`hci_open_dev`, `hci_read_local_version`, `hci_devinfo`).
- Kernel controller feature bits (`LMP_*` flags).

## Integration role
- Acts as a compatibility-oriented diagnostic/generation utility for administrators.
- Bridges feature detection to a concrete command line that can be run manually.

## Risks and edge cases
- Generates command text only; no enforcement or verification.
- Logic targets classic feature interpretation and may age as event models evolve.
- Defaults to `hci0` unless `-i` is provided.

## Study notes
- Useful reference for how old BlueZ tools mapped LMP features to event-mask bits.
- Good companion when understanding historical differences between controller families.
