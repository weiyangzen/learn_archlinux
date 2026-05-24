# Research: sources/base-system/util-linux/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/fr.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/fr.po/chunk-552d214a018e-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/fr.po/chunk-552d214a018e-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/fr.po/chunk-552d214a018e-00003-of-00004_research.md` |
| 4 | 786432-911615 | `Docs/researches/chunks/sources/base-system/util-linux/po/fr.po/chunk-552d214a018e-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-552d214a018e-00001-of-00004`

### `sources/base-system/util-linux/po/fr.po` (chunk `00001/00004`)

**Purpose**
- GNU gettext PO catalog for French (`Language: fr`) translations of util-linux runtime/help/error messages.
- Maps English `msgid` strings from many util-linux components to French `msgstr`.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: util-linux 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-03-29`
  - `Plural-Forms: nplurals=2; plural=(n >= 2);`
  - `charset=UTF-8`
- `#, c-format` marks format-sensitive strings (`%s`, `%ju`, `%<PRIu64>`, etc.) that must stay placeholder-compatible.
- `#:` source references tie each translatable string to originating C files (e.g., `disk-utils/*`, `libfdisk/src/*`, `libmount/src/*`, `include/*`).

**Dependencies**
- Gettext toolchain/runtime locale loading (`LANG/LC_MESSAGES=fr`).
- util-linux binaries and libraries that emit these messages.
- Strong coupling to exact format specifiers and pluralization behavior expected by C code.

**Integration role**
- Central French localization layer across many commands (`fdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`, `fsck*`, etc.) and shared libs (`libfdisk`, `libmount`).
- Affects CLI UX, diagnostics, prompts, and safety warnings in disk/partition operations.

**Risks**
- Placeholder drift/mismatch in `c-format` entries can cause runtime formatting bugs or crashes.
- Semantic drift in critical prompts/warnings (write/erase/partition actions) can mislead users.
- Terminology inconsistency across tools (`disklabel`, `offset`, `wipe`, `discard`) may reduce operator clarity.
- Chunk ends mid-entry, so completeness/consistency must be validated across remaining chunks.

**Study notes**
- Treat this as data, not logic: quality checks should focus on placeholder parity, plural forms, and high-risk operational prompts.
- Prioritize review of destructive-action strings (`write`, `wipe`, `delete`, `discard`, repartition warnings).
- In next chunks, verify no `fuzzy`/untranslated carryovers and ensure terminology stays consistent with this section.

### Chunk 2: `chunk-552d214a018e-00002-of-00004`

## `sources/base-system/util-linux/po/fr.po` (chunk `552d214a018e-00002-of-00004`)

**Purpose**
- French gettext catalog segment for `util-linux`; maps English `msgid` strings to French `msgstr` for CLI help, errors, warnings, and status output.
- This chunk is heavily focused on operational/system tools (`libmount`, `login-utils`, `lsfd`, `blkid/findmnt/lsblk`, `kill`, `wipefs`, `uuid*`, `schedutils`, `chcpu/chmem`, etc.).

**Important symbols/configuration in this chunk**
- Standard PO primitives: source refs (`#:`), format flags (`#, c-format`), translator notes, plural entries (`msgid_plural`, `msgstr[0/1]`), and fuzzy markers (`#, fuzzy`).
- Critical runtime format tokens appear throughout and must remain exact: `%s`, `%d`, `%m`, `%ju`, `%<PRId64>`, etc.
- Message classifier convention appears (`"e "` prefix in some libmount hook messages) with explicit “do not translate” comments.
- Command UX text coverage includes option docs and usage banners for many binaries (`--json`, `--output`, `--filter`, `--timeout`, destructive flags like `--force`, etc.).

**Dependencies**
- Depends on GNU gettext/i18n flow (`xgettext/msgfmt`) and util-linux build/install locale handling.
- Couples to many source modules via referenced file/line anchors; if msgids change in code, this catalog needs sync.
- Depends on libc/kernel-facing terminology consistency because strings describe syscalls/ioctls and low-level behaviors.

**Integration role**
- User-facing localization layer across the util-linux suite.
- Directly affects readability/safety of diagnostics and help for admin operations (mount/unmount, auth/session tools, device probing, discard/wipe, scheduling, namespace/process controls).

**Risks observed in this chunk**
- Translation quality defects are visible (typos/semantic drift), e.g. suspicious phrases like `unnount(2)`, double negatives, malformed wording, and occasional inconsistent terminology.
- High-impact commands (`wipefs`, `blkdiscard`, auth/session tools) rely on precise warnings; mistranslation can increase operator error risk.
- Fuzzy entries indicate unresolved translations that may be stale after upstream msgid changes.
- Chunk is partial (starts/ends mid-file), so header metadata (e.g., `Plural-Forms`) and full consistency cannot be validated here.

**Study notes**
- Group this chunk mentally by subsystem for review: `libmount`/mount stack, `login-utils` auth/session, `misc-utils` filesystem/process/network helpers, `schedutils`, `sys-utils` hardware/block controls.
- Prioritize QA on safety-critical strings: destructive operations, permission/auth failures, and option mutual-exclusion errors.
- For future pass, run PO lint checks (`msgfmt --check --check-format`) and terminology consistency review across related command families (`mount/findmnt/lsblk/blkid`, `su/login/chsh/chfn`).

