# Research: sources/base-system/util-linux/po/uk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/uk.po`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/uk.po/chunk-1aea8199a4fd-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/uk.po/chunk-1aea8199a4fd-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/uk.po/chunk-1aea8199a4fd-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/util-linux/po/uk.po/chunk-1aea8199a4fd-00004-of-00005_research.md` |
| 5 | 1048576-1053091 | `Docs/researches/chunks/sources/base-system/util-linux/po/uk.po/chunk-1aea8199a4fd-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1aea8199a4fd-00001-of-00005`

## `sources/base-system/util-linux/po/uk.po` (chunk `1aea8199a4fd-00001-of-00005`)

### Purpose
- GNU gettext PO catalog for Ukrainian (`Language: uk`) translations in util-linux.
- Maps English `msgid` strings to Ukrainian `msgstr` across many utilities (`fdisk`, `sfdisk`, `mkswap`, `fsck`, `partx`, `libfdisk`, shared headers).

### Important symbols/configuration
- PO metadata defines translation context and lifecycle:
  - `Project-Id-Version: util-linux 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-03-26`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic)
- Source references (`#:`) tie each message to exact C source files/lines.
- Extensive use of format strings (`%s`, `%d`, `%ju`, `%<PRIu64>`) and plural blocks (`msgid_plural` + `msgstr[0..3]`).

### Dependencies
- Build-time: gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and util-linux i18n integration.
- Runtime: locale environment (`LANG/LC_MESSAGES=uk_*`) and gettext lookup domains used by util-linux binaries.

### Integration role
- Central localization layer for user-visible CLI text: usage/help output, prompts, warnings/errors, partition-type names, and diagnostics from both app code and `libfdisk`.
- Shared strings in headers (`include/c.h`, `pt-gpt-partnames.h`, `pt-mbr-partnames.h`) propagate to multiple tools consistently.

### Risks observed in this chunk
- Placeholder/format mismatch risk is high due many printf-style tokens and plural forms.
- Semantic drift risk: a few entries look suspicious in this chunk (example patterns where meaning seems shifted, such as “invalid start argument” translated like “invalid length”, and “Minimum size...” rendered as “Maximum size...”).
- Behavior-sensitive prompts can be risky if translated incorrectly (confirmation tokens, yes/no flows).
- Chunk ends mid-message, so this is a partial view and not a complete validation of file consistency.

### Study notes
- Validate with strict checks: `msgfmt --check --check-format`.
- Audit high-risk entries first:
  - destructive operations (`write partition table`, `wipe`, `discard`, delete prompts)
  - numeric/size boundary messages
  - all `%...` specifiers and pluralized forms.
- Compare Ukrainian strings against upstream POT for semantic accuracy, not only syntax.
- Re-check entries where untranslated literals (`yes`, `y/n`) may be intentionally required by parsing logic.

### Chunk 2: `chunk-1aea8199a4fd-00002-of-00005`

### `sources/base-system/util-linux/po/uk.po` (chunk `1aea8199a4fd-00002-of-00005`)

- **Purpose**: Ukrainian localization catalog for `util-linux`, covering runtime diagnostics and CLI help text across many subsystems.
- **Observed scope in this chunk**:
  - `libfdisk` GPT/SGI/Sun disklabel validation, partition editing, geometry warnings.
  - `libmount` mount/umount error mapping and post-mount failure states.
  - `login-utils` (`chfn`, `chsh`, `login`, `su`, `sulogin`, `lslogins`, etc.) auth/session/account UX.
  - `misc-utils` and `lsfd-cmd` large option/help surfaces (`blkid`, `findmnt`, `lsblk`, `kill`, `logger`, `hardlink`, `fincore`, etc.).
- **Important i18n symbols/configuration**:
  - `msgid`/`msgstr` pairs with source refs (`file:line`) for traceability.
  - `#, c-format` entries: strict placeholder compatibility (`%s`, `%d`, `%ju`, `%<PRId64>`, etc.).
  - Plurals via `msgid_plural` + `msgstr[0..3]` (Ukrainian 4-form plural handling visible here).
  - Translator directives/comments (e.g., “Don’t translate `e ` classifier”).
  - At least one `#, fuzzy` entry appears in this chunk (translation quality flag).
- **Dependencies**:
  - GNU gettext toolchain and runtime lookup.
  - Direct dependency on stable English `msgid` strings emitted by referenced C sources.
  - Formatting behavior depends on libc `printf`-style specifiers and locale plural rules.
- **Integration role**:
  - Central user-facing text layer for low-level system tools; affects diagnostics, safety warnings, and command discoverability.
  - Tightly coupled to option names and semantics (`--json`, `--output`, `--filter`, etc.), so translation accuracy impacts operability.
- **Risks**:
  - Placeholder drift or ordering errors can break output or crash paths in formatted messages.
  - Fuzzy/stale translations may mislead in high-risk operations (partitioning/mounting/auth).
  - Option-token mistranslation (flags, literals, `LABEL=`, `UUID=`, `always|never|auto`) can cause user error.
  - Potential encoding/chunk-boundary artifact at chunk start (`� ...`) should be validated against full file UTF-8 integrity.
- **Study notes**:
  - This chunk is a cross-cutting “UX surface map” of util-linux: storage, mount, identity/session, proc/sys introspection.
  - Good follow-up review targets: all `c-format` entries, all plural blocks, and all `fuzzy` entries in `uk.po`.

