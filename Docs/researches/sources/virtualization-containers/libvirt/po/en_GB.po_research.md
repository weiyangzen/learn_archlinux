# Research: sources/virtualization-containers/libvirt/po/en_GB.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/en_GB.po`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/en_GB.po/chunk-0ba110cbe835-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/en_GB.po/chunk-0ba110cbe835-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/en_GB.po/chunk-0ba110cbe835-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/en_GB.po/chunk-0ba110cbe835-00004-of-00005_research.md` |
| 5 | 1048576-1217440 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/en_GB.po/chunk-0ba110cbe835-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0ba110cbe835-00001-of-00005`

## Chunk Notes: `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk-0ba110cbe835-00001-of-00005)

### Purpose
This chunk is the beginning of libvirt’s UK English gettext catalog (`.po`). It maps source strings (`msgid`) to UK-localized output (`msgstr`) used across CLI tools, daemons, and drivers.

### Important symbols / configuration
- PO header metadata is present and important for tooling/versioning:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-04-07`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Weblate 5.16.2`
- Translation entry structure:
  - `msgid` = source string
  - `msgstr` = localized string
  - flags like `c-format`, `sh-format`, `fuzzy` affect validation/quality.
- Extensive use of positional format placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.), which must be preserved exactly.

### Dependencies
- GNU gettext PO ecosystem (msgfmt/msgmerge/Weblate-style workflow).
- Libvirt i18n plumbing that loads locale catalogs at runtime.
- C/C shell format-string semantics (because of `c-format`/`sh-format` entries).

### Integration role
- Centralized user-facing text layer for libvirt components:
  - command help/usage (`virsh`, admin tools, daemons),
  - validation and error messages (QEMU/Xen/network/storage/security/cgroups/certs/migration/etc.),
  - status/event output.
- This file helps keep behavior text-consistent while allowing locale-specific spelling/style (e.g., “authorisation”, “initialisation”, “recognised”).

### Risks / quality concerns seen in this chunk
- `fuzzy` entries indicate uncertain/outdated translations and require review.
- Placeholder mismatch risk is high; incorrect specifier/order can break runtime formatting.
- Some strings are intentionally unchanged (en_US==en_GB), so subtle edits can unintentionally diverge from upstream meaning.
- Partial chunk ends mid-entry, so completeness/consistency checks need full-file pass.

### Study notes
- Group entries by domain (`Domain`, `Network`, `Storage`, `Checkpoint`, `Migration`, `CPU`, `TLS`) to understand libvirt subsystem surface area quickly.
- Prioritize auditing:
  1. all `#, fuzzy` entries,
  2. all `c-format` entries for placeholder parity,
  3. daemon/help path strings where docs or flags may have changed.
- This chunk already reveals broad feature coverage (checkpoints, incremental backup, CH/Cloud-Hypervisor, security/auth paths), so translation maintenance is tightly coupled to active libvirt feature evolution.

### Chunk 2: `chunk-0ba110cbe835-00002-of-00005`

## CHUNK Notes — `sources/virtualization-containers/libvirt/po/en_GB.po` (`chunk-0ba110cbe835-00002-of-00005`)

### Purpose
This chunk is a middle slice of libvirt’s `en_GB` gettext catalog, containing user-facing diagnostics/help text (mostly `H` through `T`) for daemon/runtime errors and virsh CLI output.

### Important symbols and formatting conventions
- `msgid` = source string key used by libvirt code paths.
- `msgstr` = British-English localized output.
- Flags seen here:
  - `#, c-format`: positional printf placeholders like `%1$s`, `%2$d` must stay type/order-safe.
  - `#, sh-format`: shell-style expansions (for helper scripts).
  - `#, fuzzy`: translation may be stale/needs review.
- Many `msgstr ""` entries are untranslated in this locale file (will usually fall back to `msgid` at runtime).
- Multiline strings and embedded `\n` indicate exact CLI formatting requirements.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- libvirt/virsh code emitting these message IDs across multiple drivers (QEMU, Xen, bhyve, VBox, VZ, networking/storage/node subsystems).
- Strict coupling to C format specifiers and argument typing from libvirt source.

