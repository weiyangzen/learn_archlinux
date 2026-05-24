# Research: sources/virtualization-containers/libvirt/po/ko.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/ko.po`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00006-of-00007_research.md` |
| 7 | 1572864-1585227 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/ko.po/chunk-e4e39628a751-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e4e39628a751-00001-of-00007`

## `sources/virtualization-containers/libvirt/po/ko.po` (Chunk `00001/00007`)

- **Purpose**: Korean gettext catalog for libvirt user-facing text (`msgid`/`msgstr`), covering CLI help, daemon usage, runtime errors, and subsystem diagnostics (domain/network/storage/device/migration/QEMU).
- **Important symbols/configuration**:
  - PO header metadata is present and current for this file revision (`POT-Creation-Date: 2026-01-09`, `PO-Revision-Date: 2026-03-17`, `X-Generator: Weblate 5.16.2`).
  - Locale rule: `Plural-Forms: nplurals=1; plural=0;` (Korean single plural form).
  - Heavy use of `c-format` placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.) and escaped layout (`\n`, tabs), which must remain structurally exact.
  - Includes hardcoded path/help strings for libvirt tools/daemons (e.g., `virtlockd`, `virtlogd`, XDG paths).
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, `msgmerge`) and libvirt i18n extraction flow.
  - Runtime locale handling via system libc/env (`LANG`, `LC_MESSAGES`).
  - Upstream translation workflow (Weblate/Fedora translation platform references in header).
- **Integration role**:
  - Compiled into MO/GMO and loaded by libvirt binaries so Korean users get localized output for `virsh`/admin CLIs and daemon error paths.
  - Acts as a cross-cutting UX layer for many drivers/subsystems without changing backend logic.
- **Risks observed in this chunk**:
  - Placeholder/order mismatch risk in formatted strings can cause runtime formatting failures or incorrect messages.
  - Quality drift/inconsistency: mixed untranslated English segments and terminology inconsistencies appear in sample entries.
  - Likely typo/accuracy issues in some translations (example patterns: command/path typos, inconsistent product terms like `rbd`/`rdb`) that can mislead operators.
- **Study notes**:
  - Validate with strict format checks (`msgfmt --check-format`) before release.
  - Prioritize review of high-impact strings: migration, storage, authentication, and daemon startup errors.
  - In later chunks, compare repeated technical nouns (domain/checkpoint/snapshot/bridge/controller) for glossary consistency.

### Chunk 2: `chunk-e4e39628a751-00002-of-00007`

### `sources/virtualization-containers/libvirt/po/ko.po` (chunk `chunk-e4e39628a751-00002-of-00007`)

- **Purpose**
  - Korean localization catalog segment for libvirt/virsh runtime and CLI strings.
  - This chunk is heavily focused on operational failures, validation errors, capability constraints, authorization text, and command help/descriptions.

- **Important symbols / configuration patterns**
  - PO primitives: `msgid` (source English) and `msgstr` (Korean translation).
  - Format markers: `#, c-format` and `#, sh-format` indicate strict placeholder compatibility is required.
  - Placeholder conventions in this chunk: `%1$s`, `%1$d`, `%1$llu`, `%2$s`, etc.; ordering is positional and must be preserved exactly.
  - XML/CLI literal content appears in messages (`<ip>`, `<forward>`, `--option`, paths, URI examples), so escaping and punctuation fidelity matter.

- **Dependencies**
  - GNU gettext toolchain and runtime message lookup.
  - Libvirt subsystems that emit these IDs (QEMU/Xen/LXC/storage/network/security/auth/migration paths).
  - Virsh command framework for help/usage/authorization strings.

- **Integration role**
  - Acts as the Korean user-facing layer for many codepaths: daemon errors, hypervisor driver diagnostics, policy/ACL denials, and virsh command output.
  - Supports consistency across operational workflows (domain/network/storage lifecycle, migration, snapshots, security, device attach/detach).

- **Risks observed in this chunk**
  - High risk of format-string breakage if placeholders are changed, dropped, or reordered incorrectly.
  - Semantic inversion risk in negative/error text (example pattern present: an English failure message can be mistranslated with opposite outcome).
  - Terminology drift/inconsistency (`domain/guest`, `interface`, `snapshot`, `network port`) can reduce operator clarity.
  - Technical typo/noise risk in long catalogs (mixed wording, mistranscribed terms, awkward translations) affecting troubleshooting quality.