### Chunk 3: `chunk-1aea8199a4fd-00003-of-00005`

## `sources/base-system/util-linux/po/uk.po` (chunk `00003/00005`)

- **Purpose**: Ukrainian gettext catalog segment for `util-linux`, mapping English `msgid` strings to Ukrainian `msgstr` for help text, runtime errors, status lines, and table column labels across many binaries.
- **What this chunk covers**: Mostly `misc-utils`, `schedutils`, and `sys-utils` tools (`pipesz`, `uuidd`, `uuidgen`, `waitpid`, `wipefs`, `chrt`, `coresched`, `taskset`, `blkdiscard`, `blkzone`, `chcpu`, `chmem`, `dmesg`, `eject`, `fallocate`, `flock`, `fstrim`, `hwclock`, `ipcmk/ipcrm/ipcs/lsipc`, `irqtop/lsirq`, `lscpu`, `lsmem`, `lsns`, `losetup`, etc.).
- **Important symbols/configuration visible in strings**:
  - CLI/API surface: many long options (`--json`, `--output`, `--noheadings`, `--timeout`, `--force`, etc.) and usage signatures.
  - Kernel/interface coupling surfaced in messages: `SCHED_*` policies, `CONFIG_SCHED_CORE`, `PF_NO_SETAFFINITY`, `sd_listen_fds()`, many `ioctl` families (`BLK*`, `FITRIM`, `RTC_*`).
  - Formatting constraints: heavy use of `c-format` placeholders (`%s`, `%d`, `%ju`, `%<PRIu64>`, etc.) and plural forms (`msgid_plural` with Ukrainian plural indexes `[0..3]`).
  - Translation state marker present: at least one `#, fuzzy` entry in `blkpr` text.
- **Dependencies/integration role**:
  - This file is consumed by gettext/libintl at runtime or install-time MO compilation; source references (`#: path:line`) tie strings back to C files.
  - It is a cross-cutting UX layer for nearly all util-linux command families; translation correctness directly affects CLI usability, scripting diagnostics, and operator troubleshooting.
- **Risks in this chunk**:
  - Placeholder mismatch or reordered format tokens can break output or cause runtime formatting issues.
  - `fuzzy`/stale translations can drift from current behavior/options.
  - Terminology inconsistency across related tools (`trim/discard`, scheduler and IPC terms) may confuse users.
  - Minor linguistic/typo quality issues are visible in some entries; they can reduce trust/readability.
- **Study notes**:
  - Validate `msgfmt --check-format` and plural-rule correctness early.
  - Prioritize review of safety-critical/destructive command wording (`wipefs`, `blkdiscard`, `fallocate`) and scheduling/system-control tools.
  - Track entries with kernel-feature gating text (`unsupported`, `not configured`) since they encode important operational expectations.

### Chunk 4: `chunk-1aea8199a4fd-00004-of-00005`

## `sources/base-system/util-linux/po/uk.po` (chunk `chunk-1aea8199a4fd-00004-of-00005`)

### Purpose
This chunk is a Ukrainian gettext catalog segment for `util-linux`, covering user-facing strings from many tools (`mount/umount`, namespace tools, privilege tools, swap/zram/watchdog tools, terminal tools, text filters/pagers). It localizes CLI help, diagnostics, warnings, and status output.

### Important symbols/configuration
- `msgid` / `msgstr`: English source string to Ukrainian translation mapping.
- `msgid_plural` + `msgstr[0..3]`: Ukrainian plural handling (4-form plural usage appears consistently in this chunk).
- `#, c-format`: format-string-sensitive entries (`%s`, `%d`, `%ju`, `PRI*` macros) that must preserve placeholders.
- `#, fuzzy`: at least one uncertain translation marker (`prlimit.c` usage line).
- `#:` source references: ties each string to specific C files/lines (important for maintenance and review).
- `#~`: obsolete/removed historical translations retained for translator context.

### Dependencies
- GNU gettext workflow (`xgettext/msgmerge/msgfmt`) and runtime NLS loading in util-linux.
- Tight coupling to source option syntax and command tokens from:
  - `sys-utils/*` (mount/nsenter/unshare/setpriv/swapon/zramctl/etc.)
  - `term-utils/*` (agetty/script/more/write/wall/setterm/etc.)
  - `text-utils/*` (column/hexdump/pg/more/etc.)

### Integration role
This file is part of the i18n layer. It does not change behavior directly, but it shapes operator UX, troubleshooting clarity, and safe command usage in Ukrainian locales. Build/runtime integration depends on compiled message catalogs matching current source strings.

### Risks observed in this chunk
- One clearly untranslated/empty item: `umount.c` `-g, --graceful` has empty `msgstr`.
- Potential command-token drift in help text (some command names appear translated even where translators are warned not to translate command words), which can mislead copy-paste usage.
- Placeholder integrity risk in many `c-format` strings; any mismatch can break runtime formatting.
- `fuzzy` entries may indicate stale or not fully reviewed translations.
- Mixed old `#~` entries suggest churn; stale guidance can confuse maintainers.

### Study notes
- Prioritize QA on: placeholder parity, untranslated entries, and command-token preservation.
- Cross-check high-impact tools first: `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `script/more/column`.
- For this chunk specifically, verify `umount --graceful` translation completeness and any “do not translate command name” violations.

### Chunk 5: `chunk-1aea8199a4fd-00005-of-00005`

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
