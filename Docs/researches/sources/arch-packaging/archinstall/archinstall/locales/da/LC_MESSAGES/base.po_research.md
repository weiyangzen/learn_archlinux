# Research: `base.po`

## Source Metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/da/LC_MESSAGES/base.po`
- Size: 63,576 bytes
- Type: GNU gettext PO text catalog (UTF-8)
- Hash (SHA-256): `fb053d6ce6123be2d30b37970e86e0937299df79f68c69db293df01ec3f25ccf`
- Filesystem mtime: `May 22 2026 11:16:33` (local workspace)

## Purpose
Primary human-editable translation source for Archinstall installer text in the `da` locale tree. Covers interactive setup flows: disk/partitioning, encryption, network, profiles, package mirrors, bootloader, and post-install prompts.

## Important Symbols / Config
- Header block includes gettext metadata fields and UTF-8 content declaration.
- Notable header inconsistency: `"Language: de\n"` appears inside Danish (`da`) path.
- Catalog scale:
  - `685` `msgid` entries (includes header entry)
  - `685` `msgstr` entries
  - `1` fuzzy-marked translation
  - `683 translated messages, 1 fuzzy` from `msgfmt --check --statistics`
- Uses placeholder-sensitive entries (`{}`, `{name}`, `{DEFAULT_ITER_TIME}`, etc.) with `#, python-brace-format` annotations where applicable.
- Coverage includes newer profile/UI strings (Hyprland, labwc, niri, U2F, KDE flavor selection, removable bootloader location guidance).

## Dependencies
- Upstream dependency: Archinstall source strings (`msgid` keys) and gettext extraction/update workflow.
- Downstream dependency: compiled into sibling `base.mo` for runtime consumption.
- Validation tooling: gettext `msgfmt` checks formatting compatibility and compile viability.

## Integration Role
Serves as the authoritative localization editing surface in this locale directory. Any translation updates should land here first, then be compiled to MO for packaged runtime behavior.

## Risks / Caveats
- Quality consistency issues: multiple `msgstr` lines contain mixed English/Danish wording and typographical artifacts (examples include untranslated fragments like `selection`, `Main profil`, `Only ASCII characters are suppellerted`).
- Metadata mismatch (`Language: de` under `da`) can break assumptions in translation tooling/reporting pipelines.
- One fuzzy entry indicates unresolved translation confidence.
- Placeholder-heavy strings require careful synchronization with source to avoid runtime formatting failures (current `msgfmt --check` passed).

## Study Notes
- Translation domain heavily maps to installer UX flows; reviewing by functional area (disks, network, profiles, auth) is practical for QA.
- Because runtime uses MO, PO edits require recompilation and packaging refresh to take effect.
