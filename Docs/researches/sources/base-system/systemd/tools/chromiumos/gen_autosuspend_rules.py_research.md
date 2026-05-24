# Research: sources/base-system/systemd/tools/chromiumos/gen_autosuspend_rules.py

Source group: `group-009180-69cceb9d1a7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/tools/chromiumos/gen_autosuspend_rules.py`

### Purpose
Build-time generator for a udev rules file that enables power autosuspend only for a curated allowlist of known-safe devices. The script itself is not installed; its printed output is.

### Important Symbols / Configuration
- `USB_IDS`: Allowlist of `vendor:product` USB IDs grouped by device class (host controllers, webcams, Bluetooth, WWAN, storage, security keys, USB audio, RGB keyboard).
- `PCI_IDS`: Allowlist of `vendor:device` PCI IDs (mostly Intel platform devices, plus storage/card-reader controllers from other vendors).
- `UDEV_RULE`: Template for final udev rules:
  - Gate on `ACTION=="add"` and `SUBSYSTEM` in `i2c|pci|usb`.
  - `i2c` special case: `cyapa` forced to `power/control="on"` (not autosuspend).
  - `pci` and `usb` sections inject generated match rules.
  - Shared `autosuspend_enable` label sets `ATTR{power/control}="auto"` when available.
- `main()`: Expands ID lists into per-device `ATTR{...}` match lines and prints the filled template.

### Dependencies
- Python 3 runtime only; no external imports.
- Relies on udev rule semantics and sysfs attributes (`power/control`, `idVendor`, `idProduct`, `vendor`, `device`, `name`).

### Integration Role
- Part of ChromiumOS/systemd tooling in source tree.
- Intended for build pipeline consumption (stdout redirected into packaged udev rules file).
- Encodes hardware policy: explicit allowlist controls autosuspend behavior at device-add time.

### Risks / Maintenance Concerns
- Static allowlists can lag new hardware; missing IDs mean no autosuspend enablement.
- Incorrectly added IDs can cause suspend/resume instability or device malfunction.
- Duplicate/mistyped IDs are not validated by script.
- Order and first-match behavior are simple but manual; policy correctness depends on careful curation.

### Study Notes
- Rule flow is label-based (`GOTO`) and easy to audit; generated rules are deterministic.
- The `cyapa` i2c exception is a key negative policy override.
- Good follow-up is to inspect where generated output is installed and whether CI/lint checks validate ID format and duplicates.

