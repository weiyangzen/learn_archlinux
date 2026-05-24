# Research: sources/base-system/util-linux/po-man/pl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po-man/pl.po`
Chunk count: 8

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00001-of-00008_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00002-of-00008_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00003-of-00008_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00004-of-00008_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00005-of-00008_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00006-of-00008_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00007-of-00008_research.md` |
| 8 | 1835008-2051208 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/pl.po/chunk-41638a1ead90-00008-of-00008_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-41638a1ead90-00001-of-00008`

## `sources/base-system/util-linux/po-man/pl.po` (chunk `00001/00008`)
### Purpose
Polish gettext catalog for util-linux manpages (`msgid` English source strings, `msgstr` Polish translations). This chunk covers shared manpage fragments (`man-common/*`) plus large parts of `disk-utils/*` docs (`addpart`, `blockdev`, `cfdisk`, `fdisk`, `fsck`, `mkfs*`, `partx`, `raw`, `resizepart`, `sfdisk`).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: util-linux-man-2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-21`
  - `Plural-Forms: nplurals=3; ...` (critical for Polish plural logic)
- Structural markers:
  - `#:` source refs (e.g., `../disk-utils/fdisk.8.adoc:...`) tie each entry to upstream AsciiDoc.
  - flags like `fuzzy`, `no-wrap` indicate review status / formatting behavior.
- Placeholder-sensitive strings:
  - `{command}`, `{configfile}`, `{lib}`, `{firstversion}`, `%1`, and inline markup (`*...*`, `_..._`) must remain semantically intact.

### Dependencies
- Depends on upstream util-linux manpage source strings from `*.adoc`.
- Depends on gettext/PO processing in the documentation build path (msg extraction + localized output generation).
- High coupling to shared reusable fragments in `man-common/*` (one translation affects many manpages).

### Integration role
This file is the localization layer for Polish man docs in util-linux packaging. It centralizes translations for both common snippets and command-specific manuals, so downstream builds can emit Polish manpages consistently across many tools.

### Risks observed in this chunk
- Multiple `#, fuzzy` entries suggest potentially stale or unreviewed translations.
- At least one untranslated entry (`msgstr ""`) appears (e.g., `LIBSMARTCOLS_JSON` description).
- Semantic drift risk: some fuzzy strings still reflect old meanings (e.g., hyperlink/mountpoint wording reused for newer `--annotate`/`--hyperlink` text).
- Translator comments (`FIXME`) indicate known syntax/argument mismatches (`_mode_` vs `_when_`).
- Placeholder/markup integrity is fragile; incorrect edits could break rendered man formatting.
- Chunk ends mid-entry (partial file view), so full consistency cannot be judged yet.

### Study notes
- Priority review targets: all `fuzzy` entries, empty `msgstr`, and entries with translator `FIXME`.
- Because `man-common/*` text is reused broadly, fixing those first yields largest quality impact.
- Verify technical terms and units carefully (sector sizes, ioctl behavior, deprecated options) to avoid subtle operational mistranslations in sysadmin docs.

### Chunk 2: `chunk-41638a1ead90-00002-of-00008`

## CHUNK Notes: `sources/base-system/util-linux/po-man/pl.po` (`chunk-41638a1ead90-00002-of-00008`)

### Purpose
This chunk is part of util-linux Polish manpage localization (`po-man`), mapping English source strings (`msgid`) to Polish translations (`msgstr`) across many manuals (`sfdisk`, `swaplabel`, `terminal-colors.d`, `libblkid`, `libuuid`, `login-utils`, `lsfd`, etc.).

### Important symbols/configuration
- `msgid` / `msgstr`: source vs translated text entries.
- `#: ../...adoc:<line>`: traceability to original AsciiDoc manpage location.
- `#, fuzzy`: translation marked potentially outdated after source changes.
- `#, no-wrap`: preserve formatting (critical for CLI syntax examples/tables).
- Translator directives like `TRANSLATORS: Keep {plus} untranslated` indicate required token preservation.
- Observed config-heavy content in docs:
  - `sfdisk` safety/format options (`--move-data`, `--label`, `--wipe`, `--backup`, `--no-reread`, `--no-tell-kernel`).
  - `terminal-colors.d` precedence rules, `NO_COLOR`, `TERMINAL_COLORS_DEBUG`.
  - `login`/`su`/`runuser` config keys from `login.defs` and PAM-related behavior.

