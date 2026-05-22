# Research: sources/arch-packaging/pacman/lib/libalpm/po/fi.po

## Purpose
Finnish (`fi`) translation catalog for `libalpm` operational output and errors in pacman backend workflows.

## Important symbols/config
- File type: gettext PO text catalog (UTF-8), 32,412 bytes, 1,246 lines.
- Header highlights:
  - `Language: fi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Status (`msgfmt --statistics`): 156 translated, 4 fuzzy, 74 untranslated.
- Parse-level counts: 235 `msgid`, 0 `msgid_plural`, 0 obsolete.
- Fuzzy set overlaps with Basque files for download/init and install-reason strings.

## Dependencies
- gettext/libintl runtime mapping by active locale.
- Tight coupling to message keys emitted from 19 `libalpm` C modules (transaction, DB, dependencies, hooks, sandboxing, downloads).

## Integration role
Provides Finnish user-visible diagnostics during package install/remove/sync actions and lower-level libalpm failures. It is broad in scope but incomplete in recently added areas.

## Risks
- 74 untranslated entries imply notable English fallback in advanced/error paths.
- 4 fuzzy entries indicate uncertain mapping for key download/install reason diagnostics.
- Newer tail entries (`download user ...`, temp download directory creation/chown failures) are untranslated.
- Metadata `PO-Revision-Date` is legacy-stamped and not indicative of actual freshness.

## Study notes
- Focus translation completion on `sandbox_*`, `hook.c`, and modern `util.c` download-user handling.
- Run `msgfmt -c` in CI for placeholder validation after updates.
- Resolve fuzzy items before adding new strings to avoid compounding review debt.
