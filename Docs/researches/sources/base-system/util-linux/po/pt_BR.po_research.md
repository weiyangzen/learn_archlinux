# Research: sources/base-system/util-linux/po/pt_BR.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/pt_BR.po`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt_BR.po/chunk-2276785e8bb1-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt_BR.po/chunk-2276785e8bb1-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt_BR.po/chunk-2276785e8bb1-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt_BR.po/chunk-2276785e8bb1-00004-of-00005_research.md` |
| 5 | 1048576-1097703 | `Docs/researches/chunks/sources/base-system/util-linux/po/pt_BR.po/chunk-2276785e8bb1-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2276785e8bb1-00001-of-00005`

### `sources/base-system/util-linux/po/pt_BR.po` (chunk 1/5, bytes 0-262144)

**Purpose**
- Brazilian Portuguese (`pt_BR`) gettext catalog for `util-linux`.
- Provides localized CLI help, prompts, warnings, and errors across many utilities (notably `disk-utils`, `libfdisk`, `libmount`, and related libs).

**Important symbols / configuration**
- Standard PO header metadata is present:
  - `Project-Id-Version: util-linux 2.40.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2024-09-10`
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=2; plural=(n > 1)`
- Translation mechanics in use:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]`
  - Flags like `#, c-format` and `#, fuzzy`
  - Source references (`#: path:line`) tie strings to C source files.

