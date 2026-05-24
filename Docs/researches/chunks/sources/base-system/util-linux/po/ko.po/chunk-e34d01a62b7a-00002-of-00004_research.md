## CHUNK Notes: `sources/base-system/util-linux/po/ko.po` (bytes 262144–524288)

### Purpose
This chunk is a Korean gettext catalog segment for `util-linux`, mapping English `msgid` runtime/help strings to Korean `msgstr` text. It localizes CLI UX across many utilities (mount/login/misc/sched/sys tools), including errors, usage text, and option help.

### Important symbols and configuration cues
- PO mechanics present: `msgid`, `msgstr`, `#, c-format`, `msgid_plural`, `msgstr[0]`, `#, fuzzy`.
- Source mapping via `#:` points to many subsystems:
  - `libmount/*` (mount/umount, idmap/loop/verity hooks)
  - `login-utils/*` (`login`, `chfn`, `chsh`, `su`, `sulogin`, `lslogins`, etc.)
  - `misc-utils/*` (`blkid`, `findmnt`, `lsblk`, `wipefs`, `logger`, etc.)
  - `schedutils/*` (`chrt`, `taskset`, `ionice`, `uclampset`, `coresched`)
  - `sys-utils/*` (`dmesg`, `blkdiscard`, `blkzone`, `chcpu`, `chmem`, etc.)
- Translator constraints are embedded and important, e.g.:
  - Do not translate classifier prefixes like `"e "`.
  - Keep format placeholders intact (`%s`, `%d`, `%<PRId64>`, reordered `%2$s` forms).

### Dependencies
- Depends on GNU gettext toolchain and runtime locale loading.
- Strong coupling to upstream source strings: any `msgid` changes in C code invalidate translations.
- Depends on C format-string compatibility rules for safe runtime interpolation.

### Integration role
- Central i18n layer consumed by many binaries in util-linux.
- A single catalog affects user-visible behavior for diagnostics/help across authentication, storage, mounting, process control, and scheduling tools.
- Acts as both UX text and implicit documentation for option semantics (mutual exclusions, required flags, destructive warnings).

### Risks observed in this chunk
- **Format-string risk**: mistranslating/removing placeholders can break runtime output or crash paths.
- **Semantic drift**: security/destructive messages (`wipefs`, `blkdiscard`, auth failures) must remain exact; softened or ambiguous wording can mislead operators.
- **Fuzzy entries** indicate potentially outdated translations.
- **Terminology inconsistency/typos** visible in some Korean strings may reduce clarity in operational scenarios.
- **Partial-file limitation**: this is mid-file; consistency/plural handling must be checked globally.

### Study notes
- Prioritize QA for:
  - `c-format` entries and placeholder order.
  - Auth/security and destructive-operation messages.
  - Option-relationship messages (mutually exclusive, required arguments).
- Run gettext validation (`msgfmt --check`) and targeted runtime smoke tests for high-impact tools (`login`, `su`, `mount/umount`, `lsblk/findmnt`, `wipefs`, `dmesg`).
- Review `#, fuzzy` entries first; they are likely translation debt hotspots.
