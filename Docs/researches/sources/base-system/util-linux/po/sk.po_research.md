# Research: sources/base-system/util-linux/po/sk.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/sk.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/sk.po/chunk-2a2813f99111-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/sk.po/chunk-2a2813f99111-00002-of-00003_research.md` |
| 3 | 524288-647971 | `Docs/researches/chunks/sources/base-system/util-linux/po/sk.po/chunk-2a2813f99111-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2a2813f99111-00001-of-00003`

## CHUNK Analysis — `sources/base-system/util-linux/po/sk.po` (bytes 0–262144)

### Purpose
This chunk is a **GNU gettext PO localization file** for Slovak (`sk`) translations of util-linux user-facing messages. It maps English `msgid` strings to Slovak `msgstr` strings for many utilities (partitioning, filesystems, login/session tools, mount/libmount, etc.).

### Important symbols and configuration
- Header metadata defines translation behavior and provenance:
  - `Project-Id-Version: util-linux 2.37-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2021-09-13`
  - `Language: sk`
  - `Plural-Forms: nplurals=3; plural=(n==1 ? 0 : n>=2 && n<=4 ? 1 : 2);`
- Core PO constructs present:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0..2]`
  - `#, c-format` (format-string-sensitive translations)
  - `#, fuzzy` markers (needs translator review)
  - source references like `#: disk-utils/fdisk.c:...` for traceability
- This chunk includes many untranslated entries (`msgstr ""`) and fuzzy entries, especially in newer/expanded command help and error paths.

