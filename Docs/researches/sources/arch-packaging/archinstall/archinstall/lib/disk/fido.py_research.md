# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/fido.py

## Purpose
FIDO2 hardware-token integration utility. Detects compatible devices and supports enrolling a token into LUKS unlock flow via `systemd-cryptenroll`.

## Important Symbols / Config
- `Fido2` class with cached discovery state:
  - `_loaded_cryptsetup`, `_loaded_u2f`
  - `_cryptenroll_devices`, `_u2f_devices`
- `get_fido2_devices()`: parses `fido2-token -L` output.
- `get_cryptenroll_devices(reload=False)`: parses `systemd-cryptenroll --fido2-device=list` tabular output.
- `fido2_enroll()`: interactive worker loop detecting passphrase/PIN prompts and writing responses.

## Dependencies
- Command execution helpers (`SysCommand`, `SysCommandWorker`).
- Escape stripping helper `clear_vt100_escape_codes_from_str`.
- Device model `Fido2Device`; password model `Password`.

## Integration Role
- Optional extension path for disk encryption menu (`select_hsm`) to bind hardware factor with encrypted installation.
- Encapsulates low-level command quirks so UI logic can consume structured `Fido2Device` objects.

## Risks
- Parsing is string-position based and fragile to output format changes.
- `fido2_enroll()` reads worker internals (`_trace_log`) and assumes specific prompt phrases/casing.
- PIN prompt handling blocks on `getpass.getpass()`; may be awkward in non-interactive or redirected contexts.

## Study Notes
- Explicitly distinguishes generic U2F listings and cryptsetup-validated FIDO2 compatibility.
- Caching strategy prevents repeated expensive command calls while navigating TUI.
- Error path raises `ValueError` for missing support packages, intentionally surfaced in menu layer.
