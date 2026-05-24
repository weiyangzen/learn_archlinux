# Research: sources/virtualization-containers/libvirt/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/zh_CN.po`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_CN.po/chunk-0a89f379d0bf-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_CN.po/chunk-0a89f379d0bf-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_CN.po/chunk-0a89f379d0bf-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_CN.po/chunk-0a89f379d0bf-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_CN.po/chunk-0a89f379d0bf-00005-of-00006_research.md` |
| 6 | 1310720-1342786 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_CN.po/chunk-0a89f379d0bf-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0a89f379d0bf-00001-of-00006`

## Chunk Notes: `sources/virtualization-containers/libvirt/po/zh_CN.po` (bytes 0–262144)

### Purpose
- Chinese (`zh_CN`) localization catalog for libvirt user-facing text.
- Maps English `msgid` strings to Simplified Chinese `msgstr` for CLI help, errors, status, and daemon/runtime messages.
- This chunk is an early-to-mid alphabetical slice (A–F-ish), not the whole file.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-03-15`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Weblate 5.16.2`
- Core PO constructs used heavily:
  - `msgid` / `msgstr`
  - flags: `c-format`, `sh-format`, `fuzzy`
- Format placeholders are positional and must stay intact:
  - `%1$s`, `%2$d`, `%1$llu`, etc.
- Many strings embed command/options/XML literals that must remain syntactically stable:
  - `--option`, `<domain>`, `<virtualport>`, path literals, protocol names.

### Dependencies
- GNU gettext toolchain (`.po` consumed from `.pot`, compiled to `.mo` or equivalent runtime catalog).
- libvirt source code `gettext()` callsites using format-checked strings (`c-format`).
- Weblate/translation workflow for updates and reviewer state (`fuzzy` markers).

### Integration Role
- Feeds localized output across libvirt components:
  - `virsh`, `virt-admin`, daemon/service help (`virtlogd`, `virtlockd`, etc.).
  - Runtime diagnostics for domains, storage, network, migration, security, and auth.
- Broad subsystem coverage in this chunk indicates centralized i18n surface shared by many modules.

### Risks / Quality Findings in This Chunk
- Placeholder safety risk:
  - Any mismatch in `%N$...` placeholders can cause runtime formatting errors or wrong variable substitution.
- `fuzzy` entries exist:
  - Indicates potentially stale/unverified translations.
- Semantic inconsistencies visible in sampled lines:
  - Some translations appear copied from wrong daemon context (e.g., `virtlogd` default-path/help text translated as `virtlockd` paths).
  - Minor option/text glitches (example: `'-wipe-storage'` vs `'--wipe-storage'`).
  - Mixed untranslated English in some Chinese strings.
- UX/ops risk:
  - Incorrect help or path text can mislead troubleshooting and command usage.

### Study Notes
- Treat this file as “interface contract text,” not just documentation.
- Prioritize QA checks on:
  - `c-format` placeholder parity.
  - Option/token integrity (`--flags`, XML element names, file paths).
  - `fuzzy` entries and daemon-specific path/help correctness.
- Since this is a partial chunk, final conclusions on overall catalog health require scanning remaining chunks for repeated patterns.

### Chunk 2: `chunk-0a89f379d0bf-00002-of-00006`

### CHUNK Notes — `sources/virtualization-containers/libvirt/po/zh_CN.po` (chunk-0a89f379d0bf-00002-of-00006)

**Purpose**
- This chunk is a Simplified Chinese gettext catalog segment for libvirt/virsh messages.
- It localizes user-facing CLI text and daemon diagnostics, especially validation failures, capability checks, and operational status.

**Important symbols/configuration**
- Gettext structures: `msgid` (source English), `msgstr` (zh_CN translation).
- Format-sensitive flags appear frequently: `#, c-format`, `#, sh-format`, `#, fuzzy`.
- Placeholder-heavy strings use positional specifiers like `%1$s`, `%2$u`, `%1$zu`; these must stay structurally aligned.
- Some strings include explicit newlines (`\n`) and command options (`--live`, `--set`, `--tree`, URI schemes like `qemu:///embed`, `secret:///embed`), which are part of UX/CLI semantics.
- Observed untranslated entries (`msgstr ""`) and fuzzy entries indicate incomplete or unreviewed localization in this chunk.

