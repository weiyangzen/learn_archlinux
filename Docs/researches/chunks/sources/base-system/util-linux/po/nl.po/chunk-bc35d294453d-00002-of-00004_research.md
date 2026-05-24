## Chunk Notes: `sources/base-system/util-linux/po/nl.po` (262144–524288)

### Purpose
This chunk is a Dutch (`nl`) gettext catalog segment for `util-linux`, mapping English runtime/help/error strings (`msgid`) to Dutch translations (`msgstr`) for many tools (`login-utils`, `lsfd-cmd`, `misc-utils`, `schedutils`, `sys-utils`).

### Important Symbols / Configuration
- `#: path:line` links each string to originating C source location.
- `#, c-format` marks format-checked strings with placeholders (`%s`, `%d`, `%ju`, etc.).
- `#, fuzzy` marks tentative/outdated translations needing review.
- Plurals use `msgid_plural` + `msgstr[0]/msgstr[1]`.
- Translator notes and maintenance flags appear (`# FIXME`, old msgid comments).

### Dependencies
- GNU gettext/libintl pipeline (`xgettext`/`msgmerge`/`msgfmt`).
- Runtime locale selection via `LANG`/`LC_MESSAGES`.
- Strict coupling to source-format arguments and CLI option text in corresponding `.c` files.

### Integration Role
- Provides end-user Dutch UX for help screens, warnings, auth/session errors, kernel/sysfs/procfs tooling output, and newer features (JSON output flags, filters, counters, hyperlinks, namespace/scheduler options).
- Acts as a cross-cutting i18n layer over many binaries; translation quality directly affects usability and operator safety.

### Risks Observed in This Chunk
- Multiple `fuzzy` entries suggest drift from updated upstream English strings.
- Several entries are untranslated/empty in this slice, causing English fallback and inconsistent UX.
- High risk of placeholder mismatch in `c-format` strings if edited incorrectly.
- Security/operations-critical messages (auth failure, destructive disk ops, privilege handling) require precise translation; ambiguity can cause operator error.
- CLI help text changes quickly; stale translations can document wrong flags/semantics.

### Study Notes
- This is a mid-file partial view; coverage is broad rather than deep per tool.
- Notable concentration areas in this slice:
  - `login-utils`: `login`, `su`, `sulogin`, `chsh/chfn`, account/session management text.
  - `lsfd`/`lsblk`/`findmnt`: many column-description and option strings.
  - Newer utility surfaces: JSON/hyperlink modes, custom counters, pidfd/waitpid, namespace/scheduling controls.
- For follow-up review, prioritize:
  1. `fuzzy` + empty `msgstr` entries.
  2. `c-format` entries for placeholder parity.
  3. Safety-critical messages in disk/login/scheduler utilities.
