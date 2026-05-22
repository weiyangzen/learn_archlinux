# Research: `base.mo`

## Source Metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/da/LC_MESSAGES/base.mo`
- Size: 64,584 bytes
- Type: GNU gettext compiled message catalog (`.mo`), little-endian
- Hash (SHA-256): `369660cd2bc1536bae8ecb9957647e60cb4db52c4f8d5174014c7172f332ade2`
- Filesystem mtime: `May 22 2026 11:16:33` (local workspace)

## Purpose
Binary runtime localization catalog for Archinstall’s Danish locale path (`locales/da`). It is the load target used by gettext at execution time for translated UI/CLI strings.

## Important Symbols / Config
- MO header magic (`0x950412de`) confirms standard GNU MO format.
- Catalog metadata from `file` inspection reports:
  - Revision: `0.0`
  - Message count: `684` translated messages in compiled catalog
  - Embedded project-id sample text indicates desktop-profile seat-access prompt coverage (Hyprland/Sway era strings).
- Located beside `base.po`, strongly indicating direct compilation provenance.

## Dependencies
- Consumed by Python gettext/i18n flow in Archinstall runtime (locale resolution under `LC_MESSAGES`).
- Produced from PO source using gettext tooling (`msgfmt`-class toolchain).

## Integration Role
Acts as the performance-friendly, parsed localization artifact shipped/installed for runtime use. Installer prompts, menu labels, warnings, and profile descriptions in Danish depend on this file when locale selection resolves to `da`.

## Risks / Caveats
- Binary is not human-reviewable in normal diff workflows; translation quality regressions are hard to inspect without PO source or decompilation.
- If out of sync with `base.po`, runtime strings may lag behind source translation edits.
- Locale-path and header language mismatch (seen in sibling PO metadata) can introduce maintenance confusion even if runtime lookup still works via path.

## Study Notes
- Same directory contains only `base.po` and `base.mo`, same timestamp, supporting a paired source/build artifact model.
- For future audits, compare MO message count/hash against PO compile output to detect drift.