**Dependencies and referenced subsystems (as exposed by strings)**
- Hypervisors/drivers: QEMU/KVM, Xen, bhyve, vbox, vz, cloud-hypervisor.
- Security/auth: TLS/x509, SASL, polkit, SELinux/AppArmor, secure boot, TPM/SEV/TDX.
- Virtualization resources: domains, snapshots/checkpoints, storage pools/volumes, networks/filters/ports, node devices.
- Linux/kernel features: cgroups, namespaces, IOMMU, NUMA, VFIO, SR-IOV, PCI/USB/SCSI/NVMe.
- External/runtime tools implied: dnsmasq, ovs-vsctl, dmidecode, guest agent, monitor protocols.

**Integration role**
- Provides the zh_CN layer for libvirt’s runtime error reporting, permission denials, and command feedback.
- Supports both interactive virsh command help/output and backend failure surfaces (migration compatibility, device constraints, parser errors).
- Large “Invalid/Missing/No/Too many/Target vs Source mismatch” families suggest this file is central to troubleshooting UX in Chinese locales.

**Risks**
- `fuzzy` entries may ship with stale/approximate translations.
- Placeholder-order mismatch risk is high in `c-format` strings; breakage can produce runtime formatting errors or misleading messages.
- Quality inconsistencies are visible (terminology drift, awkward phrasing, likely mistranslations, mixed untranslated terms like `client/server`).
- Empty `msgstr` entries mean fallback to English, causing mixed-language UX.

**Study notes**
- Prioritize QA on:
  - `c-format`/`sh-format` placeholder parity and ordering.
  - `fuzzy` and empty `msgstr` entries.
  - Migration and capability messages (`Target ... does not match source ...`, `not supported with this QEMU binary`) because they are high-impact for operator debugging.
- Cross-check this chunk against the corresponding POT/English source to resolve mistranslations and keep command-option wording exact.

### Chunk 3: `chunk-0a89f379d0bf-00003-of-00006`

### CHUNK: `sources/virtualization-containers/libvirt/po/zh_CN.po` (bytes 524288–786432)

**Purpose**
- This chunk is part of libvirt’s Simplified Chinese gettext catalog (`zh_CN.po`), mapping English `msgid` runtime/CLI strings to Chinese `msgstr`.
- It covers a large error/help/status vocabulary (notably many `Unable to...`, `Unknown...`, `Unsupported...`, `cannot...`, event/log/command texts).

**Important symbols / configuration**
- PO mechanics present:
  - `msgid` / `msgstr` pairs
  - format flags: `#, c-format`, `#, sh-format`, and some `#, fuzzy`
  - positional placeholders like `%1$s`, `%2$d`, `%1$llu` that must be preserved exactly.
- This section includes:
  - daemon/socket/network/storage/VM lifecycle errors
  - virsh/virt-admin usage/help text blocks
  - event output templates (`event '...' for domain ...`)
  - capability/feature compatibility and migration constraints.

**Dependencies**
- Depends on gettext/i18n pipeline and exact source string matching.
- Depends on libvirt source emitting unchanged `msgid`s; if source strings change, translations can go stale/unmatched.
- Correct runtime formatting depends on placeholder count/order/type consistency between `msgid` and `msgstr`.

**Integration role**
- User-facing surface for Chinese localization across:
  - command-line tools (`virsh`, `virt-admin`)
  - daemon/service diagnostics
  - hypervisor/backend-specific validation errors.
- Directly affects operability for Chinese-speaking admins during troubleshooting and automation parsing of human-readable output.

