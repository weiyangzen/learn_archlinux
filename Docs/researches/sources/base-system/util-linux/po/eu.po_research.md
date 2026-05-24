# Research: sources/base-system/util-linux/po/eu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/eu.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/eu.po/chunk-a93db2e2ab03-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/eu.po/chunk-a93db2e2ab03-00002-of-00003_research.md` |
| 3 | 524288-765989 | `Docs/researches/chunks/sources/base-system/util-linux/po/eu.po/chunk-a93db2e2ab03-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a93db2e2ab03-00001-of-00003`

## CHUNK: `sources/base-system/util-linux/po/eu.po` (bytes 0–262144)

### Purpose
- Basque (`eu`) gettext catalog for util-linux user-facing strings.
- Maps `msgid` (English source text) to `msgstr` (Basque translation) for many tools (notably `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*` in this chunk).

### Important symbols / configuration
- PO header fields:
  - `Project-Id-Version: util-linux-ng 2.17.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2010-02-16`
  - `Content-Type: text/plain; charset=iso-8859-1`
- Frequent markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - Many `msgstr ""` entries indicate untranslated strings.
- Source references (`#:`) tie each string to concrete C files/lines across util-linux.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale lookup via libc/gettext).
- Upstream source string stability: any `msgid` change invalidates translation reuse.
- Runtime locale environment (`LANG`, `LC_MESSAGES`) determines whether this catalog is used.

### Integration role
- Acts as the Basque localization layer for CLI help text, warnings, prompts, and errors.
- Heavily impacts safety-critical UX in partitioning/filesystem commands (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `fsck`, etc.) where precise wording matters.

### Risks
- Header/version drift: very old `PO-Revision-Date` vs very new `POT-Creation-Date` suggests catalog lag.
- High `fuzzy` + empty translations can cause mixed-language output and potentially ambiguous guidance.
- Charset is `iso-8859-1`; if surrounding tooling assumes UTF-8, encoding/display issues are possible.
- Inconsistent terminology across many low-level storage/admin tools can increase operator error risk.

### Study notes
- This chunk is a partial view (chunk 1/3) but already shows broad coverage of disk, mount, and login subsystems.
- Priority audit targets:
  - `fuzzy` entries in destructive-operation prompts (write/erase/partition warnings).
  - Untranslated help/option text for `fdisk`/`sfdisk`/`mkswap`.
  - Encoding handling in build/install/runtime locale tests.

### Chunk 2: `chunk-a93db2e2ab03-00002-of-00003`

## CHUNK Notes: `sources/base-system/util-linux/po/eu.po` (bytes `262144-524288`)

**Purpose**
- This chunk is a GNU gettext PO segment for Basque (`eu`) translations in util-linux.
- It maps English `msgid` strings from many utilities to localized `msgstr` values, mostly CLI help text, diagnostics, and runtime errors.

**Important symbols/configuration surfaced in this chunk**
- PO mechanics: `msgid`, `msgstr`, `#, c-format`, `#, fuzzy`, plural blocks (`msgid_plural` + indexed `msgstr`).
- High option density indicates broad CLI surface updates, including newer flags like:
  - `lsfd`: `--filter`, `--summary`, `--counter`, `--threads`, `--hyperlink`, `--inet`
  - `findmnt`: `--kernel=listmount`, `--uniq-id`, `--poll`, `--verify`
  - `lsblk`: custom counters (`--ct`), filters/highlighting, `--zoned`, `--properties-by`
  - many tool-specific advanced flags (`uuidd`, `hwclock`, `fallocate`, `blkdiscard`, `ipc*`, scheduler tools).

**Dependencies**
- Build/runtime i18n path depends on gettext toolchain and locale loading.
- Source references (`file.c:line`) bind entries to C modules across util-linux subprojects (`login-utils`, `misc-utils`, `sys-utils`, `schedutils`), so msg catalog freshness depends on sync with upstream source string changes.

**Integration role**
- This file is a shared localization layer for many independent binaries in util-linux.
- The chunk suggests one locale catalog centrally serving help/error UX consistency across system administration commands.

**Risks**
- Many entries are `fuzzy` or empty `msgstr ""`, so Basque users will see partial English fallback.
- `c-format` strings carry placeholder-order risk if translators change `%s/%d/%ju/...` semantics.
- Large-volume option/help churn raises drift risk: stale translations can become misleading even when technically valid.

**Study notes**
- Validate with `msgfmt --check --check-format` to catch format/placeholder issues.
- Track and prioritize `fuzzy` + empty entries by high-impact commands (`mount/findmnt/lsblk/hwclock/kill`).
- Because this is a mid-file chunk, confirm header metadata (plural forms, charset, language-team fields) in file start before concluding locale quality.

### Chunk 3: `chunk-a93db2e2ab03-00003-of-00003`

### `sources/base-system/util-linux/po/eu.po` (CHUNK `chunk-a93db2e2ab03-00003-of-00003`)

**Purpose**
- Basque (`eu`) gettext catalog entries for a large set of util-linux commands (`lscpu`, `lsipc`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `agetty`, `script*`, `column`, `more`, `pg`, etc.).
- This chunk is mostly user-facing CLI/help/error text and option descriptions.

**Important symbols/configuration in this chunk**
- `#: path:line` source references tie each string to exact C locations.
- `msgid`/`msgstr` pairs define translation mapping; many `msgstr ""` are untranslated in this segment.
- `#, fuzzy` flags indicate uncertain/outdated translations needing review.
- `#, c-format` and plural forms (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) require strict placeholder/plural correctness.
- `#~` entries at the end are obsolete historical strings retained by gettext tooling.

**Dependencies**
- GNU gettext workflow (`.po` source -> compiled `.mo` catalogs).
- Runtime localization in util-linux binaries via gettext/libintl.
- Correct formatting semantics for C printf-style tokens (`%s`, `%d`, `%<PRIu64>`, etc.).

**Integration role**
- Central i18n layer for many independent utilities in util-linux.
- Reflects cross-module CLI surface changes; when command options/messages change in C sources, this file must be synchronized.

**Risks**
- Fuzzy/untranslated entries can cause partial English output and inconsistent UX.
- Placeholder mismatch in translated strings can cause runtime formatting bugs.
- Obsolete (`#~`) and stale translations can hide drift between current code and locale coverage.
- Plural/format-heavy entries are high-risk for subtle localization errors.

**Study notes**
- This chunk is a good index of util-linux feature exposure by command (especially newer namespace, mount, seccomp, landlock, zram options).
- For correctness audits, prioritize: `c-format` entries, pluralized entries, and heavily-optioned help text blocks.
- Use source refs in this file to jump directly into corresponding C implementations during repo-wide research.
