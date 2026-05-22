# Research: sources/base-system/bluez/tools/hid2hci.rules

## Purpose
udev rule set that auto-triggers `hid2hci` for known Dell, Logitech, and CSR device signatures so Bluetooth radios move from HID-facing mode to HCI-usable mode.

## Important symbols and config
- Early guards:
  - skip remove actions.
  - require `SUBSYSTEM=="usb*"`.
- Dell match (mouse-like interface and power attributes): runs `hid2hci --method=dell --devpath=%p` and tags `ENV{HID2HCI_SWITCH}=1`.
- Logitech HID devices: match `hiddev*` with vendor/product regex and run `--method=logitech-hid`.
- Dell S3 recovery path: sets `ENV{REMOVE_CMD}` to trigger udev change events that repoke child HID switch targets.
- CSR signatures: vendor/product matches trigger `--method=csr`.

## Dependencies
- udev rule engine and environment fields (`%p`, `ATTR`, `ATTRS`, `ENV`).
- Runtime availability of `hid2hci` binary and `/sbin/udevadm` for resume handling.

## Integration role
- Operational glue between kernel device events and the userspace switch utility.
- Ensures affected adapters are in HCI-capable mode before normal Bluetooth stack operations.

## Risks and edge cases
- Hardware matching is static; new IDs require manual rule updates.
- Rule side effects rely on event ordering and availability of referenced nodes.
- Incorrect attribute matches can cause missed switching or unwanted trigger loops.

## Study notes
- This rule file is the policy layer; `hid2hci.c` is the mechanism layer.
- For troubleshooting, inspect whether the right stanza matched and what `--method` was invoked.