- **Study notes**
  - Validate with `msgfmt --check --check-format` to catch placeholder/format issues.
  - Spot-check high-impact strings: destructive actions (`destroy`, `undefine`, `remove`, `reset`), migration, auth/TLS, and policy authorization messages.
  - Cross-verify suspect entries against nearby English `msgid` intent, especially “Failed/Invalid/Missing/Only/No …” families.
  - For source tracing, map a `msgid` back to emitting code in libvirt/virsh to confirm runtime context before revising translation wording.

### Chunk 3: `chunk-e4e39628a751-00003-of-00007`

## `sources/virtualization-containers/libvirt/po/ko.po` (CHUNK `e4e39628a751-00003-of-00007`)

### Purpose
This chunk is Korean (`ko`) localization data for libvirt user-facing text, mostly runtime errors, validation failures, and virsh/virt-admin command help strings. It covers a large middle slice of operational diagnostics rather than UI labels.

### Important symbols/configuration
- `msgid` / `msgstr` pairs map original English strings to Korean translations.
- Format-sensitive entries are marked with `#, c-format` and `#, sh-format`.
- Positional placeholders are heavily used: `%1$s`, `%2$d`, `%1$llu`, etc.
- Shell-style variables appear in some messages: `$name`, `$uri`, `$program_name`.
- Many strings encode exact CLI/API semantics, e.g. `--postcopy`, `--storage`, `--remove-all-storage`, `VIR_DOMAIN_AFFECT_LIVE`.

### Dependency signals
- Depends on GNU gettext-style i18n flow (message extraction, merge, compile).
- Bound to libvirt/QEMU/Xen/bhyve/vbox/vz codepaths that emit these exact `msgid`s.
- Translation correctness depends on strict placeholder/token preservation for C and shell formatters.

### Integration role
- Used across libvirt daemon + CLI surfaces for:
  - Migration compatibility and source/target mismatch reporting.
  - Device/model/driver support errors (CPU, disk, USB, TPM, IOMMU, VFIO, network, storage).
  - TLS/certificate and authorization/policy messaging.
  - Snapshot/checkpoint, stream I/O, and filesystem operations.
  - Command usage/help output and admin operational feedback.
- This is high-impact for debugging and operator incident response in Korean environments.

### Risks observed in this chunk
- Placeholder integrity risk: many complex positional formats; any mismatch can break runtime formatting.
- Terminology consistency risk: mixed translations for technical terms (e.g., source/target, snapshot/checkpoint, controller/device).
- Quality risk from awkward or likely mistranslated phrases/typos in some entries (can confuse operators).
- Literal-token risk: XML fragments, option names, protocol strings, and quoted code-like tokens must remain unchanged.
- Chunk caveat: leading garbled bytes (`��"`) appear at chunk boundary; likely chunk-split artifact, but verify file encoding integrity.

### Study notes
- Prioritize validation with format checks (`msgfmt --check-format`) before shipping localization updates.
- Audit high-frequency error families first: `Target ... does not match source`, `Unable to ...`, `Unsupported ...`, `Unknown ...`.
- Compare Korean entries against current English source for drift, especially around newer features (`post-copy`, `passt`, vfio, TPM, memory backing).
- Track consistency glossary for core terms (`domain`, `snapshot`, `checkpoint`, `source/target`, `pool/volume`, `authorization`).

### Chunk 4: `chunk-e4e39628a751-00004-of-00007`

## `sources/virtualization-containers/libvirt/po/ko.po` (chunk `00004/00007`)

### Purpose
Korean localization catalog for libvirt/virsh user-facing text. This chunk is heavily focused on operational errors, validation failures, and CLI help strings across VM lifecycle, storage, networking, migration, snapshots, and device hotplug.