### Integration role
- Centralizes UX text for validation failures, capability checks, authorization gates, migration compatibility, and device-model constraints.
- Provides consistent messaging across daemon APIs and virsh commands (e.g., “requires authorization”, “not supported by this QEMU binary”, “Invalid/Missing …”).

### Risks in this chunk
- Placeholder mismatch risk in translated strings (`%1$s/%1$d/%1$zu`), which can cause runtime formatting bugs.
- `fuzzy` entries may be semantically outdated versus current code behavior.
- Empty `msgstr` values reduce localization completeness.
- Inconsistent terminology/spelling variants (e.g., “datacenter/datacentre”, capitalization) can create UX inconsistency.
- Messages about security/migration compatibility are high-impact; wording drift can mislead operators.

### Study notes
- The chunk is heavily dominated by:
  - input/schema validation (`Invalid …`, `Missing …`, `Malformed …`);
  - platform/driver capability constraints (`Only … supported`, `… not supported by this QEMU binary`);
  - migration/source-target compatibility checks (`Target … does not match source …`);
  - authorization controls (`… requires authorization`).
- For deeper source research, cross-reference these `msgid`s against emitting C files to map each message to subsystem and code path.

### Chunk 3: `chunk-0ba110cbe835-00003-of-00005`

## `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk `00003/00005`)

**Purpose**
- GNU gettext PO catalog for libvirt’s `en_GB` locale, mapping `msgid` (source strings) to UK-English `msgstr` output.
- This chunk is dominated by operational/error text and virsh/virt-admin help/CLI strings (roughly `Unable...`, `Unknown...`, `Unsupported...`, `cannot...`, `failed to...`).

**Important symbols / configuration patterns**
- `#, c-format` / `#, sh-format`: marks printf/shell-style placeholders that must be preserved.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu`: reordering-safe formatting contracts with C callers.
- `#, fuzzy`: translation marked uncertain/outdated; often indicates needs review after upstream string change.
- Empty `msgstr ""`: untranslated entries (runtime typically falls back to source `msgid`).
- Domain-specific namespaces appear via message text: QEMU, Xen, VFIO, SELinux, AppArmor, cgroups, OVS, RBD, TLS, migration/checkpoints/snapshots.

**Dependencies**
- Depends on gettext tooling/runtime (`msgfmt`, `libintl`) and libvirt message extraction/update flow.
- Coupled to libvirt source callsites that emit these exact `msgid`s with matching argument counts/types.

**Integration role**
- User-facing diagnostics and command help across daemon + CLI paths.
- Helps keep UK spelling/wording consistency where translated (`virtualisation`, `initialise`, etc.), while still sharing source-English base.

**Risks observed in this chunk**
- High volume of `fuzzy`/empty translations can yield mixed quality and inconsistent output.
- Placeholder mismatch risk in translated strings (type/order must match `msgid`) can cause format/runtime issues.
- Text quality defects present in source/translation corpus (example typo: `Unnkown proxy type`), which can leak to user-facing output.
- Chunk starts/ends mid-entry, so local review can miss context continuity and nearby plural/header metadata.

**Study notes**
- Prioritize QA on `fuzzy` entries with `c-format`.
- Run `msgfmt --check-format` and PO linting during updates.
- For localization research, track clusters by subsystem terms in `msgid` (networking, storage, migration, security) to map where libvirt surfaces errors most densely.

### Chunk 4: `chunk-0ba110cbe835-00004-of-00005`

## `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk `786432-1048576`)

**Purpose**
- This chunk is part of libvirt’s British English gettext catalog, defining user-facing diagnostics and CLI/help text.
- It mainly covers validation and runtime error strings (`invalid`, `missing`, `unknown`, `unsupported`, `unable to...`) plus command descriptions (`list`, `set`, `start`, `snapshot`, `migration`, etc.).

**Important symbols/configuration**
- `msgid` = source string key; `msgstr` = en_GB translation.
- Flags seen:
  - `#, c-format`: string uses C printf placeholders (often positional like `%1$s`, `%2$d`).
  - `#, fuzzy`: translation may be stale or uncertain.
