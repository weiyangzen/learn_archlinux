# Research: `sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.mo`

## Purpose
Compiled GNU gettext message catalog (`.mo`) for Nepali (`ne`) localization used by `archinstall` at runtime. This binary is the runtime artifact consumed by gettext lookups in interactive installer flows.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.mo`
- Type: GNU message catalog (little endian), revision 0.0
- Size: 52,254 bytes
- Mode: `-rw-r--r--`
- SHA-256: `da35c11320c73412b27b9b0ad1bbb53ed12b6e00dd1cc6b357aef6f3ab79ed0f`
- mtime: `2026-05-22 11:16:33` (local workspace clock)
- Magic/header bytes: `de 12 04 95` (`0x950412de`, standard little-endian gettext magic)
- Catalog count reported by `file`: 280 messages

## Important Symbols / Config Characteristics
- Contains standard gettext header metadata (`MIME-Version`, `Content-Type: charset=UTF-8`, `Content-Transfer-Encoding: 8bit`).
- Encodes installer UI strings, prompts, warnings, and configuration labels for core flows (disk layout, bootloader, network, profiles, encryption, mirrors, post-install actions).
- Preserves placeholder-bearing entries (e.g., `{}`, `{:16}`, and python-brace-format strings) required for parameterized rendering.

## Dependencies
- Runtime dependency: Python gettext stack in `archinstall` loading locale catalogs from `locales/<lang>/LC_MESSAGES/base.mo`.
- Build-time dependency: generated from corresponding `.po` source (`base.po`) via `msgfmt`.
- Semantic dependency: must stay aligned with current source `msgid` inventory in application code.

## Integration Role
- This file is the executable localization payload; installer code likely calls gettext on `msgid` keys and receives Nepali `msgstr` values from this catalog.
- Sits in locale tree expected by gettext conventions; location and filename are contract-sensitive.
- Acts as deployment-ready snapshot of translation state at build/package time.

## Risks
- Drift risk versus `base.po` if binary is stale or generated from a different revision.
- Placeholder safety risk if translated strings alter formatting tokens unexpectedly (can trigger runtime formatting exceptions).
- Coverage gap risk: untranslated/fuzzy entries in source `.po` propagate to runtime fallback behavior.
- Binary reviewability risk: direct diff inspection is difficult; provenance checks (hash/time/source pairing) are required.

## Study Notes
- `msgunfmt` confirms this binary decodes to Nepali UI strings matching installer domains.
- `file` reports 280 messages, while source `.po` currently contains more `msgid` entries; this suggests the `.mo` may represent an older subset or filtered build state.
- Treat `.mo` as derived artifact; authoritative editing should occur in `.po` and then be recompiled.
