## `sources/base-system/util-linux/po/ka.po` (CHUNK 3/3)

### Purpose
Georgian (`ka`) gettext catalog for `util-linux` user-facing strings. This chunk is the tail of the catalog and covers messages for many tools (`renice`, `rfkill`, `rtcwake`, `setarch`, `setpriv`, `unshare`, `swapon/off`, `umount`, `zramctl`, `agetty`, `script*`, `more`, `pg`, `column`, etc.).

### Important Symbols / Configuration
- `msgid` / `msgstr`: source English string and Georgian translation.
- `#:` source references (for example `sys-utils/unshare.c:749`) tie each string to code locations.
- Flags:
  - `#, c-format`: string contains `printf`-style placeholders; translation must preserve format semantics.
  - `#, fuzzy`: translation is approximate/stale and needs review.
- Plurals: `msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Obsolete entries: `#~ msgid` / `#~ msgstr` indicate removed/legacy strings kept for translator history.
- Many entries in this chunk still have empty `msgstr ""` (untranslated).

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt`) and locale runtime.
- `util-linux` binaries emitting these strings via `_()` wrappers.
- Correct placeholder compatibility with C format macros (`%s`, `%d`, `%<PRId64>`, etc.).

### Integration Role
This `.po` file is compiled into a `.mo` catalog used when `LANG/LC_MESSAGES=ka*`. It directly affects CLI help text, warnings, and errors across core system utilities, so translation quality impacts operability of admin workflows in Georgian locales.

### Risks
- Empty translations fall back to English, causing mixed-language UX.
- `fuzzy` entries may be semantically wrong.
- `c-format` mismatch (missing/reordered specifiers) can cause runtime formatting errors or broken output.
- Security/ops messages (`setpriv`, `unshare`, `switch_root`, `umount`) require high accuracy; mistranslation can mislead privileged operations.
- This chunk begins mid-stream (`ID\n"`), so local context boundary artifacts are possible in this partial view.

### Study Notes
- Prioritize review of:
  1. Privilege/namespace tools (`setpriv*`, `unshare`, `setarch`).
  2. Storage/system-critical tools (`swapon/off`, `switch_root`, `umount`, `zramctl`).
  3. Interactive TTY tools where prompts matter (`agetty`, `script*`, `more`, `pg`).
- Run strict placeholder validation (`msgfmt --check-format`) before release.
- Resolve `fuzzy` and empty `msgstr` entries in high-impact commands first.
