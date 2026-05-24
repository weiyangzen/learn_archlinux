# Research: sources/base-system/util-linux/po/da.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/da.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/da.po/chunk-100aee0d0964-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/da.po/chunk-100aee0d0964-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/da.po/chunk-100aee0d0964-00003-of-00004_research.md` |
| 4 | 786432-884305 | `Docs/researches/chunks/sources/base-system/util-linux/po/da.po/chunk-100aee0d0964-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-100aee0d0964-00001-of-00004`

### `sources/base-system/util-linux/po/da.po` (chunk `00001/00004`)

**Purpose**
- Danish GNU gettext catalog for `util-linux` CLI/user-facing messages.
- Localizes help text, prompts, warnings, and errors across disk/partition/fs tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`, `fsck*`, `libmount`, `libfdisk`, etc.).

**Important symbols/configuration**
- PO header metadata:
  - `Project-Id-Version: util-linux-2.34-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2019-06-03`
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translator glossary comments at top define preferred terminology (useful for consistency reviews).
- Key PO markers present:
  - `#, c-format` for format-string-sensitive entries.
  - `#, fuzzy` for uncertain/outdated translations needing review.
  - `#:` source references mapping each string to C source locations.
- Some entries are untranslated or changed upstream (e.g., empty `msgstr` or fuzzy carryovers).

**Dependencies**
- Gettext toolchain and runtime (`xgettext/msgmerge/msgfmt`, `libintl`).
- Depends on string extraction from many util-linux components (especially `disk-utils`, `libfdisk`, `libmount`, common headers).
- Correct behavior depends on locale env (`LANG`, `LC_MESSAGES`, `LANGUAGE`).

**Integration role**
- Acts as the Danish localization layer consumed at runtime by util-linux binaries.
- Source references tie this file directly to UX of high-impact system operations (partition writes, wipes, mounts, fs checks), so translation quality affects operator safety and clarity.

**Risks**
- Large freshness gap: POT is 2026 while PO revision is 2019, indicating likely drift.
- Numerous `fuzzy` entries can degrade correctness for new/changed semantics.
- `c-format` strings risk runtime issues or misleading output if specifiers diverge.
- Safety-critical prompts/warnings (data loss, wipe/discard, write actions) may be ambiguous if stale or inconsistent.
- Terminology inconsistencies (old glossary choices vs newer upstream wording) can confuse users.

**Study notes**
- Prioritize auditing:
  - all `fuzzy` entries,
  - empty/untranslated `msgstr`,
  - `c-format` placeholder parity (`%s`, `%ju`, `%<PRIu64>`, etc.),
  - destructive-operation prompts in partitioning/swap/mount flows.
- Reconcile header/version metadata and run `msgfmt --check-format` during validation.
- Keep glossary but re-evaluate older terms where upstream semantics expanded (GPT attributes, discard/trim, lock modes, modern arch-specific partition labels).

### Chunk 2: `chunk-100aee0d0964-00002-of-00004`

## CHUNK Notes: [sources/base-system/util-linux/po/da.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/da.po) (bytes 262144–524288)

**Purpose**
- This chunk is Danish (`da`) gettext localization data for `util-linux` user-facing CLI messages.
- It maps English `msgid` strings from many binaries (login/session tools, block/storage tools, sched tools, misc utilities) to Danish `msgstr`.

**Important symbols/configuration**
- Standard PO constructs are heavily used: `msgid`, `msgstr`, source refs (`#:`), `#, c-format`, `msgid_plural`/`msgstr[0|1]`, and many `#, fuzzy` markers.
- `c-format` entries are critical because placeholder compatibility must be exact (`%s`, `%d`, `%ju`, `PRI*` macros, newline behavior).
- Multiple new/expanded CLI surfaces appear in this slice (e.g., JSON output flags, new options in `lsfd`, `findmnt`, `lsblk`, `uuid*`, `kill`, `hardlink`, `copyfilerange`, `enosys`, `waitpid`, sched tooling).

**Dependencies**
- Runtime depends on gettext/libintl locale loading and compiled MO catalogs.
- Build/release flow depends on PO tooling (`msgfmt`, `xgettext`, merge/update workflows) and source-string stability in `util-linux`.

**Integration role**
- This file is a cross-cutting UX layer: it does not change behavior, but it controls operator-facing text for many commands.
- It integrates with option help, warnings, errors, and diagnostics across modules (`login-utils`, `misc-utils`, `schedutils`, `sys-utils`, `lsfd-cmd`).

**Risks observed in this chunk**
- Many `fuzzy` translations indicate pending review and possible stale/inexact wording.
- Some `msgstr` are empty or clearly lagging newer `msgid` text, which can ship untranslated English or misleading Danish.
- Placeholder drift risk is non-trivial in changed messages (type/width updates like `%lu` vs `%u`, added parameters, changed sentence structure).
- Security/operations wording (auth failures, destructive ops, privilege limits) needs high-precision translation to avoid admin mistakes.

**Study notes**
- This slice shows active upstream feature churn; translation maintenance cost is high because new options/messages span many subsystems.
- Priority review areas: all `fuzzy` entries, all `c-format` entries, and messages tied to destructive actions (`wipefs`, `blkdiscard`, auth/session tools).
- Useful follow-up pass: run PO format checks and compile checks, then targeted linguistic QA for login/security and storage-destructive command paths.

