## `sources/base-system/util-linux/po/ko.po` (chunk `e34d01a62b7a-00003-of-00004`)

### Purpose
This chunk is a Korean GNU gettext catalog segment for `util-linux`. It localizes CLI help/error/output strings for many tools in `sys-utils/*` and `term-utils/*` (e.g., `dmesg`, `eject`, `fallocate`, `flock`, `hwclock`, `ipc*`, `mount/umount`, `nsenter`, `unshare`, `swapon`, `zramctl`, `agetty`, `script`, etc.).

### Important Symbols / Localization Mechanics
- `msgid` / `msgstr`: English source string to Korean translation mapping.
- Source anchors like `#: sys-utils/dmesg.c:330` tie each string to exact C file/line.
- `#, c-format`: format-string safety context (`%s`, `%d`, `%<PRIu64>`, positional `%1$s`).
- Plural handling via `msgid_plural` and `msgstr[0]` appears in multiple entries.
- Translator guidance comments exist for strict behavior (e.g., keep specific literals like `on|off`, command names, `strftime` order semantics).
- One `#, fuzzy` entry is present (`prlimit` usage line), indicating potentially unreviewed translation.

### Dependencies
- Build/runtime i18n dependency is GNU gettext (`.po` -> `.mo` flow).
- Hard dependency on upstream C format contracts in referenced files; placeholder count/order must match.
- Semantics depend on CLI parsers in util-linux (some tokens in messages correspond to exact accepted arguments).

### Integration Role
- This file is part of util-linux localization packaging; it does not change program logic but directly affects:
  - user-facing help/usage clarity,
  - diagnostics and operator behavior,
  - script/operator interpretation when reading localized errors.

### Risks Noted in This Chunk
- Format placeholder mismatch risk in `c-format` entries (high impact: runtime formatting issues).
- Option/argument semantic drift risk in translation (e.g., implying behavior different from actual CLI).
- `fuzzy` entries may ship stale text if not finalized.
- Some strings in this slice look linguistically awkward/inconsistent; likely low runtime risk but medium usability risk.
- Mixed translated/untranslated technical tokens can confuse users if not consistently preserved.

### Study Notes
- When reviewing this file, prioritize:
  1. `c-format` parity checks (including positional args and plural forms).
  2. Entries with translator warnings/comments (must preserve exact literals).
  3. `fuzzy`-flagged messages for final validation.
  4. High-frequency operational tools (`mount`, `umount`, `swapon`, `hwclock`, `nsenter`, `unshare`) for clarity and correctness.