**Risks**
- Translation quality inconsistency is visible (awkward phrasing/terminology drift, occasional likely mistranslations).
- Placeholder integrity risk: any mismatch can cause malformed output or runtime formatting issues.
- `fuzzy` entries indicate potentially outdated/uncertain translations.
- Long help text and multi-line messages are high-risk for subtle formatting regressions.

**Study notes**
- Prioritize QA on:
  - all `c-format`/`sh-format` entries (placeholder type/order parity)
  - `fuzzy` entries
  - critical operational paths (migration, storage, auth/TLS, networking).
- Build a terminology consistency pass for repeated terms (`domain`, `snapshot`, `pool`, `bridge`, `throttle`, `checkpoint`).
- Consider automated checks (`msgfmt --check-format`) plus targeted runtime spot checks for high-frequency errors/events.

### Chunk 4: `chunk-0a89f379d0bf-00004-of-00006`

## `sources/virtualization-containers/libvirt/po/zh_CN.po` (chunk `00004/00006`)

**Purpose**
- This is a GNU gettext PO localization segment for Simplified Chinese (`zh_CN`) in libvirt.
- The chunk is dominated by runtime/CLI diagnostics and help text (`failed to...`, `invalid...`, `missing...`, `no...`, migration/network/storage/domain operations).

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string mapped to Chinese translation.
- Flags:
  - `#, c-format`: string uses printf-style placeholders and must preserve argument semantics/order.
  - `#, fuzzy`: translation is provisional and needs review.
- Placeholder style is positional (`%1$s`, `%2$d`, `%1$llu`), important for reordered translation grammar.
- Appears lexicographically ordered by English keys in this span (`f` through `s...`), useful for lookup/maintenance.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt`) and runtime i18n loading.
- Strong coupling to libvirt source error/report strings across subsystems (QEMU driver, migration, storage pools/volumes, network, hostdev, guest agent, security labels, cgroups, etc.).
- C format compatibility requirements between source and translation.

**Integration role**
- Provides user-facing localized output for `libvirtd`/`virsh` and related APIs when locale is `zh_CN`.
- Acts as a cross-cutting UX layer over many modules, not business logic itself.

**Risks**
- Format-string mismatch risk (wrong type/count/order of `%...`) can break message rendering or crash paths.
- Terminology drift/inconsistency across near-duplicate strings (`RBD`/`RBF` typo-like inconsistencies appear in this chunk).
- `fuzzy` entries may be outdated/incorrect.
- Translation quality impacts operator decisions in high-risk ops (migration, snapshot, storage deletion).
- Chunk start shows broken boundary bytes (`��...`), so encoding/extraction integrity should be validated in full-file context.

**Study notes**
- Useful to classify failures by prefix families:
  - `failed to...` = operation/runtime failure paths
  - `invalid...` / `malformed...` = validation/parsing boundaries
  - `missing...` / `no...` = required metadata/config discovery failures
- Good index terms for subsystem tracing: `migration`, `RBD/RADOS`, `QEMU capabilities`, `hostdev`, `iothread`, `nwfilter`, `TPM`, `SEV/SGX`, `virtiofs`, `NBD`.

### Chunk 5: `chunk-0a89f379d0bf-00005-of-00006`

## CHUNK Notes — `sources/virtualization-containers/libvirt/po/zh_CN.po` (bytes `1048576-1310720`)

### Purpose
This chunk is part of libvirt’s Simplified Chinese gettext catalog, mapping English `msgid` diagnostics/help text to `msgstr` translations for CLI, daemon logs, and API-facing error messages.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source string and Chinese translation.
- `#, c-format`: formatted strings with positional placeholders like `%1$s`, `%2$d`; ordering must be preserved.
- `#, fuzzy`: translation marked uncertain/outdated and needs review.
- `#~ msgid` / `#~ msgstr`: obsolete/removed historical entries kept for translator context.
- High density of capability/validation wording: `unsupported`, `unknown`, `unexpected`, range checks, feature gates.

