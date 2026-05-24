## CHUNK Notes: `sources/base-system/util-linux/po/zh_TW.po` (bytes 524288–786432)

### Purpose
This chunk is a Traditional Chinese (`zh_TW`) GNU gettext catalog for `util-linux` CLI text: help output, status labels, error messages, and interactive prompts across many utilities.

### Important symbols / structure
- `#: path:line` maps each message to C sources (e.g., `sys-utils/ipcs.c`, `lscpu.c`, `mount.c`, `unshare.c`, `term-utils/*`, `text-utils/*`).
- `msgid` = original English string; `msgstr` = zh_TW translation.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `msgid_plural` / `msgstr[0]` handles plural forms.
- `#~` entries are obsolete/deprecated historical translations.
- Some `msgstr ""` are empty (untranslated), meaning fallback behavior is likely needed at runtime.

### Dependencies
- Built/validated via gettext toolchain (`msgfmt`-style format checks).
- Strong runtime coupling to util-linux format strings in C (`%d`, `%u`, `%ju`, `%<PRIu64>`, tabs/newlines, etc.).
- Depends on locale selection at runtime (`LANG`/`LC_MESSAGES`) for activation.

### Integration role
- Provides localization for a very broad surface:
  - IPC tools: `ipcs`, `lsipc`
  - Interrupt/CPU/memory/ns tools: `irqtop`, `lsirq`, `lscpu`, `lsmem`, `lsns`
  - Mount/namespace tools: `mount`, `umount`, `nsenter`, `unshare`
  - Privilege/process tools: `setpriv`, `setarch`, `setsid`, `renice`, `prlimit`
  - Swap/zram/loop/watchdog: `swapon`, `swapoff`, `losetup`, `zramctl`, `wdctl`
  - Terminal/text tools: `agetty`, `script*`, `more`, `column`, `hexdump`, `pg`, etc.
- This file directly affects user-facing UX and script-consumed output in zh_TW environments.

### Risks
- High volume of `fuzzy` entries indicates drift from upstream English text.
- Potential placeholder/type mismatches in fuzzy entries (`%lu` vs `%ju`, spacing/tab/newline changes) can cause runtime formatting issues or broken output.
- Script-sensitive strings (explicitly noted in comments for `ipcs`) can break automation if wording/format shifts.
- Security/admin guidance text (`mount`, `nsenter`, `setpriv`, `swapon`) being mistranslated or stale can mislead operators.

### Study notes
- Prioritize review of:
  1. `fuzzy` + format-specifier-bearing strings.
  2. Empty `msgstr` in operational/error/help paths.
  3. Script-stable outputs (`ipcs` blocks) where format compatibility matters.
- Run strict format validation after edits and spot-check key utilities in a zh_TW locale.
