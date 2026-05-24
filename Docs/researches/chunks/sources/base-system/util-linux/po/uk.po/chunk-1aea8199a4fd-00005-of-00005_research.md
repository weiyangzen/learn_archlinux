## `sources/base-system/util-linux/po/uk.po` (CHUNK: 1048576-1053091)

### Purpose
This chunk is part of the Ukrainian gettext catalog for `util-linux`, and specifically shows many **obsolete/deactivated translations** (`#~ msgid` / `#~ msgstr`). It preserves historical CLI/help/error strings rather than active runtime strings.

### Important Symbols / Configuration
- PO markers:
  - `#~` indicates removed/obsolete translation units.
  - `msgid` is source English text; `msgstr` is Ukrainian translation.
- Visible domains of strings:
  - privilege/auth messages (`only root...`, `incorrect password`)
  - `script`/`scriptreplay`-style options (`--append`, `--command`, `--timing`, `--typescript`, `--divisor`, `--maxdelay`)
  - PTY/session/runtime errors (`openpty failed`, `out of pty's`, stdout write/read failures)
  - parsing/format diagnostics (CPU list/mask parsing, timing line format)
  - generic format strings (`%s`, `%04d`, `%15s: %s`) requiring strict placeholder parity.

### Dependencies
- GNU gettext PO tooling and build pipeline (`msgfmt`/localization extraction workflows).
- Upstream `util-linux` command sources that define these `msgid` values.
- Runtime i18n layer that loads compiled catalogs (`.mo`) from this PO source (though these obsolete entries are typically not compiled into active output).

### Integration Role
This file serves localization maintenance and translation history for the base-system package. Even obsolete entries help translators recover prior wording when strings reappear or are refactored.

### Risks
- Placeholder mismatch risk (`%s`, `%d`, width specifiers) if entries are reactivated without validation.
- Terminology drift: obsolete translations may be outdated stylistically or technically.
- Option/help text drift: CLI flags in obsolete messages may no longer match current command behavior.

### Study Notes
- Treat this chunk as archival context, not definitive current UX text.
- For active-string analysis, focus on non-`#~` entries in the same file.
- If auditing translation quality, run format-checking (`msgfmt --check-format`) and compare against current upstream `msgid` set.
