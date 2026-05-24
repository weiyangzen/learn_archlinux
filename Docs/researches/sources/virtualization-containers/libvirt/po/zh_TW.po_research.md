# Research: sources/virtualization-containers/libvirt/po/zh_TW.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/zh_TW.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_TW.po/chunk-6fa8f8749fed-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_TW.po/chunk-6fa8f8749fed-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_TW.po/chunk-6fa8f8749fed-00003-of-00004_research.md` |
| 4 | 786432-850997 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_TW.po/chunk-6fa8f8749fed-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6fa8f8749fed-00001-of-00004`

### CHUNK Notes: `sources/virtualization-containers/libvirt/po/zh_TW.po` (bytes 0–262144)

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for libvirt user-facing strings.
- Localizes CLI help, daemon usage text, status lines, and a large volume of runtime error messages.

**Important symbols / configuration**
- PO header fields define catalog metadata and behavior:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-03-20`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
- Many entries use `#, c-format` with positional placeholders (`%1$s`, `%2$d`, etc.), requiring strict placeholder preservation.
- `#, fuzzy` marks uncertain/outdated translations.
- Many `msgstr ""` entries are untranslated in this chunk.

**Dependencies**
- GNU gettext PO/MO workflow (extraction, merge, compile).
- libvirt code paths that emit these `msgid`s (virsh, daemons, drivers, migration/network/storage subsystems).
- C `printf`-style formatting compatibility.

**Integration role**
- Serves as locale data consumed at runtime when `zh_TW` locale is active.
- Touches broad operational surface: domain lifecycle, migration, network, storage, auth/TLS/SSH, NUMA/CPU, device hotplug, and daemon admin commands.

**Risks**
- Placeholder mismatch risk in translated `msgstr` for `c-format` entries (can break output or cause runtime format errors).
- High untranslated volume leads to mixed-language UX (fallback to English).
- `fuzzy` entries may be semantically stale after upstream string changes.
- Header date mismatch (`POT` newer than `PO revision`) suggests pending sync work.

**Study notes**
- Prioritize QA on:
  - `c-format` entries with numbered specifiers and escaped `%`.
  - Security/authentication and migration errors (high operator impact).
  - CLI help/synopsis sections for command usability.
- Run gettext validation (`msgfmt --check-format`) and fuzzy-resolution pass before release.
- Since this is chunk 1/4, final quality assessment should include remaining chunks for consistency and completion rate.

### Chunk 2: `chunk-6fa8f8749fed-00002-of-00004`

## FILE: `sources/virtualization-containers/libvirt/po/zh_TW.po` (CHUNK `chunk-6fa8f8749fed-00002-of-00004`)

- **Purpose**: Traditional Chinese gettext catalog segment for libvirt/virsh/libvirtd messages. This chunk is a mid-file alphabetical slice (roughly `No...` through `domain...`) containing error text, command help text, and status strings.
- **Important symbols/configuration**:
  - `msgid` = source English key, `msgstr` = zh_TW translation.
  - Format markers like `#, c-format` and `#, sh-format` indicate positional/typed placeholders (`%1$s`, `%1$d`, etc.) that must be preserved exactly.
  - `#, fuzzy` marks uncertain/outdated translations requiring review.
  - Many entries still have empty `msgstr ""`, indicating untranslated strings in this slice.
- **Dependency surface**:
  - Depends on gettext PO tooling and libvirt i18n build pipeline.
  - Strings reference many subsystems: QEMU, Xen, storage pools/volumes, network, node devices, migration, TLS/certs, ACL/authorization, cgroups, snapshots/checkpoints.
- **Integration role**:
  - Supplies localized runtime output across daemon logs, API errors, and virsh CLI help.
  - Serves as a cross-component UX layer: same PO file unifies terminology for virtualization operations and failure modes.
- **Risks**:
  - Placeholder mismatch risk in formatted strings can break runtime formatting or produce wrong diagnostics.
  - Large number of untranslated/fuzzy entries causes mixed-language UX and weaker operability.
  - Security/ops-critical messages (TLS, auth, permissions, migration safety) need precise translation; ambiguity can mislead incident handling.
  - Consistency risk: repeated terms (domain/pool/device/state verbs) may diverge if fuzzy entries are accepted without glossary control.
- **Study notes**:
  - Prioritize review by severity domain: auth/TLS/authorization, destructive ops (`destroy`, `undefine`, `delete`), migration/snapshot recovery.
  - Verify all `%n$` placeholders and plural-sensitive messages before translation completion.
  - Build a terminology pass for recurring nouns/verbs (`domain`, `pool`, `volume`, `node device`, `suspend/resume`, `managed save`) to reduce drift across adjacent chunks.

