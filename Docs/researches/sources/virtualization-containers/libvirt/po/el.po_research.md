# Research: sources/virtualization-containers/libvirt/po/el.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/el.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/el.po/chunk-4014c84dd73f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/el.po/chunk-4014c84dd73f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/el.po/chunk-4014c84dd73f-00003-of-00004_research.md` |
| 4 | 786432-952040 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/el.po/chunk-4014c84dd73f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4014c84dd73f-00001-of-00004`

## `sources/virtualization-containers/libvirt/po/el.po` (chunk `00001/00004`)

### Purpose
- Greek localization catalog (`.po`) for libvirt user-facing text.
- Maps English `msgid` strings to Greek `msgstr` for CLI help, status output, and error messages across libvirt tools/daemons.

### Important symbols/configuration
- Header metadata defines translation behavior and provenance:
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-02-01`
  - `X-Generator: Weblate 5.15.2`
- Frequent flags:
  - `#, c-format` indicates positional printf tokens like `%1$s`, `%2$d` must be preserved exactly.
  - `#, fuzzy` marks potentially outdated/approximate translations needing review.
- Many entries currently have empty `msgstr ""` (untranslated), while some are translated to Greek.

### Dependencies
- GNU gettext toolchain (`xgettext`/`msgfmt`) and libvirt i18n build flow.
- Upstream POT synchronization and translation platform workflow (Weblate/Fedora translation team).
- Runtime locale environment (`LANG`/`LC_MESSAGES`) to activate this catalog.

### Integration role
- Compiled into locale `.mo` artifacts and loaded by libvirt components (e.g., `virsh`, libvirt daemons/utilities) for Greek output.
- Covers broad subsystem text visible in this chunk: command usage/help, networking, storage, migration, CPU/NUMA, auth/TLS, device operations, and failure diagnostics.

### Risks
- Placeholder mismatch risk in `c-format` entries (`%1$s` order/type errors can break formatting or produce wrong diagnostics).
- `fuzzy` and empty `msgstr` reduce localization quality and can leave mixed Greek/English UX.
- Whitespace/newline-sensitive help text blocks can be malformed if translators alter layout.
- Chunk is truncated mid-entry (`"Miss...`), so completeness/consistency cannot be fully validated from this segment alone.

### Study notes
- Prioritize QA on:
  - all `#, c-format` entries,
  - all `#, fuzzy` entries,
  - long multi-line help blocks and option tables.
- Cross-check pluralized messages against Greek plural rules from header.
- In later chunks, verify file-level consistency (duplicate msgids, untranslated critical errors, and final syntax validity for `msgfmt`).

### Chunk 2: `chunk-4014c84dd73f-00002-of-00004`

## `sources/virtualization-containers/libvirt/po/el.po` (CHUNK `chunk-4014c84dd73f-00002-of-00004`, bytes `262144-524288`)

### Purpose
This chunk is part of libvirt’s Greek gettext catalog (`el.po`), mapping English runtime/CLI strings (`msgid`) to Greek (`msgstr`) for virsh/libvirt errors, status text, and help output.

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: canonical source string vs localized Greek string.
- Flags:
  - `#, fuzzy`: translation is uncertain/stale and needs review.
  - `#, c-format`, `#, sh-format`: string uses printf/shell placeholders and must preserve format compatibility.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu` are heavily used and order-sensitive.
- Many entries still have empty `msgstr ""`, meaning untranslated (fallback to English at runtime).

### Dependencies
- GNU gettext toolchain and PO/MO compilation.
- libvirt/virsh code paths that emit these exact `msgid` strings.
- Runtime locale selection (`LANG`, `LC_MESSAGES`) for activation.

### Integration role
- Provides localized operator-facing output for major subsystems: QEMU, migration, NUMA, network, storage, TLS/auth, snapshots, device hotplug, policy/authorization.
- This chunk is especially dense in:
  - capability/unsupported-feature diagnostics (`Unsupported ...`, `Unknown ...`)
  - failure paths (`Unable to ...`, `cannot ...`)
  - migration compatibility mismatch messages (`Target ... does not match source ...`)
  - virsh command help text and action descriptions.

### Risks
- Placeholder mismatch in translated `c-format`/`sh-format` strings can break formatting or cause runtime i18n errors.
- `fuzzy` entries may show outdated/incorrect Greek phrasing after upstream msgid changes.
- Empty `msgstr` coverage gaps reduce localization quality and operator clarity.
- Security/auth/TLS and destructive-operation strings require high translation precision to avoid operational mistakes.
- Source-string typos present in msgids (e.g., `Unnkown`) are frozen keys; “fixing” them only in PO can break lookup.

### Study notes
- For QA, prioritize `#, c-format` + `#, fuzzy` entries first.
- Keep terminology consistent across repeated error families (`Unable to...`, `cannot...`, `Unsupported...`, `Unknown...`).
- Migration and device-compatibility messages in this chunk are high-value for debugging; verify placeholder accuracy and semantic fidelity before broader stylistic polish.

