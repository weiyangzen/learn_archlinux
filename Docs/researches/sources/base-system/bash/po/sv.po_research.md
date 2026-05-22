# Research: sources/base-system/bash/po/sv.po

## Purpose
Swedish (`sv`) GNU gettext translation catalog for Bash user-facing strings (errors, diagnostics, builtin usage/help text, signal names, and runtime status messages). It localizes Bash 5.3-era messages for `LC_MESSAGES=sv`.

## Important Symbols / Config
- File type: UTF-8 PO catalog (`GNU gettext message catalogue text`).
- Header metadata:
  - `Project-Id-Version: bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-04 22:59+0200`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Scope indicators:
  - `#:` source references tie messages to Bash C sources and builtin definition files.
  - `#, c-format` marks format-string-sensitive translations.
- Observed structure/counts (quick local scan):
  - 5,777 lines, 212,213 bytes.
  - `msgid` lines: 613.
  - `msgid_plural`: 1.
  - `#, c-format`: 238.
  - `#, fuzzy`: 0.
  - Estimated untranslated entries: 0 (scripted heuristic).

## Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, PO/POT workflows).
- Bash i18n runtime (`gettext` domain loading, locale resolution).
- Tight semantic coupling to referenced Bash sources (e.g., `builtins/*.def`, `parse.y`, `jobs.c`, `subst.c`, `shell.c`, `siglist.c`).

## Integration Role
- Built into compiled message catalogs (typically `.mo`) during packaging/build.
- Consumed at runtime when Bash emits messages/help output under Swedish locale.
- Covers both terse diagnostics and very long builtins help paragraphs, so it influences UX, script troubleshooting output, and shell learning materials for Swedish users.

## Risks
- Format-string integrity risk in `c-format` entries (`%s`, `%d`, `%c`, `%lu`, etc.); placeholder order/count mismatches can break output or crash in strict cases.
- Upstream drift risk: when source msgids change between Bash releases, stale translations can silently fall back to English or become semantically outdated.
- Terminology consistency risk across long help texts (flags/options wording), especially in sections with dense option tables.
- Typographic/style drift (mixed quote styles, occasional wording asymmetry) can reduce clarity but is low runtime risk.

## Study Notes
- This PO is broad: it includes core parser/runtime errors plus full builtin manpage-style help blocks.
- The catalog appears actively maintained (2025 revision metadata, no fuzzy markers found).
- For future auditing, prioritize:
  - `#, c-format` entries and pluralized strings first.
  - Long builtin help blocks (`builtins.c` region) for option-name and semantics fidelity.
  - Messages tied to parser/signal/job-control paths where debugging clarity matters most.