- Many entries have empty `msgstr ""` (not yet translated/reviewed).
- Numbered placeholders are heavily used, so argument order safety is a key concern.

**Dependencies (from content pattern)**
- Gettext/i18n toolchain (`.po` processing, msgfmt-like validation).
- libvirt subsystems referenced in messages: QEMU, libxenlight, migration, storage pools/volumes, network/nwfilter, node devices, TPM/SEV/SGX, iothreads, vhostuser, snapshots/checkpoints.
- CLI surface appears to include `virsh` command help/options and daemon/admin messages.

**Integration role**
- Central text layer for errors/help emitted across libvirt drivers and management commands.
- Provides localization boundary without changing backend logic; message IDs must stay stable for translation reuse.
- This section is especially rich in operational diagnostics, so it impacts debuggability and operator UX.

**Risks**
- Placeholder mismatch risk in `c-format` entries (runtime formatting errors or wrong values shown).
- `fuzzy`/empty translations can regress clarity or fall back unexpectedly.
- Terminology drift across subsystems (e.g., checkpoint vs snapshot, network port vs interface) can confuse users.
- Mixed wording consistency issues (US/UK spelling and legacy phrasing) may indicate partial updates.

**Study notes**
- Useful way to study this file is by grouping `msgid` prefixes:
  - `invalid/missing/unknown/unsupported/unable/unexpected` for parser+validation behavior.
  - `list/set/start/print/report` for CLI command surface.
- Track newer features by keywords in this chunk (`vhostuser`, `iothread`, `SEV/SGX`, `virtiofs`, `post-copy`) to infer active capability areas.
- For change review, prioritize `#, fuzzy` + `c-format` entries first, then empty `msgstr` items.

### Chunk 5: `chunk-0ba110cbe835-00005-of-00005`

## File: `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk `1048576-1217440`)

- **Purpose**
  - This chunk is part of libvirt’s gettext catalog for British English, mapping runtime/CLI message IDs (`msgid`) to localized strings (`msgstr`).
  - It heavily covers validation/capability errors around vCPU, virtio/vhost devices, migration, video/VNC, VLAN, storage volumes, and backend/platform support checks.

- **Important symbols/configuration**
  - `msgid` / `msgstr`: source message and translation.
  - Flags:
    - `#, c-format`: string includes positional format placeholders like `%1$s`, `%2$u`.
    - `#, fuzzy`: translation is tentative/outdated and needs review.
    - `#~`: obsolete/deleted historical entries retained for translator context.
  - Many entries have empty `msgstr ""`, indicating untranslated or intentionally deferred text in this locale file.

- **Dependencies**
  - Gettext tooling and PO/MO compilation flow (`msgfmt`-style format checks are especially relevant for `c-format` strings).
  - Upstream libvirt/QEMU/libxl/vz code paths that emit these exact `msgid` strings.
  - CLI/daemon surfaces (notably virsh/libvirtd error/reporting paths).

- **Integration role**
  - Provides user-facing diagnostics and help text; this file is not logic itself but a UX and operability layer for libvirt features.
  - Encodes feature-gating feedback (for example, “not supported by this QEMU binary”) that mirrors runtime capability probing elsewhere in source.

- **Risks**
  - `fuzzy` or empty translations can cause inconsistent UX or fallback behavior.
  - Positional format placeholders must stay exactly compatible; mismatch can break formatting or produce misleading errors.
  - Obsolete (`#~`) and active messages coexisting increases maintenance drift risk during rebases/version bumps.
  - Terminology inconsistency across near-duplicate capability errors can reduce operator clarity.

- **Study notes**
  - Prioritize auditing active `fuzzy` + empty `msgstr` entries in high-frequency areas: vCPU hotplug, migration, virtiofs, VNC/video, and storage volume operations.
  - Track recurring “not supported with this QEMU binary” strings as a proxy map of capability checks in core drivers.
  - Treat `#~` blocks as historical context only; do not assume they are reachable in current code paths.