### Important symbols / configuration in this chunk
- `msgid` / `msgstr`: source English string mapped to Korean translation.
- `#, c-format`: format-sensitive entries requiring exact placeholder preservation.
- Positional format tokens are common: `%1$s`, `%2$d`, `%1$llu`, etc.
- Content categories visible in this chunk:
  - Error families: `cannot ...`, `could not ...`, `failed to ...`, `invalid ...`.
  - Capability/unsupported constraints (QEMU/libxenlight/vhostuser/etc.).
  - Virsh command descriptions/options (`list ...`, `create ...`, `get/set ...`, migration/snapshot flags).
  - Event message templates (`event '...' for domain ...`).

### Dependencies
- GNU gettext PO tooling and runtime message lookup.
- Source code that emits these exact `msgid` keys.
- printf-style formatting correctness in libvirt C codepaths (because of `c-format` entries).

### Integration role
- Used by libvirt/virsh at runtime to present Korean diagnostics and help text.
- Supports operator workflows by localizing both:
  - low-level failure reasons (e.g., migration/snapshot/device errors),
  - command UX text (usage/help/options).

### Risks observed in this chunk
- **Placeholder integrity risk**: any mismatch/reordering in `%...` tokens can break runtime formatting.
- **Terminology inconsistency**: mixed translations for key terms (e.g., snapshot/checkpoint/domain state wording) may reduce clarity.
- **Quality drift/typos**: some strings show awkward phrasing or probable typos transliterated from upstream terms.
- **Partial-chunk boundary**: chunk ends mid-entry (`"lower boundary for wor...`), so validation must run on full file.

### Study notes
- Prioritize automated checks: `msgfmt --check --check-format` on full `ko.po`.
- Review consistency for repeated technical nouns: snapshot/checkpoint, domain, iothread, hotplug, migration.
- For high-impact entries (errors/events), verify Korean text preserves operational meaning, not just literal wording.

### Chunk 5: `chunk-e4e39628a751-00005-of-00007`

### `sources/virtualization-containers/libvirt/po/ko.po` (chunk `e4e39628a751-00005-of-00007`)

- **Purpose**
  - Korean localization entries (`msgid` → `msgstr`) for libvirt/virsh/libvirtd messages.
  - This chunk is heavily focused on runtime diagnostics and CLI text in the `m`–`u` range (e.g., `malformed`, `missing`, `migration`, `network`, `snapshot`, `storage`, `unable to...`, `unexpected...`).

- **Important symbols/configuration seen**
  - Gettext structure: `msgid`, `msgstr`, and `#, c-format`.
  - Positional format placeholders that must be preserved: `%1$s`, `%2$d`, `%1$llu`, etc.
  - API/constant-like tokens embedded in messages: `REMOTE_*` limits, `VIR_MIGRATE_POSTCOPY`, QMP/QAPI query names, XML paths (`/domain/os/type/@machine`, `<forward>`, `<nat>`, etc.).
  - Driver/protocol/config vocabulary: QEMU, LXC, Xen, VZ, NBD, TLS, iSCSI, virtiofs, SEV/SGX, nwfilter, storage pools/volumes.

- **Dependencies**
  - Depends on gettext/i18n extraction and runtime lookup.
  - Depends on exact coupling to source-code error/help strings from multiple libvirt subsystems (driver backends, migration, networking, storage, security, virsh command layer).

- **Integration role**
  - Provides user-visible Korean text for failures, constraints, and command help.
  - Used across daemon and CLI flows where the original English `msgid` is emitted and translated at runtime.

- **Risks in this chunk**
  - **Placeholder correctness risk:** any mismatch in `c-format` tokens can break formatting or produce wrong output.
  - **Terminology consistency risk:** mixed transliterations/word choices across similar concepts may reduce operator clarity.
  - **Troubleshooting fidelity risk:** awkward/incorrect translations in low-level errors can hinder debugging.
  - **Chunk-boundary risk:** chunk starts/ends mid-entry (`"ker thread pool"`, trailing `"une"`), so review must include adjacent chunks for complete message integrity.

- **Study notes**
  - Prioritize QA on:
    1. `c-format` placeholder parity (`msgid` vs `msgstr`).
    2. Critical operational domains: migration, storage, network, security labels.
    3. Repeated “missing/malformed/unable” families for consistent Korean style and technical precision.
  - Cross-check suspicious wording around advanced features (SEV/SGX, post-copy migration, QMP query errors) where precision matters most.

