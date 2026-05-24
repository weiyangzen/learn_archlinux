# Research: sources/virtualization-containers/libvirt/po/pt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/pt.po`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/pt.po/chunk-d934a1b46e0f-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/pt.po/chunk-d934a1b46e0f-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/pt.po/chunk-d934a1b46e0f-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/pt.po/chunk-d934a1b46e0f-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/pt.po/chunk-d934a1b46e0f-00005-of-00006_research.md` |
| 6 | 1310720-1353432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/pt.po/chunk-d934a1b46e0f-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d934a1b46e0f-00001-of-00006`

## `sources/virtualization-containers/libvirt/po/pt.po` (chunk 1/6)

**Purpose**
- Portuguese (`pt`) gettext catalog for libvirt user-facing text.
- Maps English `msgid` strings to Portuguese `msgstr` for CLI help, daemon logs, validation errors, and runtime diagnostics.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-03-03`
  - `Language: pt`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Weblate 5.16.1`
- Heavy use of `#, c-format` entries with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
- Many strings include literal CLI flags/options (`--help`, `--version`, `--migrate-disks`, etc.) and XML element names (`<virtualport>`, `<snapshot>`, `<cpu>`), which must remain exact.
- Includes default path/help text using env vars (`$XDG_CONFIG_HOME`, `$XDG_RUNTIME_DIR`) and daemon artifacts (`virtlockd`, `virtlogd`).

**Dependencies**
- GNU gettext PO/MO toolchain (`msgfmt`, runtime locale loading).
- libvirt source code uses these exact English `msgid` keys at runtime.
- Translation workflow appears tied to Fedora/Weblate contribution flow.

**Integration role**
- Directly affects Portuguese localization quality across:
  - `virsh`/admin command help
  - hypervisor and device validation errors
  - migration, storage, network, security/auth messages
- Critical for operator troubleshooting: errors must preserve technical semantics and placeholders.

**Risks observed in this chunk**
- Placeholder integrity risk (`%...` types/order) can cause formatting/runtime failures if mismatched.
- Terminology consistency risk across a very large catalog (e.g., “pool”, “checkpoint”, “snapshot”, “daemon”).
- Some entries show possible typo/quality issues in translations; can reduce clarity in high-severity errors.
- Security-sensitive prompts (SSH host key verification, auth/cert errors) must stay precise to avoid unsafe operator action.

**Study notes**
- Validate with format checks (`msgfmt --check-format`) and placeholder parity audits.
- Prioritize review of:
  - security/auth/TLS/SSH messages
  - migration/storage/network failure paths
  - command help blocks where spacing/flags must stay exact.
- Since this is chunk 1/6, defer completeness judgments until remaining chunks are reviewed (consistency and duplicate-term checks across full file).

### Chunk 2: `chunk-d934a1b46e0f-00002-of-00006`

### [sources/virtualization-containers/libvirt/po/pt.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/pt.po) — chunk `d934a1b46e0f-00002-of-00006`

**Purpose**
- Portuguese (`pt`) gettext catalog entries for libvirt/virsh messages.
- This chunk is heavily focused on runtime failures, validation errors, capability checks, and CLI help/status strings.

**Important symbols / configuration**
- Core PO structure: `msgid` (source English) → `msgstr` (Portuguese translation).
- Format-sensitive flags are frequent:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$zu`.
  - `#, sh-format` for shell-substitution strings like `$uri`, `$name`.
- Message families visible in this chunk:
  - `Failed to ...` operational errors (I/O, network, storage, migration, domain lifecycle).
  - `Invalid ...`, `Missing ...`, `Malformed ...` input/config parsing errors.
  - Capability/compatibility constraints (`Only ... supported`, `not supported by this QEMU binary`, auth-required strings).
  - Virsh command descriptions (`Get...`, `List...`, `Start...`, `Save...`, etc.).

**Dependencies**
- Depends on libvirt source using gettext at runtime.
- Depends on stable placeholder semantics from C/shell format strings.
- Indirectly tied to virsh/libvirt subsystems named in strings (QEMU, Xen/libxenlight, bhyve, SR-IOV, NUMA, TLS, SASL, AppArmor/SELinux, storage/network drivers).

**Integration role**
- Provides localized operator-facing diagnostics and CLI UX for Portuguese users.
- Touches many execution paths: domain lifecycle, migration, CPU compatibility, storage/network management, security/auth, and event/reporting flows.

**Risks**
- High regression risk if placeholder order/type is altered in translation (`%1$s` etc.).
- Terminology inconsistency can confuse operators across commands (e.g., lifecycle verbs, storage/network nouns).
- Some translations appear linguistically uneven/possibly typo-prone; functional risk is low unless format tokens are affected.
- Chunk ends mid-message, so completeness/consistency for trailing entries cannot be validated from this fragment alone.

**Study notes**
- For review passes, prioritize:
  1. Format-token integrity (`c-format`/`sh-format`).
  2. Consistent virtualization vocabulary across repeated command families.
  3. Error severity clarity in `Failed/Invalid/Missing` groups.
