## CHUNK Notes: `sources/base-system/util-linux/po/ru.po` (bytes 262144–524288)

### Purpose
This chunk is a Russian gettext catalog segment for util-linux. It localizes user-facing strings (errors, warnings, prompts, and CLI help) across many subsystems, not code logic itself.

### Important symbols/configuration
- `msgid` / `msgstr`: source English string and Russian translation.
- `#:` references map each string to C sources (for traceability), e.g.:
  - `libfdisk/src/sgi.c`, `libfdisk/src/sun.c`
  - `libmount/src/context_mount.c`, `context_umount.c`
  - `login-utils/*`, `misc-utils/*`, `schedutils/*`, `sys-utils/*`
- `#, fuzzy`: translation marked uncertain/outdated.
- `msgid_plural` + `msgstr[0..2]`: Russian plural forms are actively used.
- `#, c-format`: placeholders (`%s`, `%d`, `%ju`, etc.) must stay format-safe.
- Translator directives appear (e.g., do not translate classifier prefix `"e "`), which are semantically important for logging/parsing.

### Dependencies
- GNU gettext ecosystem (`.po` -> compiled `.mo`), locale runtime (`LC_MESSAGES`, `setlocale`).
- Tight coupling to util-linux message IDs emitted in C code.
- Format compatibility depends on libc `printf`-style handling and exact placeholder preservation.

### Integration role
This chunk feeds localized UX for:
- Disk/partition tooling (SGI/Sun labels, overlap/gap diagnostics).
- Mount/umount error normalization (libmount mapping from errno/state to readable text).
- Authentication/account tools (`login`, `su`, `chsh`, `chfn`, `sulogin`, `lslogins`).
- Device/filesystem utilities (`blkid`, `lsblk`, `findmnt`, `wipefs`, `uuid*`, `kill`, etc.).
- Scheduler tools (`chrt`, `taskset`, `ionice`, `uclampset`, `coresched`).

It is high-impact because these strings appear during system administration, recovery, and security-sensitive workflows.

### Risks observed in this chunk
- Multiple empty `msgstr ""` entries (untranslated output).
- Many `fuzzy` entries: likely stale after upstream msgid changes.
- Potential format-string drift risk in `c-format` entries (placeholder count/order/type must match exactly).
- Some wording inconsistencies/transliteration noise in help text and capitalization (may reduce operator clarity).
- Security/ops critical prompts (login/sulogin/mount errors) require precise translation; ambiguity can cause wrong operator action.
- Special classifier prefixes (`"e "`) must remain untouched or downstream parsing/severity handling can break.

### Study notes
- Prioritize QA on:
  1. `fuzzy` entries,
  2. empty translations,
  3. all `c-format` messages,
  4. security/recovery prompts.
- Validate with gettext checks (`msgfmt` format checks) and compare against current POT for drift.
- Review consistency of option/help terminology across related commands (`--json`, `--output`, `--noheadings`, etc.).
- Treat this as an operational reliability surface: translation quality here directly affects troubleshooting and incident response speed.