### Chunk 6: `chunk-e4e39628a751-00006-of-00007`

## `sources/virtualization-containers/libvirt/po/ko.po` (chunk `00006/00007`)

- **Purpose**: Korean localization catalog for libvirt user-facing text, especially error/validation messages and `virsh` command help. This chunk is heavily focused on `"unexpected"`, `"unknown"`, and `"unsupported"` paths plus virtualization feature constraints.
- **Important symbols/configuration**:
  - `msgid` / `msgstr`: source English string to Korean translation mapping.
  - `#, c-format`: indicates printf-style formatting; many entries use positional placeholders like `%1$s`, `%2$d`, `%1$zu`.
  - `#~` and `#, fuzzy`: obsolete or fuzzy translations retained for history/merge workflow.
- **Dependencies**:
  - GNU gettext tooling (`msgfmt`, `msgmerge`, PO workflow).
  - Upstream libvirt message keys in C source.
  - Runtime locale selection (`ko`) in libvirt/virsh execution environment.
- **Integration role**:
  - Converts low-level subsystem failures (QEMU, vCPU hotplug, virtio/vhost, storage/network/firewall, migration, XML/schema validation) into Korean diagnostics.
  - Affects operator/debug usability directly when libvirt surfaces these messages in CLI/log contexts.
- **Risks in this chunk**:
  - **Format-placeholder safety**: positional specifiers must match exactly; any mismatch can break output or crash formatting paths.
  - **Terminology consistency**: mixed transliteration/English technical terms may reduce clarity for operators.
  - **Staleness/noise**: large obsolete `#~` blocks increase maintenance burden and make review harder.
  - **Partial-view caveat**: chunk starts/ends mid-entry, so neighboring context and some entry completeness are not visible here.
- **Study notes**:
  - This region is useful for mapping libvirt’s validation taxonomy: address/device-type checks, capability gating by hypervisor/QEMU binary, and strict argument/schema checks.
  - Good target for QA: run `msgfmt --check-format` and review high-frequency operational strings (migration, vCPU, virtio/vhost, storage/network) for translation precision.

### Chunk 7: `chunk-e4e39628a751-00007-of-00007`

### File: [sources/virtualization-containers/libvirt/po/ko.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/ko.po)

**Purpose**
- Korean localization catalog for libvirt-facing strings, especially errors and capability messages.
- This chunk is dominated by `#~` obsolete entries and many `#, fuzzy` flags, indicating historical translations retained for reference but not currently active.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string and Korean translation pairs.
- `#, fuzzy`: translation marked uncertain/outdated by gettext workflow.
- `#~`: obsolete message entries (removed from active template).
- Format placeholders (`%s`, `%d`, `%lu`, `%x`, `%c`) appear frequently; correctness must track source exactly.
- Domain language in this chunk covers graphics (`qxl`, `vnc`, `spice`), migration checks, SCSI hostdev validation, DBus/HAL plumbing, sanlock, TPM limits, and XML attribute validation.

**Dependencies**
- GNU gettext PO semantics/tools (extraction, merge, compile pipeline).
- Upstream libvirt message IDs from multiple drivers/subsystems (not just one backend), visible via mixed terminology (QEMU, DBus, HAL, network, storage, migration).

**Integration role**
- Provides operator-visible Korean diagnostics for runtime/libvirt CLI/API paths.
- Obsolete/fuzzy entries act as translator memory during template updates, helping future re-translation when similar strings reappear.

**Risks**
- Placeholder drift risk (`%` specifiers) if translations are reused incorrectly.
- Fuzzy/obsolete heavy tail suggests potential lag versus current source messages.
- Some strings are security/compatibility relevant (auth support, migration mismatches); weak translation quality can mislead troubleshooting.
- Presence of legacy tech references (e.g., HAL) in obsolete entries can confuse maintainers if mistaken for active behavior.

**Study notes**
- Treat this chunk as translation-maintenance metadata, not authoritative active behavior.
- For behavioral research, cross-check whether corresponding `msgid` still exists in current POT/templates.
- Prioritize review of active (non-`#~`) entries with format specifiers and high-impact failure messages first.