- This chunk is a strong map of libvirt’s operational surface area; useful for tracing which subsystems expose user-facing errors.

### Chunk 3: `chunk-d934a1b46e0f-00003-of-00006`

## File: `sources/virtualization-containers/libvirt/po/pt.po` (chunk `d934a1b46e0f-00003-of-00006`)

**Purpose**
- Portuguese (`pt`) gettext catalog for libvirt user-facing text.
- Maps English `msgid` strings to Portuguese `msgstr` for CLI output, daemon errors, validation failures, and help text.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr` pairs are the core translation mapping.
- Format markers like `#, c-format` and `#, sh-format` indicate strict placeholder semantics (`%1$s`, `%1$d`, `%1$llu`, etc.).
- Content clusters in this chunk:
- `Target ... does not match source ...` compatibility/migration validation messages.
- TLS/PKI/certificate diagnostics.
- QEMU capability/unsupported-feature messages.
- Large `Unable to ...` system/runtime failure family.
- CLI help/usage/auth/policy messages.

**Dependencies**
- Depends on gettext tooling/runtime (`xgettext`, `msgfmt`, locale loading in libvirt/virsh/virt-admin).
- Depends on source-code `msgid` stability and exact placeholder ordering.
- Indirectly coupled to many subsystems through shared error strings: migration, storage, networking, security, snapshots, device hotplug, and drivers (QEMU, Xen, VBox, bhyve, vz).

**Integration role**
- This file is a localization layer, not business logic.
- Compiled catalogs are consumed across libvirt daemons and tools so users see translated operational/diagnostic text.
- High operational surface: many strings here appear during failures, capability negotiation, and admin workflows.

**Risks observed in this chunk**
- Placeholder mismatch risk is high in `c-format` strings; any dropped/reordered specifier can break runtime formatting.
- Semantic mistranslation risk is visible in examples from this chunk, which can invert security meaning:
- `msgid`: “must not be accessible to unprivileged users” vs `msgstr` phrased as “must be accessible...”.
- `msgid`: “hasn't got a known issuer” translated as “doesn't have a known problem”.
- Terminology consistency is uneven (`porto`/`porta`, `estatuto`/`estado`, mixed phrasing), which can reduce operator clarity in incidents.

**Study notes**
- Review this chunk with `msgfmt --check-format` first, then human QA for security-sensitive and authorization/TLS strings.
- Prioritize validating translations tied to access control, certificate trust, migration safety, and destructive operations.
- Build a glossary for recurring technical terms (driver, backend, socket, snapshot, checkpoint, throttle, bridge, guest/host) to improve consistency across the full `pt.po`.

### Chunk 4: `chunk-d934a1b46e0f-00004-of-00006`

## File: `sources/virtualization-containers/libvirt/po/pt.po` (chunk `00004/00006`)

### Purpose
This chunk is part of libvirt’s Portuguese gettext catalog, mapping English `msgid` strings to Portuguese `msgstr` translations for CLI help, runtime status, validation errors, and failure diagnostics.

### Important symbols/configuration
- Core PO structure: `msgid` (source) -> `msgstr` (translation).
- Format-sensitive entries marked with `#, c-format`.
- Many positional format placeholders must be preserved exactly:
  - `%1$s`, `%2$s` (strings)
  - `%1$d`, `%2$u` (integers)
  - `%1$llu`, `%1$zu` (size/counters)
- Technical literals that should remain stable in translation:
  - XML/paths/options: `<ip>`, `<vlan>`, `--timeout`, `qemu:property`
  - protocol/tool names: `QEMU`, `RBD`, `iSCSI`, `vhostuser`, `virtio`, `libxenlight`
  - API/flag identifiers: `VIR_DOMAIN_*`, `REMOTE_*`

### Dependencies
- GNU gettext/msgfmt pipeline for build/install of localized message catalogs.
- Tight coupling to libvirt source strings: any upstream `msgid` change invalidates old translations.
- Consumers include `virsh`, libvirt daemons/drivers, and error/reporting paths across virtualization backends.

### Integration role
- Provides localized UX for operations across domains, snapshots, migration, storage, networking, CPU topology/capability checks, hotplug/hot-unplug, and security/auth paths.
- Includes both user guidance (“list”, “create”, “define”, “migrate” options) and low-level error reporting used during troubleshooting.

### Risks
- Placeholder mismatch or reordering errors can break formatting at runtime.
- Translation drift/inconsistency in technical terms (e.g., “snapshot”, “checkpoint”, “pool”, “domain”) can confuse operators.
- Mixed command/code text must stay exact; translating flags/identifiers would be harmful.
- This chunk begins/ends mid-entry, so local review here cannot confirm neighboring entry completeness.

### Study notes
- This segment is heavily skewed toward:
  - `could not...` / `failed to...` operational failures
  - `missing...` / `invalid...` schema-validation messages
  - migration and snapshot edge cases
  - device/disk/interface capability constraints
- For QA focus, prioritize:
  - `c-format` placeholder parity
  - preservation of XML tags, option names, and quoted literals
  - newline-sensitive event strings (several include trailing `\n`).