### Dependencies
- Depends on the gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) and util-linux i18n hooks.
- Coupled to source modules listed in references (e.g., `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, `sys-utils/*`).
- Runtime dependency is locale selection (`LANG/LC_MESSAGES`) and compiled `.mo` output.

### Integration role
- Central localization layer for Slovak CLI output across util-linux.
- Affects:
  - UX clarity in interactive tools (`fdisk`, `cfdisk`, `sfdisk`, `fsck`, `mkswap`, etc.)
  - Safety-critical prompts/warnings (partition writes, signature wiping, mount/login errors)
  - Help text/option descriptions and diagnostics formatting.

### Risks
- **Staleness risk**: `POT-Creation-Date` is 2026 while revision is 2021; many newer strings are untranslated.
- **Correctness risk**: `fuzzy` translations may be semantically outdated.
- **Runtime formatting risk**: `c-format` entries must preserve placeholders/types/order; mistranslation can break output or diagnostics.
- **Pluralization risk**: Slovak plural forms are configured, but incomplete plural entries (empty `msgstr[n]`) can produce fallback English or bad output.
- **Operational risk**: unclear/incomplete translation of destructive-action prompts could increase operator mistakes.

### Study notes
- Prioritize review of:
  - `#, fuzzy` entries
  - empty `msgstr` entries in high-impact commands (`fdisk/sfdisk/partx/mount/login`)
  - all `c-format` and pluralized strings
- Validate with tooling:
  - `msgfmt --check --check-format`
  - grep/report for `#, fuzzy` and `msgstr ""`
- This is a **partial file view**; chunk ends mid-entry, so full-file consistency checks are still required.

### Chunk 2: `chunk-2a2813f99111-00002-of-00003`

## CHUNK Notes — `sources/base-system/util-linux/po/sk.po` (bytes 262144–524288)

**Purpose**
- This chunk is part of the Slovak gettext catalog for `util-linux`.
- It maps English UI/help/error strings (`msgid`) from many utilities to Slovak translations (`msgstr`).

**Important symbols / structure**
- `msgid` / `msgstr`: source string and localized output.
- `#:` references: source locations (for example `lsfd-cmd/lsfd.c`, `misc-utils/findmnt.c`, `sys-utils/mount.c`).
- `#, fuzzy` and `#| msgid ...`: translation is flagged as uncertain/outdated after source-string changes.
- `#, c-format` and `no-c-format`: format-string validation context.
- Plural handling appears via `msgid_plural` and `msgstr[0..2]` (Slovak plural forms in use).

**What this chunk covers**
- Large sets of CLI help text and diagnostics for tools including `lsfd`, `blkid`, `findmnt`, `lsblk`, `kill`, `hardlink`, `logger`, `uuid*`, `waitpid`, `wipefs`, `chrt`, `taskset`, `mount`, `dmesg`, IPC tools, and others.
- Many newly added/advanced options are visible (JSON output, filters, counters, namespace and scheduling features, summary modes).

**Dependencies**
- GNU gettext toolchain and runtime locale loading (`msgfmt`, `msgmerge`, `libintl` behavior).
- Tight coupling to upstream C sources via referenced strings and format specifiers.

**Integration role**
- Provides Slovak localization layer across the util-linux command suite.
- Affects end-user CLI UX only (help/errors/output labels), not command logic.

**Risks**
- Many empty `msgstr ""` entries mean fallback to English for Slovak users.
- `fuzzy` entries may be skipped in compiled catalogs, also causing English fallback.
- Any format-specifier mismatch (`%s`, `%ju`, `%<PRId64>`, etc.) can break localization build checks or produce runtime-format issues if not caught.
- Rapid upstream string churn across many utilities can leave translation coverage stale.

**Study notes**
- Prioritize de-fuzzying and translating high-traffic/safety-relevant commands first (`mount`, `umount`, `blkid`, `lsblk`, `fstrim`, `dmesg`).
- Validate with `msgfmt --check-format` and review plural entries carefully.
- Use source references in this chunk to batch translation by subsystem (`misc-utils`, `sys-utils`, `schedutils`) for maintainability.

### Chunk 3: `chunk-2a2813f99111-00003-of-00003`

### `sources/base-system/util-linux/po/sk.po` (CHUNK: bytes 524288–647971)

**Purpose**
- This chunk is part of the Slovak (`sk`) gettext catalog for `util-linux`.
- It maps English UI/help/error strings (`msgid`) from many C tools to Slovak translations (`msgstr`).

**Important Symbols / Configuration**
- `#: path:line` links each string to source call sites (mostly `sys-utils/*`, `term-utils/*`, `text-utils/*`).
- `#, c-format` marks format-string entries that must preserve placeholders.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `msgid_plural` with `msgstr[0..2]` shows Slovak plural handling.
- `#~` entries are obsolete/deprecated strings retained by gettext history.
- Many entries in this chunk still have empty `msgstr ""` (untranslated).

**Dependencies**
- GNU gettext toolchain (`po` editing/merge/compile flow).
- Upstream `util-linux` source message extraction from referenced C files.
- Runtime locale selection (`LANG`/`LC_MESSAGES`) to load compiled catalog.

**Integration Role**
- Provides localized CLI UX for a large cross-section of tools:
  - Namespaces/privilege/process tools (`nsenter`, `unshare`, `setpriv`, `setarch`, `prlimit`, `renice`).
  - Storage/system tools (`mountpoint`, `umount`, `swapon`, `swapoff`, `zramctl`, `rtcwake`, `wdctl`).
  - Terminal/text tools (`agetty`, `script*`, `setterm`, `wall`, `write`, `column`, `hexdump`, `more`, `pg`, etc.).
- Acts as a user-facing compatibility layer without changing tool logic.

**Risks**
- Empty translations cause partial English fallback and inconsistent UX.
- `fuzzy` entries can be semantically stale after upstream option/help changes.
- `c-format` mistranslations can break runtime formatting or produce wrong output.
- Plural-form or punctuation mismatches can reduce clarity in operational/safety-critical messages.

**Study Notes**
- This chunk is a strong map of util-linux command surface and option evolution.
- High-priority review targets: security/privilege tools (`setpriv`, `unshare`, `nsenter`) and destructive/system-state tools (`swapon/swapoff`, `umount`, `switch_root`).
- Good audit strategy: validate all `c-format` + `fuzzy` + plural entries first, then fill empty `msgstr` for most-used commands.