### Chunk 3: `chunk-4014c84dd73f-00003-of-00004`

## Chunk Notes: `sources/virtualization-containers/libvirt/po/el.po` (`chunk-4014c84dd73f-00003-of-00004`)

**Purpose**
- This chunk is part of libvirt’s Greek gettext catalog (`.po`) for user-facing CLI/runtime messages.
- It localizes a wide range of operational text: command help, validation errors, migration/snapshot/storage/network/domain lifecycle messages, and QEMU/libvirt backend failures.

**Important symbols/configuration**
- Core gettext fields appear repeatedly:
  - `msgid` = source English string.
  - `msgstr` = Greek translation target.
  - Flags like `#, c-format` indicate printf-style placeholder validation requirements.
  - Flags like `#, fuzzy` mark uncertain/outdated translations.
- Many entries in this chunk have empty `msgstr`, so translation coverage is incomplete here.
- Placeholder-heavy messages (`%1$s`, `%2$d`, etc.) are common and must preserve ordering/types exactly.

**Dependencies**
- Depends on gettext tooling/runtime behavior (`msgfmt`, locale catalogs).
- Tightly coupled to libvirt/virsh message keys in source code; catalog correctness depends on upstream string stability.
- Format-checking depends on `c-format` compliance and plural/context rules in gettext workflow.

**Integration role**
- Acts as a presentation layer for diagnostics/help emitted by libvirt components (domain, network, storage, migration, device hotplug, auth, security labels, QEMU monitor interactions).
- Improves operator usability in Greek locales without changing core execution logic.

**Risks**
- Empty `msgstr` entries cause fallback to English, giving mixed-language UX.
- `fuzzy` entries may be semantically stale after upstream msgid changes.
- Any placeholder mismatch in translated `c-format` strings can cause runtime formatting errors or broken diagnostics.
- Highly technical terms (migration, snapshots, hostdev, iothreads, cgroups, SEV/SGX) are easy to mistranslate and can mislead troubleshooting.

**Study notes**
- Prioritize audit of `#, c-format` + `#, fuzzy` entries first.
- Run strict catalog checks (`msgfmt --check-format --check`) before shipping locale updates.
- For consistency, align terminology for recurring objects: domain, pool, volume, snapshot, checkpoint, interface, hostdev, migration, and security label.
- Because this is chunk 3/4, final quality conclusions should wait until all chunks of `el.po` are reviewed.

### Chunk 4: `chunk-4014c84dd73f-00004-of-00004`

## CHUNK Notes: [sources/virtualization-containers/libvirt/po/el.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/el.po)

### Purpose
This chunk is the tail of the Greek gettext catalog for libvirt/virsh messages (roughly `s`→`z` keys). It localizes CLI/help text and runtime errors, especially around QEMU capabilities, device models, migration, storage, snapshots, and validation failures.

### Important symbols / configuration patterns
- `msgid` / `msgstr`: source string to translated Greek output mapping.
- `#, c-format`: format-checked strings with positional specifiers (`%1$s`, `%2$d`, etc.); translator must preserve placeholders.
- `#, fuzzy`: tentative/outdated translations needing review.
- `#~ msgid` / `#~ msgstr`: obsolete/removed historical entries retained by gettext tools.
- Many entries have empty `msgstr ""`, indicating untranslated strings.

### Dependencies
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Libvirt code paths that emit these exact `msgid` keys (QEMU, storage, network, virsh command layer).
- Format-string safety depends on gettext validation (`msgfmt --check-format` behavior in build/CI).

### Integration role
- User-facing localization layer for libvirt daemons/tools; does not change logic, but controls operator-facing diagnostics and command descriptions.
- Strongly tied to fast-moving feature checks (e.g., SGX, virtiofs, vDPA, swtpm, migration flags), so PO drift reflects feature churn.

### Risks
- Empty translations cause mixed-language UX (English fallback among Greek messages).
- `fuzzy` entries may be semantically stale after upstream msgid changes.
- Placeholder/order mistakes in `c-format` strings can produce broken output or runtime formatting issues.
- Obsolete `#~` entries can add noise during maintenance if not periodically pruned.

### Study notes
- This segment is heavily validation/error-centric (`unsupported`, `unexpected`, `unknown`, `unable to...`), useful for mapping libvirt’s failure taxonomy.
- Good follow-up checks for this file:
  1. Count untranslated/fuzzy entries.
  2. Run format-string validation for positional specifiers.
  3. Prioritize high-frequency operational paths (migration, storage, network, snapshot, QEMU capability errors) for translation completeness.