### Chunk 5: `chunk-d934a1b46e0f-00005-of-00006`

## `sources/virtualization-containers/libvirt/po/pt.po` (chunk `d934a1b46e0f-00005-of-00006`)

### Purpose
Portuguese (`pt`) gettext catalog segment for libvirt/virsh messages. This chunk is dominated by runtime errors, capability/validation failures, and CLI help text (roughly `m`→`v` lexical range).

### Important symbols/configuration in this chunk
- Gettext pair structure: `msgid` (source English key) + `msgstr` (Portuguese translation).
- Heavy `#, c-format` usage with positional placeholders like `%1$s`, `%2$d`, `%1$zu`; ordering and type must stay exact.
- Embedded config/API vocabulary appears directly in messages and must remain literal:
  - XML elements/attrs: `<portgroup>`, `<requested/>`, `<server>`, `qemu:property`, etc.
  - CLI flags/options: `--xml`, `--dest`, `--enable`, `VIR_MIGRATE_*` flags.
  - Protocols/backends/drivers: `nbd`, `spice`, `vhostuser`, `virtiofs`, `vfio`, `selinux`, `apparmor`.
  - Internal constants/IDs: `REMOTE_VCPUINFO_MAX`, many `query-*` QMP command names.

### Dependencies
- GNU gettext/msgfmt pipeline (PO → MO).
- Upstream libvirt code paths that emit these exact `msgid`s.
- QEMU/libvirt feature surfaces referenced by text (migration, storage, network, CPU hotplug, security labels, etc.).

### Integration role
- User-facing localization layer for:
  - `virsh` command help/output.
  - daemon/library error reporting from network/storage/domain/device operations.
- Broad cross-module coverage means this file ties together many subsystems in one translation artifact.

### Risks observed in this chunk
- **Placeholder integrity risk**: any mismatch in `%` specifiers can break formatting at runtime.
- **Terminology/quality drift**: visible inconsistencies/awkward phrasing and probable typos in some `msgstr` entries (e.g., malformed words), which can reduce operator clarity.
- **High churn surface**: many feature-specific strings (QEMU/query/migration flags); upstream message changes can silently desync translations.
- **Chunk-boundary limitation**: partial view only; cannot validate header metadata, plural rules, or global consistency.

### Study notes
- Prioritize automated checks: `msgfmt --check-format` and placeholder diff audits.
- Track recurring domains in this chunk for focused glossary review: migration, network, storage pools/volumes, vCPU/hotplug, security labeling.
- When reviewing changes, treat `msgid` as stable keys and scrutinize only `msgstr` edits plus format specifier parity.

### Chunk 6: `chunk-d934a1b46e0f-00006-of-00006`

### `sources/virtualization-containers/libvirt/po/pt.po` (chunk `...00006-of-00006`)

- **Purpose**
  - Portuguese (`pt`) gettext catalog entries for libvirt/virsh UI and error messages.
  - This tail chunk is dominated by runtime diagnostics, CLI help text, and backend capability/validation errors.

- **Important symbols / localization mechanics**
  - `msgid` / `msgstr`: source English string to translated Portuguese string mapping.
  - `#, c-format`: format-string-sensitive entries with placeholders like `%1$s`, `%1$d`, `%1$llu`; ordering must be preserved.
  - `#~ msgid` / `#~ msgstr`: obsolete/removed historical translations kept as comments.
  - `#, fuzzy`: low-confidence or potentially outdated translations needing review.

- **Key content themes in this chunk**
  - Driver capability constraints (notably `vz`/Virtuozzo: VNC-only graphics, VGA-only adapter, single video adapter).
  - Job/migration flow messaging (`--wait`, mirroring phase, cancel behavior, zero-copy migration).
  - Storage/network/XML validation and parser errors (WWN rules, XPath/XML, protocol/type unknowns, disk/graphics/model enum errors).
  - Large block of legacy fuzzy/obsolete strings for domain lifecycle and device parsing.

- **Dependencies**
  - GNU gettext toolchain and libvirt i18n extraction/update flow.
  - Upstream libvirt C sources that emit these exact `msgid` strings.
  - Runtime consumers: libvirt daemon + virsh CLI (messages surfaced to users/operators).

- **Integration role**
  - User-facing operability layer: translations affect troubleshooting quality for Portuguese users.
  - Acts as a compatibility surface between evolving backend error vocabulary and stable localized UX.

- **Risks observed**
  - High stale-translation risk in `#~` and `fuzzy` blocks; may diverge from current code paths.
  - Format-placeholder integrity risk (`c-format`): any mismatch can break output or crash formatting paths.
  - Terminology inconsistency risk (e.g., mixed wording for network/protocol/device concepts) can confuse ops.

- **Study notes**
  - Prioritize audit of active `c-format` entries in this region for placeholder parity.
  - Treat fuzzy + obsolete blocks as migration debt indicators; verify whether current active equivalents exist.
  - Use this chunk as a map of late-stage error taxonomy (device models, protocol types, migration/storage edge cases) when tracing libvirt validation paths.
