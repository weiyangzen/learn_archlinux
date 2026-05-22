# Research: sources/arch-packaging/archinstall/archinstall/locales/pt_BR/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Brazilian Portuguese (`pt_BR`) in `archinstall`. This binary is the runtime localization artifact loaded by Python gettext for domain `base`.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/pt_BR/LC_MESSAGES/base.mo`
- File size: `62068` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Detected messages: `609` (from `file`/catalog metadata)
- Decoded catalog footprint: `2275` lines, `61479` bytes (`msgunfmt` output)
- SHA-256: `af90cfdf8abc768f0e44d392f10746e67ecb51d0c530b3e6da40bd6ac6ac8520`
- Binary header bytes (magic/version/table offsets) confirm standard gettext `.mo` layout (`0xde120495`, rev `0`).

## Important Symbols / Config Characteristics
- Domain coupling: filename/domain is `base` and must match runtime call `gettext.translation('base', ...)`.
- Contains gettext header metadata and translated string table serialized for fast lookup.
- Includes current UI strings for newer installer flows (seat-access prompts for Hyprland/Sway/labwc/niri, Wi-Fi setup, U2F, snapshot options, removable bootloader mode).

## Dependencies
- Source artifact: sibling `base.po` (`pt_BR`) in the same `LC_MESSAGES` directory.
- Build/update pipeline: `sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh` (via `msgfmt`).
- Runtime consumer: `archinstall/lib/translationhandler.py`, which loads locale catalogs through gettext.
- Tooling dependency: GNU gettext utilities (`msgfmt`, `msgunfmt`).

## Integration Role
- Runtime-facing locale package for Portuguese text across installer menus, profile selection, partitioning, network setup, authentication, and post-install actions.
- Used by translation coverage logic and by all `tr(...)` lookups after language activation.

## Risks
- Drift risk: if `base.po` changes without recompiling this `.mo`, runtime text becomes stale.
- Provenance opacity: binary is not human-reviewable; correctness depends on reproducible gettext generation.
- Domain/path sensitivity: renaming/misplacing breaks localization loading for `pt_BR`.

## Study Notes
- Treated as binary/uneditable source for review purposes; inspection used metadata + controlled decode only.
- Integrity fingerprint and type info were captured to support future provenance checks.
