# Research: sources/arch-packaging/archinstall/archinstall/locales/pl/LC_MESSAGES/base.mo

## Purpose
`base.mo` is the compiled GNU gettext runtime catalog for Polish (`pl`) in archinstall. It provides the binary lookup table used by Python `gettext` during installer UI rendering.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/pl/LC_MESSAGES/base.mo`
- Size: 67521 bytes
- Type: GNU message catalog (little endian), revision 0.0
- Message count (from `file`): 690 messages
- SHA-256: `ea8116971403c2a1dd997c08d4e24cacdb37ef3980bd26a062d8eb6fae336f4c`
- Context: sibling source text catalog is `.../base.po` (same timestamp in this workspace snapshot)

## Important Symbols / Config
- Standard gettext domain placement: `pl/LC_MESSAGES/base.mo`.
- Compiled from `.po` entries including format-sensitive strings (`python-brace-format` in source).
- Contains Polish translations for installer domains: partitioning, encryption/LUKS/LVM, profiles/desktop, networking, package selection, post-install actions.

## Dependencies
- Build-time dependency: GNU gettext tooling (`msgfmt`) via archinstall locale workflow.
- Source dependency: `sources/arch-packaging/archinstall/archinstall/locales/pl/LC_MESSAGES/base.po`.
- Runtime dependency: loaded through `gettext.translation('base', ...)` in archinstall translation handling.

## Integration Role
- Acts as the executable translation artifact used at runtime; `base.po` is not read directly by gettext in normal execution.
- Enables Polish localization by mapping English `msgid` keys to Polish `msgstr` values during interactive install flows.

## Risks
- Binary drift risk: if `.mo` is stale relative to `.po`, runtime text can diverge from maintained translations.
- Placeholder mismatch risk: malformed format placeholders in source entries can produce runtime formatting exceptions after compilation.
- Binary-only review risk: correctness cannot be effectively audited from `.mo` without cross-checking `.po` or decompiling.

## Study Notes
- This file is valid as a compiled locale artifact and has a substantial catalog size consistent with full installer coverage.
- For change review, treat `.po` as source of truth and regenerate `.mo` in CI/local workflow to avoid manual binary edits.
