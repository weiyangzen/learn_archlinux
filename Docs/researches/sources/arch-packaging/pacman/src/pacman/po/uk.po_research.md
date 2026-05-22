# Research: `sources/arch-packaging/pacman/src/pacman/po/uk.po`

## Purpose
Ukrainian gettext catalog for `pacman` CLI/user-facing output. It localizes operational status, errors, prompts, and help text across `pacman`, `pacman-conf`, and `testpkg`.

## Important Symbols / Config
- File metadata: UTF-8 gettext text, 2043 lines, 64041 bytes.
- Header keys:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: uk`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic).
- Coverage status (`msgfmt --statistics`): `344 translated`, `15 untranslated`.
- Untranslated hotspots are mostly newer sandbox/sysroot/conflict strings (notably in `conf.c`, `sync.c`, `pacman.c`, `pacman-conf.c`).

## Dependencies
- GNU gettext PO format (`msgid/msgstr`, plural entries `msgid_plural` + `msgstr[n]`).
- Build/runtime i18n pipeline for pacman (`msgfmt`, locale install paths, gettext lookup).
- Direct coupling to source string keys from:
  - `src/pacman/callback.c`, `check.c`, `conf.c`, `database.c`, `files.c`, `package.c`, `pacman.c`, `query.c`, `remove.c`, `sync.c`, `upgrade.c`, `util.c`
  - `src/pacman/pacman-conf.c`
  - `src/util/testpkg.c`

## Integration Role
- Serves as the `uk` locale payload loaded by gettext at runtime.
- Affects command UX quality for package operations, safety prompts, and diagnostics.
- Includes high-frequency operational paths (`-S`, `-R`, dependency/conflict flows, cache cleanup, signature trust output).

## Risks
- Functional UX risk from `15` untranslated strings: users may see fallback English for key conflict/sandbox/sync text.
- Header freshness concern: `PO-Revision-Date` is old (`2010-11-29`) and `Last-Translator` metadata appears stale compared to recent template date.
- Terminology consistency risk across old/new entries (mixed historical phrasing and style).

## Study Notes
- Immediate quality gate: `msgfmt --check --statistics uk.po` in CI for regression tracking.
- Prioritize filling untranslated entries tied to safety/decision prompts first (conflicts, sandbox, path-limit errors).
- After completing translations, run side-by-side review with `zh_CN`/`zh_TW` for newly added 2025 strings to ensure parity.