### Chunk 3: `chunk-6fa8f8749fed-00003-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/po/zh_TW.po` (bytes 524288–786432)

### Purpose
This chunk is a GNU gettext PO segment for Libvirt Traditional Chinese (`zh_TW`) localization. It maps English `msgid` strings (runtime errors, virsh help text, status/event output) to Chinese `msgstr` translations.

### Important Symbols / Configuration
- `msgid` / `msgstr`: Source string and localized output.
- `#, c-format`: Strings include positional format tokens like `%1$s`, `%2$d`; translation must preserve placeholders and type semantics.
- `#, fuzzy`: Translation needs review; likely auto-matched and potentially incorrect.
- Many `msgstr ""`: untranslated entries in this range.
- Domain vocabulary in this slice: migration, snapshots, block jobs, network/filter/pool/volume management, QEMU guest agent, security labels, hostdev/hotplug, parser/validation failures.

### Dependencies
- GNU gettext PO toolchain (`xgettext`, `msgfmt`, `msgmerge`) and Libvirt i18n build flow.
- Runtime producers of these strings are Libvirt daemon/drivers and virsh command handlers.
- Heavy coupling to upstream source messages: placeholder order/count must match emitting C code.

### Integration Role
This file is the localization boundary between Libvirt internals and end-user diagnostics/CLI UX. It directly affects:
- virsh command help/feedback readability for zh_TW users.
- Troubleshooting quality for virtualization/storage/network failures.
- Correct rendering of dynamic values in error/event messages.

### Risks
- Untranslated/fuzzy entries degrade usability and supportability.
- Placeholder mismatch in `c-format` strings can cause malformed output or runtime format issues.
- Inconsistent terminology across large error families (domain/network/pool/snapshot) can confuse operators.
- Security/ops-sensitive messages (TLS, secrets, auth, migration safety) require precise translation to avoid operator mistakes.

### Study Notes
- Prioritize reviewing `fuzzy` + empty `msgstr` entries for high-frequency paths: migration, snapshots, network, storage pool/vol, guest agent.
- Validate format placeholders with `msgfmt --check-format`.
- Build a terminology glossary (domain vs VM, pool/volume, live/offline migration, managed save, checkpoint/snapshot) before bulk translation passes.
- Keep translations concise and action-oriented for operational errors.

### Chunk 4: `chunk-6fa8f8749fed-00004-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/po/zh_TW.po` (bytes `786432-850997`)

### Purpose
This chunk is part of libvirt’s Traditional Chinese gettext catalog, mainly covering high-volume diagnostics/help text for:
- capability/validation failures (`unknown ...`, `unsupported ...`)
- virtualization/device domains (vCPU, virtio, vhost, VLAN, VNC, storage, migration, watchdog, Xen/VZ/QEMU paths)
- virsh-style command/help phrases (`usage`, `wait`, `which ...`, `where ...`)

### Important symbols and configuration patterns
- `msgid` = source English string; `msgstr` = zh_TW translation.
- Many entries are `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$zu`; order and type must be preserved exactly.
- Many entries marked `#, fuzzy` indicate uncertain/stale translations.
- Numerous untranslated entries have empty `msgstr ""`.
- Obsolete historical strings are present under `#~ msgid`/`#~ msgstr` (kept by gettext history, not active runtime output).

### Dependencies
- GNU gettext toolchain (`po`/`pot`/`mo`, `msgfmt`, merge/update flow).
- Upstream libvirt source modules that emit these exact `msgid`s (drivers and CLI layers such as QEMU/Xen/VZ/network/storage handling).

### Integration role
- At build/release/runtime, this PO contributes localized UI/CLI/error text for zh_TW users.
- The content bridges low-level backend validation logic and user-facing diagnostics; quality here directly affects debuggability in localized environments.

### Risks observed in this chunk
- Semantic mistranslations in some fuzzy lines (example pattern: non-OS errors translated as “unknown OS type”).
- Large untranslated surface (`msgstr ""`) causes fallback to English and inconsistent UX.
- Placeholder integrity risk: mistracking `%1$s`/`%1$d`/`%1$zu` can produce malformed output or format-check failures.
- Stale fuzzy/obsolete content can hide regressions when source messages evolve.

### Study notes
- Prioritize review of:
1. `unknown/unsupported` families (most frequent operational errors).
2. `vCPU/virtio/vhost/migration/storage` strings (high-impact troubleshooting paths).
3. All `fuzzy` and empty `msgstr` entries.
- Validate with format checks (`msgfmt --check-format`) and consistency sweeps for placeholder types/order.
- Treat `#~` entries as historical reference only; focus translation effort on active non-obsolete `msgid`s.