### Dependencies
- GNU gettext PO workflow (msgmerge/msgfmt) for localization lifecycle.
- Upstream util-linux manpage sources (`*.adoc`) as canonical text.
- Runtime consumers: manpage build/install pipeline for localized docs.

### Integration role
This file is the Polish language layer for util-linux documentation. It directly affects user-facing help/man text quality for system administration and security-sensitive commands.

### Risks
- Multiple `fuzzy` entries suggest drift vs upstream wording.
- Many entries in this chunk are untranslated (`msgstr ""`), especially around `libblkid`, `libuuid`, `lsfd`; mixed-language manpages are likely.
- Security-critical wording (e.g., partition wiping, `su/runuser` TIOCSTI notes, login auth behavior) can cause operational mistakes if stale or ambiguous.
- Formatting-sensitive examples/tables may break if token/escape conventions are altered.

### Study notes
- Prioritize review of `fuzzy` + empty translations first.
- Validate placeholder/token integrity (`{plus}`, `{asterisk}`, escapes, option forms).
- Cross-check high-risk docs (`sfdisk`, `login`, `su`, `runuser`) against current upstream semantics before accepting translations.

### Chunk 3: `chunk-41638a1ead90-00003-of-00008`

## `sources/base-system/util-linux/po-man/pl.po` (CHUNK `chunk-41638a1ead90-00003-of-00008`)

- **Purpose**
  - This chunk is part of the Polish gettext catalog for util-linux manpages (`po-man/pl.po`), mapping English `msgid` strings from `.adoc` sources to Polish `msgstr` translations.

- **Important symbols / config markers**
  - Standard PO structure: `msgid`, `msgstr`, source refs (`#:`), translator flags (`#, fuzzy`, `no-wrap`), comments (`#. type: ...`).
  - Heavy use of AsciiDoc/man formatting tokens embedded in strings (`*...*`, `_..._`, backticks, placeholders like `{plus}`, `{underscore}`).
  - Multiple fuzzy entries indicate possible stale mappings after upstream text changes.

- **What this chunk covers**
  - Large `lsfd(1)` field/column documentation and examples (socket/namespace/protocol columns, filter/counter examples).
  - Then sequential manpage strings for multiple tools: `blkid`, `cal`, `copyfilerange`, `enosys`, `exch`, `fadvise`, `fincore`, `findfs`, `findmnt`, `getino`, `getopt`, `hardlink`, `kill`, `lastlog2`, `logger`.

- **Dependencies**
  - Depends on util-linux AsciiDoc sources referenced in comments (e.g., `../lsfd-cmd/lsfd.1.adoc`, `../misc-utils/*.adoc`).
  - Consumed by gettext/msgfmt tooling and manpage build pipeline for localized docs.

- **Integration role**
  - Provides localized CLI documentation for Arch’s util-linux packaging path (`sources/base-system/...`), especially important for option semantics, exit codes, and examples.

- **Risks in this chunk**
  - Many `msgstr ""` untranslated entries (notably newer tools/options) can leave mixed-language docs.
  - `fuzzy` entries can silently preserve outdated meaning when option behavior changed.
  - High-risk areas are recently added kernel-feature docs (`pidfd`, `getino`, `kill pid:pidfd_inode`, `fincore cachestat`) where mistranslation can mislead operational usage.
  - Formatting-sensitive placeholders/tokens could break rendered man formatting if altered incorrectly.

- **Study notes / review targets**
  - Prioritize fuzzy/new-option strings in `lsfd`, `cal --week`, `findfs` tag syntax, `getopt --unknown`, `kill` pidfd syntax, `logger --stderr`/prefix behavior.
  - Validate technical nouns and kernel/version statements are preserved exactly.
  - Keep placeholder tokens and markup literal; verify no accidental semantic drift from source refs.

### Chunk 4: `chunk-41638a1ead90-00004-of-00008`

## `sources/base-system/util-linux/po-man/pl.po` (chunk `00004/00008`)

### Purpose
This chunk is a Polish gettext catalog segment for util-linux manpages (`po-man/pl.po`). It localizes documentation strings from many AsciiDoc sources (for example `misc-utils/*.adoc`, `schedutils/*.adoc`, `sys-utils/*.adoc`) into Polish via `msgid`/`msgstr` pairs.

