# Research: sources/arch-packaging/archinstall/archinstall/locales/cs/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog for Czech (`cs`) UI text used by `archinstall` at runtime. This binary is what gettext loaders consume directly during installation flows.

## File metadata / provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/cs/LC_MESSAGES/base.mo`
- Size: 61,839 bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- `file`-reported message count: 612 messages
- SHA-256: `76c80ac053d864a846b34ed75e798f068f643ef5a5c33c69c126fcfa9cf945c9`
- Header bytes (`xxd -l 64`): starts with `de12 0495` (GNU MO magic in little-endian layout)

## Important symbols/config
- Encodes `msgid` to `msgstr` mappings compiled from the Czech PO source.
- Includes catalog header metadata (project/language fields), then indexed string tables for originals/translations.
- Uses little-endian MO layout (`0x950412de` magic represented as `de 12 04 95` in file bytes).

## Dependencies
- Build-time: gettext tooling (`msgfmt`) and the source PO file.
- Runtime: Python gettext integration inside `archinstall` (locale discovery via `locales/cs/LC_MESSAGES/base.mo`).

## Integration role
- Provides localized strings for installer prompts/errors in disk, network, user, mirror, bootloader, profile, and post-install UX paths.
- Loaded when locale/language selection resolves to Czech.

## Risks
- Potential drift from source PO: MO reports 612 messages, while current PO statistics indicate a larger catalog (see paired PO research). If MO is stale, users may see older or missing translations.
- Binary cannot be safely hand-edited; all fixes must be made in PO and recompiled.
- Placeholder and newline correctness can only be indirectly validated after compile/runtime checks.

## Study notes
- Treat this file as build artifact; verify regeneration in release/packaging pipelines when `base.po` changes.
- Recommended validation workflow: `msgfmt --check --statistics` on PO, then rebuild MO and compare message counts/checksums.