### What This Chunk Covers (functional themes)
- VM lifecycle/actions: shutdown/suspend/start/snapshot/checkpoint.
- Storage and snapshot constraints: pool/volume state, external/internal snapshot limits, backing store checks.
- Migration constraints: tunnel/TLS/post-copy/zero-copy flags and protocol compatibility.
- Device/model compatibility: virtio/vhost/vsock/vTPM/vDPA/video/vCPU hotplug rules.
- Security/policy errors: SELinux/AppArmor/security context operations.
- Networking and protocol errors: transport modes, URI parsing, DNS/DHCP/network update constraints.
- Extensive “unknown/unsupported” taxonomies for parser and capability failures.

### Dependencies
- Runtime localization stack (gettext/libintl).
- Upstream libvirt subsystems that emit these exact `msgid`s (QEMU/Xen/storage/network/security drivers, virsh command layer).
- Translator workflow/tooling (`msgmerge`, PO editors) for fuzzy/obsolete maintenance.

### Integration Role
This file is a user-facing reliability layer: it does not change behavior, but determines operator comprehension of failures, feature limits, and remediation hints across libvirt tools/services.

### Risks Observed in This Chunk
- Placeholder integrity risk in `c-format` lines (wrong placeholder order/type can break output).
- Many `fuzzy` entries imply potentially stale or inaccurate translations.
- Terminology inconsistency (e.g., mixed translations for “domain”, “pool”, “snapshot”, “controller”) can confuse troubleshooting.
- Obsolete `#~` entries are large; if not curated, they increase maintenance noise and review burden.
- Some translations read awkward or semantically shifted, which can reduce clarity for critical error paths.

### Study Notes
- Prioritize audit of `fuzzy` + `c-format` entries first (highest correctness impact).
- Build a term glossary for repeated core nouns (domain/pool/volume/checkpoint/migration).
- Compare high-frequency failure strings with current upstream English to catch drift.
- Run automated PO format checks (`msgfmt --check-format`) before release/localization sync.

### Chunk 6: `chunk-0a89f379d0bf-00006-of-00006`

## CHUNK Notes: [sources/virtualization-containers/libvirt/po/zh_CN.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/zh_CN.po)

**Purpose**
- This chunk is a Chinese (`zh_CN`) gettext catalog segment for libvirt/virsh runtime messages, mostly error/report strings across VM lifecycle, disk/network parsing, migration, QEMU, DBus/HAL, and device configuration paths.

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string to translated Chinese string mapping.
- `#~`: obsolete/deprecated entries kept in PO history (not active in final MO output).
- `#, fuzzy`: translation marked uncertain/outdated and requiring review.
- `%s`, `%d`, `%llu`, etc.: format placeholders that must stay semantically aligned with source.
- Many strings are validation/enforcement text (`unknown ...`, `missing ...`, `invalid ...`, `not supported ...`), indicating parser/config guardrails.

**Dependencies**
- GNU gettext toolchain (`xgettext`/`msgmerge`/`msgfmt`) and libvirt i18n build flow.
- Upstream libvirt source message keys: translation correctness depends on exact `msgid` continuity.

**Integration role**
- Feeds localized CLI/daemon diagnostics for Chinese users, especially in virsh operations (domain start/shutdown/save/restore), XML parsing, migration checks, and backend capability errors.
- Even obsolete/fuzzy entries reflect historical message evolution and help translators sync with upstream changes.

**Risks**
- High volume of `#~` and `fuzzy` entries suggests drift; untranslated or stale messages may fall back to English.
- Potential placeholder/order mismatches can break runtime formatting or produce misleading diagnostics.
- Some translations appear semantically off or typo-prone, which can reduce troubleshooting clarity for operators.

**Study notes**
- Treat this chunk as localization maintenance data, not feature logic.
- For quality review, prioritize:
  1. Active (non-`#~`) entries with `fuzzy`.
  2. Placeholder parity checks between `msgid` and `msgstr`.
  3. Critical operational domains: migration, storage chain/backing files, QEMU capabilities, networking/bridge, security/auth.