### Important symbols/configuration in this chunk
- Gettext structure: `msgid`, `msgstr`, source refs (`#:`), flags (`#, fuzzy`, `#, no-wrap`).
- Translation quality markers:
  - `fuzzy` entries indicate uncertain/outdated translations needing review.
  - Several entries have empty `msgstr ""` (untranslated strings).
- Embedded technical tokens that must remain exact in translations:
  - CLI options and metavars (`--ct-filter`, `--highlight`, `_expression_`, etc.).
  - Env vars (`LSBLK_DEBUG`, `LSBLK_COLUMNS`, `LSCLOCKS_COLUMNS`, `LSLOCKS_COLUMNS`).
  - Manpage cross-references (`*foo*(1)`, `*bar*(2)`, RFC links).
  - Literal paths (`/sys/dev/block`, `/proc/...`, `/dev/...`) and shell examples.

### Dependencies
- Upstream English manpage sources referenced in comments (e.g., `../misc-utils/lsblk.8.adoc`).
- Gettext/manpage localization toolchain (PO parsing/compilation and manpage generation).
- Formatting conventions from AsciiDoc/man macros reflected inside translatable strings.

### Integration role
- Serves as the localization layer between util-linux source manpages and generated Polish manpages.
- This chunk covers a broad tool surface (`logger`, `look`, `lsblk`, `lsclocks`, `lslocks`, `mcookie`, `namei`, `pipesz`, `rename`, `uuid*`, `waitpid`, `whereis`, `wipefs`, `chrt`, `coresched`, `ionice`, `taskset`, `uclampset`, `chcpu`, `chmem`, `choom`, `dmesg`, `eject`), so changes here directly affect Polish documentation consistency across core admin commands.

### Risks observed in this chunk
- High density of `fuzzy` entries suggests drift from upstream English docs (semantic mismatch risk).
- Empty `msgstr` fields cause untranslated output in Polish manpages.
- Complex option syntax/examples are easy to break if punctuation/placeholders are altered.
- Some visible wording artifacts/typos and mixed old/new terminology imply potential QA debt.
- Newer feature docs (experimental filters/counters, new sched policies, new tools) are especially likely to lag.

### Study notes
- Prioritize review of:
  1. `fuzzy` and empty `msgstr` entries first.
  2. Strings with shell syntax, placeholders, and references.
  3. Rapidly evolving pages (`lsblk`, `lslocks`, scheduler tools, UUID tools).
- Validate that translations preserve:
  - option names exactly,
  - argument metavars and quoting,
  - exit-code semantics,
  - machine-parsable examples.

### Chunk 5: `chunk-41638a1ead90-00005-of-00008`

## `sources/base-system/util-linux/po-man/pl.po` (chunk `41638a1ead90-00005-of-00008`)

- **Purpose**
  - Polish localization catalog (`po`) for util-linux manpages (`po-man`), mapping English `msgid` text to Polish `msgstr`.
  - This chunk covers command docs including `eject`, `fallocate`, `flock`, `fsfreeze`, `fstab`, `fstrim`, `hwclock`, `ipcmk/ipcrm/ipcs`, `irqtop/lsirq`, `ldattach`, `losetup`, `lscpu`, `lsipc`, `lsmem`, `lsns`, `mount`.

- **Important symbols / config patterns**
  - `msgid` / `msgstr`: canonical gettext translation units.
  - `#: ../.../*.adoc:<line>`: source manpage linkage for traceability.
  - Flags:
    - `#, no-wrap`: preserve line wrapping exactly.
    - `#, fuzzy`: translation likely stale after upstream source change.
  - Markup-sensitive tokens preserved inside strings:
    - AsciiDoc emphasis/options like `*--option*`, `_arg_`
    - placeholders like `_{ADJTIME_PATH}_`
    - escaped whitespace sequences (`\040`, `\011`), shell snippets, ioctl/syscall names.

- **Dependencies**
  - Gettext tooling (`msgfmt`, `msgmerge`, PO editors).
  - Upstream util-linux AsciiDoc manpage sources referenced in comments.
  - Manpage build/localization pipeline that consumes `po-man/*.po`.

- **Integration role**
  - Feeds localized Polish manpage output for system utilities; impacts user-facing CLI help/man documentation quality in PL locale.
  - Acts as synchronization layer between rapidly evolving upstream docs and translated output.