**Dependencies and integration role**
- Runtime dependency on GNU gettext/libintl behavior (string lookup by `msgid`).
- Tight coupling to util-linux source strings and format specifiers from many modules:
  - `disk-utils/*` (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs.*`, `fsck*`, etc.)
  - `libfdisk/src/*` (DOS/GPT/SGI/Sun partition logic messaging)
  - `libmount/src/*` (mount/umount diagnostics)
  - shared headers like `include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`.
- This file is part of build/release localization assets; message quality directly affects UX for pt_BR users.

**Risks / quality concerns seen in this chunk**
- Multiple `fuzzy` entries indicate uncertain or outdated translations.
- Some entries are untranslated (`msgstr ""`) in the shown chunk, so English fallback may appear.
- Placeholder safety risk: many complex format tokens (`%zu`, `%zd`, `%<PRIu64>`, `%s`) must stay type/order compatible with C call sites.
- Terminology consistency risk across very broad domain vocabulary (partitioning, filesystems, mount errors, legacy disklabels).
- Potential stylistic/grammar drift due to age mismatch (`POT` 2026 vs `PO` revision 2024).

**Study notes for next pass**
- Prioritize auditing `fuzzy` and empty `msgstr` entries first.
- Validate all `c-format` entries with strict placeholder parity checks.
- Focus terminology consistency for high-impact tools (`fdisk/sfdisk/cfdisk/mount`).
- In later chunks, verify whether remaining sections include completion of currently truncated entries and whether fuzzy backlog increases.

### Chunk 2: `chunk-2276785e8bb1-00002-of-00005`

## `sources/base-system/util-linux/po/pt_BR.po` (chunk 2/5) — Research Notes

### Purpose
This chunk is part of the Brazilian Portuguese gettext catalog for `util-linux`, mapping English `msgid` strings to localized `msgstr` output for many commands (`login-utils/*`, `misc-utils/*`, `schedutils/*`, `sys-utils/*`, `lsfd-cmd/*`, and `lib/*`).

### Important symbols / configuration patterns
- `msgid` / `msgstr`: source vs translated string pairs.
- `#: path:line`: source reference, showing where each message is used.
- `#, c-format`: format-string safety marker; translations must preserve placeholders.
- `#, fuzzy`: translation is flagged as uncertain/outdated and needs review.
- `msgid_plural` + `msgstr[0|1]`: plural handling.
- Frequent surfaced config/feature vocabulary in this chunk:
  - auth/account knobs (`CHFN_RESTRICT`, `login.defs`, PAM/SELinux context text),
  - output/format features (`--json`, `--filter`, `--summary`, `--hyperlink`),
  - storage/kernel operations (`blkid`, `lsblk`, `wipefs`, `blkdiscard`, `blkzone`, `chcpu`, `chmem`).

### Dependencies and mechanics
- Depends on GNU gettext tooling (`xgettext`, `msgfmt`) and util-linux i18n pipeline.
- Runtime dependency is locale selection (`LANG/LC_MESSAGES=pt_BR`) in tools linked against translated catalogs.
- `c-format` entries rely on strict placeholder compatibility with C `printf`-style calls.

### Integration role
- This file is cross-cutting UX infrastructure: one catalog serving many binaries.
- Translation quality here directly affects CLI help, diagnostics, warnings, and operational safety messaging across the util-linux suite.

### Risks observed in this chunk
- High volume of `fuzzy` entries indicates drift versus current upstream strings/options.
- Some `msgstr` are empty/incomplete (newer commands/options appear untranslated).
- Translation consistency/typo issues are present (wording and spelling errors), which may confuse operators.
- Format-string risk exists wherever `c-format` entries change; even one placeholder mismatch can break runtime output or cause undefined behavior.

### Study notes / next focus
- Prioritize review of all `fuzzy` and empty `msgstr` in this region.
- Run strict checks: `msgfmt --check --check-format` on `pt_BR.po`.
- Diff against current `.pot` to confirm newly added options/messages (notably in `lsfd`, `findmnt`, `lsblk`, `uuid*`, scheduler tools).
- Do targeted QA on safety-critical warnings/errors (auth, privilege, destructive storage operations).

### Chunk 3: `chunk-2276785e8bb1-00003-of-00005`

## CHUNK Notes — `sources/base-system/util-linux/po/pt_BR.po` (bytes 524288–786432)

### Purpose
This chunk is a **Brazilian Portuguese gettext catalog segment** for util-linux `sys-utils` tools. It localizes CLI help, status/error messages, and option descriptions for many commands (`dmesg`, `eject`, `fallocate`, `flock`, `fstrim`, `hwclock`, `ipcmk/ipcrm/ipcs/lsipc`, `losetup`, `lscpu`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `wdctl`, etc.).

### Important symbols/configuration
- Core PO structures: `msgid` (source), `msgstr` (translation), source refs like `#: sys-utils/dmesg.c:...`.
- Quality markers:
  - `#, fuzzy` indicates uncertain/outdated translations needing review.
  - `#, c-format` requires strict placeholder compatibility.
  - Plurals use `msgid_plural` + `msgstr[0/1]`.
- Format-sensitive tokens present: `%s`, `%ju`, `%<PRIu64>`, `%d`, escaped newlines, option syntax strings (`--foo`, `-x`), and bracketed choice lists.
- Several new/expanded option families appear in this chunk:
  - `dmesg`: `--kmsg-file`, expanded `--time-format` including `raw`.
  - `hwclock`: `--param-get/--param-set`, voltage-low (`--vl-*`) messages.
  - POSIX IPC paths in `ipcmk/ipcrm/lsipc`.
  - namespace UX extensions (`nsenter`/`unshare`), mount ID-mapped options, `setpriv` landlock/seccomp text, `wdctl` pre-timeout governor fields.

### Dependencies
- Runtime i18n path: util-linux binaries -> gettext/libintl lookup -> locale files compiled from this PO.
- Relies on source code message keys staying synchronized with `msgid`.
- Depends on libc format rendering rules (`printf`-style + `strftime` patterns).

### Integration role
- User-facing localization layer for system administration commands.
- Affects command discoverability and safety because it translates operational options and failure diagnostics.
- Serves as a compatibility bridge when upstream adds new options/messages; this chunk shows active drift handling via fuzzy/untranslated entries.

### Risks
- **Format-string risk**: incorrect placeholder ordering/count can break output or crash paths.
- **Semantic drift** from fuzzy entries: some strings clearly lag upstream text.
- **Operational mistranslation risk** in sensitive messages/options (storage, mount, namespace, privilege, RTC/watchdog actions).
- **Inconsistency risk**: untranslated empty `msgstr` entries and mixed terminology across related tools.
- Apparent quality issues in this chunk (example class): contradictory success/failure wording in some device-eject lines, typos, and awkward phrasing.

### Study notes
- Prioritize review by impact:
  1. `#, c-format` + `#, fuzzy` entries first.
  2. Security/privilege/namespace/mount/swap/watchdog messages second.
  3. Newly introduced options and help text alignment third.
- Validate placeholders mechanically (`msgfmt --check-format`) and test high-risk commands with `LANG=pt_BR.UTF-8`.
- Track untranslated/empty `msgstr` and ambiguous terms for terminology normalization.

### Chunk 4: `chunk-2276785e8bb1-00004-of-00005`

## `sources/base-system/util-linux/po/pt_BR.po` (chunk `00004/00005`)
- **Purpose:** Brazilian Portuguese gettext catalog for `util-linux` CLI/help/errors across many tools (`zramctl`, `agetty`, `script*`, `setterm`, `wall/write`, `column`, `hexdump`, `more`, `pg`, etc.).
- **What this chunk shows:** A dense block of active messages plus many obsolete entries (`#~`), indicating ongoing upstream string churn and translation carryover.

- **Important symbols/configuration:**
- `msgid` / `msgstr`: source string vs translated string.
- `#, fuzzy`: translation needs review; often after upstream msgid changed.
- `#, c-format`: format placeholders must stay compatible (`%s`, `%d`, `%ju`, etc.).
- `msgid_plural` + `msgstr[0]/[1]`: plural forms in PT-BR.
- `#:` source references (e.g., `term-utils/agetty.c:...`) map strings to exact code locations.
- `#~`: obsolete historical entries retained in PO files.

- **Dependencies:**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale runtime support.
- Upstream `util-linux` source files under `sys-utils/`, `term-utils/`, `text-utils/` that consume these strings.
- Build/release QA that validates format/plural correctness.

- **Integration role:**
- Provides localized UX for help output, runtime diagnostics, and interactive prompts.
- Tracks option-surface changes in utilities (notable in this chunk: newer `zramctl` algorithm params, `script` command syntax, `column` table/JSON options, `bits` utility help text).

- **Risks observed in this chunk:**
- Multiple `fuzzy` entries around changed CLI options/messages can ship stale wording.
- Some `msgstr` are empty for active `msgid` (untranslated strings fallback to English).
- High placeholder sensitivity in `c-format` lines; any mismatch can break or misreport runtime messages.
- Terminology/quality drift (older phrasing, typos, inconsistent option descriptions) may confuse users.
- Very large obsolete (`#~`) tail increases maintenance noise and review difficulty.

- **Study notes (next pass focus):**
- Prioritize non-empty + non-fuzzy completion for user-facing help blocks in `script*`, `column`, `zramctl`, `more`.
- Audit all `c-format` entries for placeholder parity/order.
- Review newly introduced options/messages where msgid changed but msgstr appears legacy.
- Consider periodic cleanup strategy for obsolete entries to reduce translator burden.

### Chunk 5: `chunk-2276785e8bb1-00005-of-00005`

### [sources/base-system/util-linux/po/pt_BR.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/pt_BR.po) (chunk 5/5) — Research Notes

- **Purpose**
  - This tail chunk is a Brazilian Portuguese gettext catalog segment for `util-linux`, mostly containing **obsolete translation entries** (`#~`) and many marked **`fuzzy`**.
  - It acts more like historical translation memory than active runtime strings.

- **Important symbols/configuration**
  - `msgid`/`msgstr`: source string to localized string mapping.
  - `#~`: obsolete entry (typically removed from active catalog by gettext workflow).
  - `#, fuzzy`: translation flagged as uncertain/outdated.
  - Heavy use of printf-style placeholders (`%s`, `%d`, `%lu`) and escaped newlines; correctness must preserve specifier count/order.

- **Dependencies**
  - Standard gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) and util-linux i18n build integration.
  - Runtime consumers are many util-linux tools (`mount`, `umount`, `fdisk`, `hwclock`, `login`, `shutdown`, etc.), but in this chunk many strings appear tied to older/removed code paths.

- **Integration role**
  - Provides locale text for pt_BR when message IDs match active source.
  - In this specific chunk, most lines likely do **not** participate in current binaries because they are obsolete; they remain useful for translator context/history.

- **Risks**
  - Stale/incorrect translations in fuzzy+obsolete entries can be accidentally revived during merges.
  - Format-string mismatch risk if obsolete entries are reintroduced without validation.
  - User-facing CLI guidance may be outdated (old options/usages), which can mislead if reactivated.

- **Study notes**
  - Treat this chunk as low-priority for runtime behavior analysis; prioritize non-`#~` sections in earlier chunks for active localization coverage.
  - If auditing quality, run checks focused on:
    - placeholder parity (`%` tokens),
    - fuzzy count,
    - obsolete-entry churn after `msgmerge`.
  - Useful signal: breadth of historical util-linux command surface and legacy wording patterns.
