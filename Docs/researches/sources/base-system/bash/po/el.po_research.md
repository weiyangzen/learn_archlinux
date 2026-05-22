# Research: `sources/base-system/bash/po/el.po`

## Purpose
This file is the Greek (`el`) GNU gettext message catalog for Bash. It maps upstream Bash UI/runtime/help/error strings (`msgid`) to Greek translations (`msgstr`) so Bash can present localized output when Greek locale settings are active.

## File Identity
- Path: `sources/base-system/bash/po/el.po`
- Type: GNU gettext message catalogue, UTF-8 text
- Size: 169,191 bytes
- Total lines: 4,828

## Important Metadata and Configuration
- `Project-Id-Version: bash-5.1`
- `POT-Creation-Date: 2025-04-22 09:37-0400`
- `PO-Revision-Date: 2021-04-12 10:35+0300`
- `Language: el`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- `X-Generator: Poedit 2.3`

These headers control localization behavior and translation workflow compatibility (`msgfmt`, `msgmerge`, runtime plural resolution).

## Important Symbols / Structures
- Standard gettext units: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, source refs (`#:`), flags (`#, fuzzy`, `#, c-format`), and obsolete blocks (`#~`).
- Entry-level formatting safety markers:
  - `#, c-format` appears on many format-string-bearing entries and indicates placeholder-sensitive translation handling.
- One pluralized entry (`msgid_plural`) exists and follows Greek two-form plural rules from header config.

## Quantitative Snapshot
- `msgid` entries: 613
- `msgstr` entries: 612 (header + message entries; one pluralized case uses indexed plural forms)
- Plural entries: 1
- Fuzzy entries: 62
- Estimated untranslated entries (empty current translation): 22
- Obsolete (`#~`) blocks near file tail: 9
- Entry blocks (blank-line separated): 622

## Dependencies
- GNU gettext toolchain expectations (`msgfmt`, `msgmerge`, PO syntax semantics).
- Bash source string inventory from files referenced in `#:` comments (e.g., `builtins.c`, `variables.c`, `shell.c`, `parse.y`, `subst.c`).
- Locale runtime selection (`LANG`/`LC_MESSAGES`) in host environment.

## Integration Role in Repository
- Serves as localization resource in the Bash source tree under `po/`.
- Consumed during i18n build/install flow to generate machine-readable catalogs (typically `.gmo`) and at runtime for translated messages/help text.
- Keeps Greek shell diagnostics and builtin documentation aligned with upstream translatable strings.

## Risks and Maintenance Concerns
- Catalog staleness risk: template date (2025) is newer than PO revision date (2021), suggesting incomplete catch-up.
- 62 `fuzzy` entries can produce semantically weak or outdated translations if not reviewed.
- 22 empty translations create partial English fallback and inconsistent user experience.
- `c-format` entries are high risk if placeholders/order/types diverge from source.
- Presence of obsolete strings (`#~`) indicates history debt; generally harmless at runtime but signals maintenance backlog.

## Study Notes
- Source-reference density is highest around `builtins.c` and core execution/state files, indicating most translator effort is concentrated on builtin help/error paths.
- The file includes many long builtin help-text paragraphs; these are expensive to keep synchronized after upstream CLI/help changes.
- Recommended future validation path for maintainers: run `msgfmt --check --statistics` and targeted fuzzy/untranslated review before release packaging.