- **Risks observed in this chunk**
  - Multiple **untranslated entries** (`msgstr ""`) especially in newer sections (`fstrim`, large parts of `hwclock`, `ldattach`, `lsirq`, etc.).
  - Several `#, fuzzy` entries indicate possible semantic drift.
  - High formatting fragility: small mistakes in markup/placeholders/options can break rendered manpages or alter meaning.
  - Technical correctness risk in low-level docs (kernel/ioctl/timekeeping semantics) if translations lag.

- **Study notes**
  - Prioritize review of `fuzzy` and empty `msgstr` units first.
  - Validate option names, syscall constants, and placeholders are copied exactly.
  - Cross-check long technical sections (`hwclock`, `mount`, `losetup`) against source `.adoc` for version-sensitive behavior and wording accuracy.

### Chunk 6: `chunk-41638a1ead90-00006-of-00008`

## `sources/base-system/util-linux/po-man/pl.po` (chunk `00006/00008`)

- **Purpose**
  - Polish gettext catalog for util-linux manpages, here mostly `mount(8)` content.
  - This chunk covers operational semantics and option docs: `fstab/mtab/proc`, non-root mounts, bind/move/shared-subtree operations, CLI options, filesystem-independent options, many filesystem-specific options, and dm-verity support.

- **Important symbols/configuration in this chunk**
  - PO structure: `msgid` (English source), `msgstr` (Polish translation), source anchors like `#: ../sys-utils/mount.8.adoc:<line>`.
  - Multiple `#, fuzzy` entries indicate potentially outdated or unverified translations.
  - One visible untranslated entry: `msgid` about swap handling in `mount -a` has empty `msgstr`.
  - Version-gated semantics appear throughout (`util-linux 2.27/2.31/2.35/2.39/2.41`, kernel feature gates like `mount_setattr(2)`, `CONFIG_DEVPTS_MULTIPLE_INSTANCES`, dm-verity configs).

- **Dependencies**
  - Depends on upstream AsciiDoc manpage sources (`mount.8.adoc`, some `umount/swapon` refs) as translation keys.
  - Depends on gettext/PO processing in util-linux manpage localization pipeline.

- **Integration role**
  - User-facing documentation layer: affects Polish manpage accuracy for mount behavior and safety-critical options.
  - Cross-references many tools/APIs (`findmnt`, `swapon`, `mount_namespaces`, `selinux`, filesystem-specific helpers, dm-verity stack).

- **Risks**
  - `fuzzy` or missing translations can mislead users on security-sensitive flags (`nosuid`, `noexec`, idmapped mounts, verity options).
  - Option-heavy sections are prone to punctuation/escaping errors (quotes, commas, `\040`, command examples), which can change meaning.
  - This chunk ends mid-example (`veritysetup forma...`), so review must include adjacent chunks before final conclusions.

- **Study notes**
  - Verify high-impact sections first: non-root permissions, bind/remount semantics, recursive VFS/fs flags, `--options-mode`, `X-mount.*`, `verity.*`.
  - Compare fuzzy entries against current `mount.8.adoc` to resolve drift.
  - Add/complete missing `msgstr` entries, then run PO validation and rendered manpage spot checks for command formatting.

### Chunk 7: `chunk-41638a1ead90-00007-of-00008`

## CHUNK Notes — `sources/base-system/util-linux/po-man/pl.po` (bytes 1572864–1835008)

### Purpose
This chunk is part of the Polish gettext catalog for util-linux manpages (`po-man`). It localizes documentation text (`msgid` → `msgstr`) for many commands, mainly in `sys-utils` and `term-utils`.

### Important symbols / structure
- `msgid` / `msgstr`: English source string and Polish translation.
- Source anchors like `#: ../sys-utils/mount.8.adoc:1673` map each string to upstream AsciiDoc manpage locations.
- Flags such as `#, fuzzy` mark uncertain/outdated translations needing review.
- `#, no-wrap` preserves formatting for headings/option syntax.
- Translator comments and maintenance markers appear (example: `# FIXME: typo (sed->used)`).

### Key content covered in this chunk
- `mount(8)` and `umount(8)` advanced behavior:
  - loop-device handling, helper binaries, exit codes, namespace-aware operations.
  - newer details like helper exit code `126` and util-linux version-gated behavior (`v2.41`, etc.).
- Namespace tools (`nsenter(1)`, `unshare(1)`):
  - broad option surface for mount/user/net/pid/time/cgroup namespaces.
  - newer concepts such as `PID:inode`, `:nsid`, `getino(1)`, `--user-parent`, signal forwarding, child-kill semantics.