### Chunk 3: `chunk-552d214a018e-00003-of-00004`

## `sources/base-system/util-linux/po/fr.po` (chunk `552d214a018e-00003-of-00004`)

### Purpose
French gettext catalog for `util-linux` user-facing text. This chunk localizes help text, diagnostics, status lines, and warnings for many `sys-utils/*` and some `term-utils/*` commands (e.g., `dmesg`, `mount/umount`, `nsenter/unshare`, `hwclock/rtcwake`, `ipc*`, `losetup`, `swapon`, `setpriv`, `lscpu`, `wdctl`, `agetty`).

### Important symbols/configuration seen
- `msgid` / `msgstr`: source English string to French translation.
- `#, c-format`: format-string contract must stay compatible with C `printf` placeholders.
- Plurals: `msgid_plural` with `msgstr[0]` / `msgstr[1]`.
- Translator notes/comments present (`TRANSLATORS`, `NOTE`, fuzzy markers), including constraints like keeping literals (`on|off`, command names) unchanged.
- Extensive CLI option/help coverage (`--json`, `--raw`, `--time-format`, namespace flags, mount propagation flags, capability/security options, etc.), indicating this file tracks evolving command surfaces.

### Dependencies
- Build-time i18n toolchain: gettext (`xgettext`, `msgfmt`, PO handling).
- Runtime: `util-linux` binaries linked with localization support (`setlocale`/gettext/libintl behavior).
- Tight coupling to referenced source files/line anchors (e.g., `sys-utils/*.c`, `term-utils/agetty.c`): msgids must match upstream strings exactly.

### Integration role
Acts as the French localization layer across a wide swath of base-system admin tooling. It is not logic code, but it directly shapes operator UX, error comprehension, and discoverability of advanced options in critical system commands.

### Risks
- **Format-string mismatch risk** in `c-format` entries (`%d`, `%s`, `%<PRI...>`): can cause runtime formatting errors or broken output.
- **Semantic drift**: mistranslating operationally sensitive options/messages (mount namespace, privilege, swap, RTC) can mislead users.
- **Literal-token corruption**: translating tokens that must remain exact (`on|off`, option names, command keywords) can break usability.
- **Staleness/fuzzy entries**: fuzzy or outdated translations can lag new features and produce inconsistent help.
- **Chunk boundary truncation**: this excerpt ends mid-entry, so completeness/consistency must be validated against full file.

### Study notes
- Prioritize automated checks: `msgfmt --check-format` and PO linting for placeholders/plurals.
- Review high-impact command domains first: `mount/umount`, `setpriv`, `nsenter/unshare`, `swapon`, `hwclock/rtcwake`.
- Audit translator notes and fuzzy entries as policy hotspots (they often encode “do not translate literal” rules).
- If researching behavior, treat these strings as UI surface only; actual semantics live in referenced C sources.

### Chunk 4: `chunk-552d214a018e-00004-of-00004`

## `sources/base-system/util-linux/po/fr.po` (chunk `552d214a018e-00004-of-00004`)

**Purpose**
- French gettext catalog entries for many `util-linux` CLI tools, mainly `term-utils/*` and `text-utils/*`.
- Maps user-facing `msgid` (English source strings) to `msgstr` (French translations), including help text, runtime errors, prompts, and interactive UI hints.

**Important symbols / configuration visible in this chunk**
- Source references (`#: term-utils/agetty.c:...`, etc.) tie each string to C source call sites.
- `#, c-format` marks format-sensitive strings; translations must preserve placeholders (`%s`, `%d`, `%m`, `%<PRIu64>`, positional `%1$s`).
- Pluralization is present via `msgid_plural` + `msgstr[0]` / `msgstr[1]`.
- Obsolete history entries (`#~ msgid`, `#~ msgstr`) are retained for translator context but not active at runtime.

**Dependencies**
- Standard GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`) and locale runtime loading.
- Tight dependency on upstream source-string stability in util-linux C files (option text, diagnostics, prompts).

**Integration role**
- Directly affects UX and operability for French locale users across login/TTY/session tooling (`agetty`, `mesg`, `script*`, `setterm`, `wall`, `write`) and text filters/viewers (`column`, `more`, `pg`, `hexdump`, etc.).
- Particularly critical for option help and error messages where users need exact behavioral guidance.

**Risks**
- Format-specifier mismatch risk in `c-format` messages can cause runtime formatting errors or undefined behavior.
- Terminology drift/staleness risk: many `#~` obsolete entries indicate ongoing upstream string churn.
- Translation precision risk for operational/security-relevant text (e.g., login/session behavior, permission/TTY status messages).

**Study notes**
- For validation, prioritize automated `msgfmt --check-format` and targeted review of high-impact tools (`agetty`, `script*`, `setterm`, `write/wall`).
- Compare active vs obsolete entries to identify recently changed CLI semantics/options that may need translator attention.
- Pay extra attention to placeholders and quoting style in multi-line help strings and interactive prompts.
