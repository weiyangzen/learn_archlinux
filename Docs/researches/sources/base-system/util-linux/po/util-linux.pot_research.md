# Research: sources/base-system/util-linux/po/util-linux.pot

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/util-linux.pot`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/util-linux.pot/chunk-c537a741138d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/util-linux.pot/chunk-c537a741138d-00002-of-00003_research.md` |
| 3 | 524288-560397 | `Docs/researches/chunks/sources/base-system/util-linux/po/util-linux.pot/chunk-c537a741138d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c537a741138d-00001-of-00003`

## `sources/base-system/util-linux/po/util-linux.pot` (Chunk `c537a741138d-00001-of-00003`)

### Purpose
`util-linux.pot` is the gettext template catalog for util-linux user-facing text.  
This chunk contains `msgid` entries for many tools (notably `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, `misc-utils/*`, `lsfd-cmd/*`) plus translator comments and source references.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: util-linux 2.43.devel-179-830f7`
  - `POT-Creation-Date: 2026-04-01`
  - placeholders for `Language`, `Plural-Forms`, translators, etc.
- gettext structure:
  - `msgid` (source string), empty `msgstr` (template)
  - `#, c-format` marks format-checked strings (`%s`, `%ju`, `%<PRIu64>`, etc.)
  - plural forms via `msgid` / `msgid_plural`
  - translator notes (`TRANSLATORS:`), including constraints like short labels and `rpmatch()` yes/no behavior
- UX/safety-relevant message domains in this chunk:
  - partitioning/destructive operations (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`)
  - mount/umount error normalization (`libmount`)
  - auth/session/login flows (`login`, `su`, `sulogin`, `chsh`, `chfn`)
  - filesystem probing/validation (`blkid`, `findmnt`, `fsck*`)

### Dependencies
- Build-time i18n toolchain: gettext extraction/merge tooling (`xgettext`, `msgmerge`, `msgfmt`) implied by POT format.
- Runtime translation consumers:
  - util-linux binaries and libs linked with gettext/libintl interfaces.
  - locale environment (`LANG`, `LC_*`, `LANGUAGE`) affects message selection.
- Cross-module coupling is visible via source refs (`libfdisk`, `libmount`, command frontends) sharing common error/help strings.

### Integration role
- Serves as the canonical source text inventory for translators.
- Ensures consistent phrasing across many commands and libraries.
- Carries operator-facing safety prompts/warnings that directly impact irreversible actions (disk writes, signature wipes, repartitioning, login/auth failures).

### Risks
- Format-string translation errors (`c-format`) can cause runtime misreporting or crashes if placeholders are altered.
- Inconsistent translation of destructive prompts (“write table”, “remove signature”, yes/no flows) can increase operator error risk.
- Pluralization and unit-string mistakes can misstate sizes/counts.
- This is chunk 1/3; conclusions are partial until remaining catalog sections are reviewed.

### Study notes
- For research mapping, group strings by subsystem path prefix (`disk-utils`, `libfdisk`, `libmount`, `login-utils`, `misc-utils`) to trace UX ownership.
- Prioritize review of strings tied to destructive actions and authentication prompts.
- Track deprecation signals already present in strings (e.g., DOS compatibility/cylinder units/deprecated options) to understand migration direction.
- Watch translator constraints embedded in comments; they are part of functional correctness, not just style.

### Chunk 2: `chunk-c537a741138d-00002-of-00003`

### `sources/base-system/util-linux/po/util-linux.pot` (chunk `c537a741138d-00002-of-00003`)

**Purpose**
- This chunk is a mid-file slice of the util-linux translation template (`.pot`), containing English source strings (`msgid`) and empty translation targets (`msgstr`) for many CLI tools.
- It centralizes user-facing text: usage/help, errors, warnings, status lines, and table column labels.

**Important symbols/configuration**
- `#:` source references map each string to C files/line numbers (e.g., `misc-utils/hardlink.c:...`, `sys-utils/mount.c:...`), which is critical for traceability.
- `#, c-format` marks format-checked strings with placeholders (`%s`, `%d`, `%<PRId64>`, etc.); translators must preserve format semantics.
- Pluralization is present via `msgid`/`msgid_plural` + `msgstr[0..]`.
- Translator guidance appears in comments (`TRANSLATORS:`), including fixed tokens and formatting constraints.
- Option/help text encodes CLI contracts (mutual exclusions, required args, supported enum values).

**Dependencies**
- GNU gettext-style i18n flow (xgettext/msgmerge/msgfmt conventions).
- Tight coupling to many source modules in `misc-utils/`, `schedutils/`, `sys-utils/`, and `term-utils/`.
- Depends on libc/kernel-facing APIs indirectly through surfaced diagnostics (ioctl/procfs/sysfs/pidfd/namespace/RTC/block/IPC paths reflected in messages).

**Integration role**
- Acts as the canonical extraction artifact from C sources for downstream locale `.po` files.
- Changes here mirror feature and UX evolution across util-linux commands; translators and packagers consume it to produce localized runtime messages.
- Because this chunk spans dozens of commands, it is a cross-cutting interface layer between low-level system behavior and end-user/operator UX.

**Risks**
- Placeholder mismatch risk in translations (`c-format` strings) can cause runtime errors or misleading output.
- Semantics-sensitive flags/options in help text can be mistranslated (especially destructive operations like `wipefs`, `blkdiscard`, `swapon/swapoff`, `mount/umount`).
- Drift risk: source option behavior may change faster than translations.
- In this chunk, boundaries are partial (starts/ends mid-context), so standalone interpretation of some strings can be ambiguous.

**Study notes**
- The chunk reveals major functional surfaces of util-linux:
  - File dedup/linking and reflink logic (`hardlink`)
  - Process/signal/pidfd handling (`kill`, `waitpid`)
  - Logging protocols (`logger`, RFC3164/5424, journald)
  - Block/storage introspection and destructive ops (`lsblk`, `wipefs`, `blkdiscard`, `blkzone`, `losetup`, `zramctl`)
  - CPU/memory/scheduler controls (`lscpu`, `chcpu`, `chmem`, `chrt`, `ionice`, `taskset`, `uclampset`)
  - Namespaces/privileges (`nsenter`, `unshare`, `setpriv`, `setarch`)
  - IPC tools (`ipcmk`, `ipcrm`, `ipcs`, `lsipc`)
  - Clock/RTC stack (`hwclock`, `rtcwake`, `uuid*`)
  - Mount lifecycle (`mount`, `umount`, `mountpoint`, `switch_root`)
- Useful follow-up for repository research: map each referenced C file to subsystem ownership and identify high-risk strings (format-heavy, destructive-command warnings, mutually exclusive option diagnostics) for translation QA focus.

### Chunk 3: `chunk-c537a741138d-00003-of-00003`

## `sources/base-system/util-linux/po/util-linux.pot` (CHUNK `c537a741138d-00003-of-00003`)

### Purpose
This chunk is a gettext POT template segment containing translatable `msgid` strings for util-linux terminal/text utilities. It captures CLI help, runtime status messages, and error diagnostics.

### Important symbols and configuration surfaced by strings
- **`term-utils` tools covered**: `mesg`, `script`, `scriptlive`, `scriptreplay`, `setterm`, `ttymsg`, `wall`, `write`.
- **`text-utils` tools covered**: `bits`, `col`, `colcrt`, `colrm`, `column`, `hexdump`, `line`, `more`, `pg`, `rev`, `ul`.
- **Behavioral/config modes visible from options**:
  - `script*`: logging streams (`--log-in/--log-out/--log-io`), timing (`-T/-t`), format (`classic|advanced`), echo mode (`auto|always|never`), output limit.
  - `scriptreplay`: stream select (`out|in|signal|info`), CR mode (`auto|never|always`), replay speed/divisor.
  - `setterm`: terminal capability toggles, colors, powersave, bell params, console/message controls.
  - `column`: table/JSON output, tree mode, column order/hide/right/truncate/wrap, separators, colorization.
- **Validation/error contracts** are explicit: mutual exclusivity (`--command` vs `--` command; `--log-io` vs classic), required options (`--table` for `--table-*`, timing/data files), parse failures, unsupported mode names.

### Dependencies indicated
- **Build-time i18n**: gettext/xgettext workflow (`msgid`, `msgstr`, source refs).
- **Runtime system interfaces inferred from messages**: PTY handling, `fcntl`, `tcgetattr`, terminfo, `klogctl`, session/user lookup, file IO, regex/search handling in pagers.
- **Formatting safety**: many `#, c-format` entries and plural forms (`msgid_plural`) require strict placeholder consistency across translations.

### Integration role
This file is the localization source-of-truth for util-linux user-facing text. Source files referenced in comments (e.g., `term-utils/script.c:...`) generate these keys; translators produce `.po` files from this template; localized binaries consume compiled message catalogs at runtime.

### Risks
- Changing `msgid` text breaks translation matching and increases l10n churn.
- `c-format` placeholders (`%s`, `%d`, `%<PRIu64>`, etc.) are high-risk for translator mistakes if not validated.
- Option/help text drift can desync docs vs actual parser behavior.
- Deprecated alias messaging must stay aligned with parser support to avoid user confusion.

### Study notes
- This chunk is the tail section of the POT and is dense in **terminal/session tooling** and **table/pager formatting** paths.
- For behavior tracing, follow the embedded source references first (especially around option parse errors and mutually exclusive mode checks).
- Prioritize reviewing `script*`, `setterm`, and `column` code paths: they expose the richest state/config surface in this chunk.