- Privilege/scheduling/resource tools: `prlimit`, `renice`, `setpriv`, `setarch`, `setsid`, `setpgid`.
- Storage/memory/power tooling: `swapon/swapoff`, `zramctl`, `rtcwake`, `switch_root`, `pivot_root`.
- Terminal/session utilities: `agetty`, `mesg`, `script` (chunk ends mid-entry).

### Dependencies and integration role
- Depends on upstream AsciiDoc manpage sources under `../sys-utils/*.adoc` and `../term-utils/*.adoc`.
- Integrated through gettext/po-man localization build flow for Polish manpages.
- High coupling to util-linux release cadence: when options or semantics change upstream, this PO must be synchronized.

### Risks / quality concerns
- Many `msgstr ""` entries in this chunk indicate untranslated strings (notably around `mountpoint`, `nsenter`, `prlimit`, `readprofile`, `rtcwake`, `setarch`, `setpriv`, `unshare`, `agetty`).
- `fuzzy` entries can ship stale or semantically wrong CLI docs.
- Version-sensitive options (kernel/util-linux minimums) are easy to mistranslate and can mislead users operationally.
- Chunk begins/ends mid-string region, so local consistency checks (punctuation/terminology) require adjacent chunks for full validation.

### Study notes
- Prioritize untranslated/fuzzy sections for high-impact admin tools first: `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon`.
- Validate option semantics against source refs, especially:
  - namespace addressing (`PID:inode`, `:nsid`),
  - exit statuses (`32/64/126` patterns),
  - kernel-version requirements.
- Keep terminology consistent for critical concepts:
  - namespace, mountpoint, capability, uid/gid mapping, helper binaries, lazy unmount, discard policies.

### Chunk 8: `chunk-41638a1ead90-00008-of-00008`

## CHUNK Notes — `sources/base-system/util-linux/po-man/pl.po` (chunk `...00008-of-00008`)

### Purpose
This chunk is the tail of the Polish manpage translation catalog (`po-man`) for util-linux and related components.  
It maps English manpage source strings (`msgid`) to Polish translations (`msgstr`) for many tools, notably `script*`, `setterm`, `wall`, `write`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`, plus newer docs for `bits`, `liblastlog2`, and `pam_lastlog2`.

### Important symbols / configuration patterns
- Standard gettext PO structure: `msgid`, `msgstr`, source refs (`#:`), flags (`#, fuzzy`, `#, no-wrap`), translator notes.
- Cross-file source references point to AsciiDoc man sources (e.g., `../text-utils/column.1.adoc`), showing this PO is generated/maintained against those docs.
- Many entries for newer manpages are still untranslated (`msgstr ""`), especially:
  - `scriptlive(1)`, `scriptreplay(1)` sections
  - `pg(1)`, `bits(1)`
  - `lastlog2`/`ll2_*` APIs and `pam_lastlog2(8)`
- Obsolete historical entries are present (`#~`), indicating churn and prior string versions.
- `fuzzy` markers indicate uncertain/needs-review translations after upstream text changed.

### Dependencies
- GNU gettext PO tooling and merge workflow.
- Upstream util-linux AsciiDoc manpage sources referenced in comments.
- Downstream manpage localization pipeline (build/install of localized man docs).

### Integration role
This file is the localization bridge between upstream English man docs and Polish output.  
Changes here directly affect Polish help/manpage quality and consistency across core user/admin tools, including security-relevant docs (`script --log-in`, `more` secure mode, PAM login history).

### Risks
- **Coverage gaps:** empty `msgstr` entries likely fall back to English, causing mixed-language manuals.
- **Staleness risk:** `fuzzy` and obsolete entries may leave Polish text semantically behind newer options/behavior.
- **Operational/security misunderstanding:** untranslated or outdated text around logging, replay/execution, and PAM/lastlog2 could mislead admins.
- **Terminology drift:** mixed old/new option naming in fast-evolving pages (notably `column`, `hexdump`, `more`) can reduce trust in docs.

### Study notes
- Prioritize review of untranslated high-impact pages: `scriptlive`, `scriptreplay`, `lastlog2`, `pam_lastlog2`, `bits`, `pg`.
- Resolve all `fuzzy` entries in heavily changed pages (`column`, `setterm`, `hexdump`, `more`) first.
- Validate option semantics against referenced `.adoc` sources before finalizing translations.
- Keep translator-note tokens intact (`{plus}`, `{copyright}`, formatting markers) to avoid rendering/build issues.
