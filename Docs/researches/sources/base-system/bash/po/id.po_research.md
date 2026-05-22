# Research: sources/base-system/bash/po/id.po

## Purpose
Indonesian GNU gettext catalog for Bash (`Language: id`). It localizes shell diagnostics, builtin help text, and runtime/user-facing messages across core engine files and builtins.

## Important symbols and config
- File type: GNU gettext PO (`ASCII text`, 243176 bytes, 6981 lines).
- Header entry (`msgid ""` / `msgstr ""`) defines:
  - `Project-Id-Version: bash 5.1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2021-09-17 19:30+0700`
  - `Language: id`
  - `Content-Type: text/plain; charset=ISO-8859-1`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Active translation corpus (automated scan):
  - `612` active entries (`msgstr` entries)
  - `125` entries with empty `msgstr` (untranslated)
  - `99` active `#, fuzzy` entries
  - `238` active `#, c-format` entries (`17` of those still untranslated)
  - `1` pluralized entry (`msgid_plural` + `msgstr[0..1]`)
- Contains obsolete history blocks (`#~`): `104` obsolete `msgid` entries (`710` obsolete lines total).

## Dependencies
- Built by GNU gettext tooling via `sources/base-system/bash/po/Makefile.in.in`:
  - `.po.gmo` rule runs `$(GMSGFMT) -c --statistics ...`.
  - Update path uses `$(MSGMERGE_UPDATE)` against `bash.pot`.
- Source references (`#:` lines) tie strings to many Bash translation call sites (highest concentration includes `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`).

## Integration role
- Serves as the Indonesian locale source in the Bash `po/` domain.
- Compiles to `id.gmo`, then installs as locale message catalog (`$(DOMAIN).mo`) in locale directory layout.
- Impacts CLI behavior directly: errors/warnings, usage text, and builtin documentation shown to Indonesian users.

## Risks
- Staleness drift: `PO-Revision-Date` (2021-09-17) is much older than `POT-Creation-Date` (2025-04-22), consistent with fuzzy/untranslated backlog.
- Format safety: large `c-format` surface means placeholder mismatch can break runtime formatting or trigger `msgfmt -c` failures.
- Encoding risk: declared `ISO-8859-1` can complicate modern UTF-8-centric workflows if contributors/tools assume UTF-8.
- Obsolete block volume can increase review noise and hide active-change signal.

## Study notes
- For quality checks, prioritize:
  - `msgfmt -c --check-format` on `id.po`
  - resolving `#, fuzzy` before release
  - reducing empty `msgstr` entries in high-frequency diagnostics first
- Keep plural logic aligned with Indonesian rule already declared (`n > 1`).
