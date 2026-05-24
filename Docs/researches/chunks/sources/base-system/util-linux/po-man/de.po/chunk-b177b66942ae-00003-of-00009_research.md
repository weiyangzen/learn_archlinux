## `sources/base-system/util-linux/po-man/de.po` (chunk `b177b66942ae-00003-of-00009`)

### Purpose
German localization catalog for util-linux manpages (`po-man`). This chunk is heavily focused on translated docs for `lsfd(1)`, and also contains sections for `blkid(8)`, `cal(1)`, `copyfilerange(1)`, `enosys(1)`, `exch(1)`, `fadvise(1)`, `fincore(1)`, `findfs(8)`, `findmnt(8)`, `getino(1)`, `getopt(1)`, `hardlink(1)`, and start of `kill(1)`.

### Important symbols/configuration in this chunk
- CLI/API-sensitive tokens and flags: `--output`, `--filter`, `--summary`, `--json`, `--pid`, `--probe`, `--match-token`, `--reform`, `--poll`, `--verify`, `--reflink`, etc.
- Environment/config variables that must remain exact:
  - `BLKID_CONF`, `BLKID_FILE`, `LIBBLKID_DEBUG`
  - `LIBMOUNT_FSTAB`, `LIBMOUNT_MTAB`, `LIBMOUNT_DEBUG`
  - `POSIXLY_CORRECT`, `GETOPT_COMPATIBLE`
- Placeholder/meta tokens that must be preserved exactly: `{colon}`, `{plus}`, `{underscore}`, `{asterisk}`.
- AsciiDoc/manpage markup-sensitive formatting: `*bold*`, `_italics_`, backticks, and command blocks.

### Dependencies
- Source linkage is explicit via `#:` references to upstream AsciiDoc files (e.g., `../lsfd-cmd/lsfd.1.adoc`), so this PO file depends on those msgids staying in sync.
- Toolchain dependency is gettext-style (`msgid`/`msgstr`) localization flow for translated manpages.
- Semantic dependency on Linux/kernel interfaces described in text (`/proc/*`, `copy_file_range(2)`, `cachestat(2)`, `mincore(2)`, seccomp/syscalls, namespaces, pidfd, etc.).

### Integration role
Acts as the German documentation layer in util-linux manpage generation. It does not change runtime behavior of binaries, but directly affects correctness/usability of command documentation for German users (including copy-paste examples and option semantics).

### Risks observed in this chunk
- **Command example localization risk:** some translated command snippets/local operators appear changed (e.g., localized boolean words in shell filters), which can break copy-paste execution.
- **Markup/placeholders risk:** any accidental change to placeholders (`{plus}`, `{colon}`), option spellings, or quoting can corrupt rendered docs or command meaning.
- **Stability warnings must stay accurate:** several entries explicitly warn output/column schemas are unstable (`lsfd`, `findmnt`); mistranslation could cause scripting misuse.
- **Partial-chunk boundary risk:** chunk ends mid-`kill(1)` option text, so validation must continue in adjacent chunks for completeness/consistency.

### Study notes
- `lsfd(1)` is the densest segment: output columns, filter grammar, counter/summary behavior, and container/SELinux caveats are key knowledge areas.
- `blkid(8)` section is rich in probing modes, cache behavior, and exit codes—important for automation.
- `findmnt(8)` and `getopt(1)` sections are option-heavy and syntax-sensitive; prioritize exactness of examples and parameter semantics during review.