### Chunk 3: `chunk-100aee0d0964-00003-of-00004`

## `sources/base-system/util-linux/po/da.po` (CHUNK `chunk-100aee0d0964-00003-of-00004`)

### Purpose
This chunk is part of the Danish gettext catalog for `util-linux`, mapping English UI/help/error strings (`msgid`) to Danish translations (`msgstr`) across many tools (`dmesg`, `mount`, `umount`, `lscpu`, `nsenter`, `unshare`, `setpriv`, `swapon`, `wdctl`, `agetty`, etc.).

### Important symbols / configuration patterns
- `#, fuzzy` marks uncertain/outdated translations that need review before finalizing.
- `#, c-format` marks format-checked strings with placeholders (`%s`, `%ju`, `%<PRId64>`, plural forms), requiring strict placeholder compatibility.
- Empty `msgstr ""` entries indicate untranslated strings in this chunk.
- Pluralized entries use `msgid`/`msgid_plural` with `msgstr[0]`, `msgstr[1]`.
- Translator comments (`TRANSLATORS:`) include formatting constraints (date/time ordering, wording context).

### Dependencies
- Depends on GNU gettext toolchain behavior (`xgettext`, `msgfmt`, runtime locale loading).
- Bound to source references in `sys-utils/*.c` and `term-utils/*.c`; message keys must track upstream source exactly.
- Runtime integration depends on locale selection (`LANG/LC_MESSAGES`) and compiled `.mo` generation from this `.po`.

### Integration role
- Provides localized CLI UX for core system utilities in Arch/base-system packaging.
- Covers user-facing interfaces heavily: help text, diagnostics, option descriptions, and status outputs.
- Tracks newer upstream feature surfaces (for example: POSIX IPC additions, namespace/time features, newer mount options, IRQ tools, watchdog pre-timeout/governor, Landlock/seccomp related setpriv text).

### Risks
- `fuzzy` and empty translations can degrade UX consistency and leave partial English output.
- Placeholder drift risk is high in this chunk due to many width/type-specific formats (`%<PRId64>`, `%zu`, `%ju`); mismatches can fail `msgfmt --check-format` or produce broken output.
- Terminology inconsistency appears across related tools/options (some legacy wording, mixed style), increasing maintenance burden.
- Large option-help blocks are prone to becoming stale when upstream adds/removes flags.

### Study notes
- Prioritize auditing all `#, fuzzy` and empty `msgstr` entries in this segment.
- Run strict format validation during research/QA (`msgfmt -c --check-format`) focused on `c-format` lines.
- Compare this file against current util-linux POT to identify newly introduced or changed strings in `sys-utils`/`term-utils`.
- Maintain a glossary for recurring technical terms (namespace, mount propagation, capabilities, IPC, swap, RTC) to reduce drift across tools.

### Chunk 4: `chunk-100aee0d0964-00004-of-00004`

## `sources/base-system/util-linux/po/da.po` (CHUNK `chunk-100aee0d0964-00004-of-00004`)

- **Purpose**
  - Danish gettext catalog entries for util-linux user-facing text (help, errors, prompts), specifically for `term-utils/*` and `text-utils/*` in this chunk.
  - Provides localized CLI UX for tools like `script`, `scriptreplay`, `scriptlive`, `setterm`, `wall`, `write`, `bits`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`.

- **Important symbols / structure**
  - `msgid` / `msgstr`: source English string and Danish translation.
  - `#:` source references (e.g., `term-utils/script.c:934`) tie each string to exact code locations.
  - Flags:
    - `#, fuzzy` marks uncertain/outdated translations.
    - `#, c-format` requires format-token compatibility (`%s`, `%d`, `%<PRIu64>`, etc.).
  - Plural handling appears via `msgid_plural` + `msgstr[0]`/`msgstr[1]`.
  - Obsolete legacy entries are retained with `#~`, indicating historical strings no longer active in current build.

- **Config / behavior surface reflected by strings**
  - Many new/changed options are represented here (`--command`, `--output-limit`, `--table-*`, `--json`, `--color`, `--maxdelay`, `--cr-mode`, etc.).
  - Runtime validation/error pathways are visible: mutually exclusive options, parse failures, missing required args, unsupported mode/stream names, terminal capability failures.

- **Dependencies**
  - Build-time and runtime localization flow depends on GNU gettext PO/MO toolchain and libc locale handling (`setlocale`/libintl path).
  - Tight coupling to util-linux source strings: any source string drift invalidates translations or marks them fuzzy.

- **Integration role**
  - Acts as a translation boundary layer between core utilities and end users.
  - Affects operability, support, and troubleshooting quality for Danish locales across multiple executables.

- **Risks**
  - High fuzzy density suggests stale/incomplete localization coverage.
  - Several empty or mismatched `msgstr` values indicate untranslated or potentially incorrect output.
  - `c-format` entries risk runtime/QA issues if placeholders diverge from `msgid`.
  - Obsolete `#~` block is large; maintainers can mistake inactive strings for active work.

- **Study notes**
  - Prioritize review of `fuzzy` + `c-format` entries first (highest regression impact).
  - Cross-check option-help entries against current CLI behavior in `script*`, `column`, and pager tools (`more`, `pg`) because these changed significantly.
  - Treat this chunk as late-file maintenance area: active entries and many historical remnants coexist, so filtering by non-`#~` is essential during audits.
