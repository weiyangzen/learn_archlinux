# Research: sources/virtualization-containers/libvirt/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/fr.po`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/fr.po/chunk-53fed22f3cfd-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/fr.po/chunk-53fed22f3cfd-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/fr.po/chunk-53fed22f3cfd-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/fr.po/chunk-53fed22f3cfd-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/fr.po/chunk-53fed22f3cfd-00005-of-00006_research.md` |
| 6 | 1310720-1455533 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/fr.po/chunk-53fed22f3cfd-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-53fed22f3cfd-00001-of-00006`

## CHUNK Notes — `sources/virtualization-containers/libvirt/po/fr.po` (bytes `0-262144`)

### Purpose
French gettext catalog for libvirt UI/CLI/daemon messages. This chunk contains:
- PO header metadata (project/versioning/translation workflow).
- Large sets of `msgid`/`msgstr` pairs for help text, errors, diagnostics, and operational messages across libvirt components.

### Important symbols / configuration
- Header fields:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-02-19`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
  - `X-Generator: Weblate 5.10`
- Formatting markers that must stay structurally exact:
  - C-format placeholders: `%1$s`, `%2$d`, `%1$llu`, etc.
  - Newline/layout-sensitive help blocks.
  - Flags like `#, c-format`, `#, sh-format`, and occasional `#, fuzzy`.
- Empty translations (`msgstr ""`) indicate untranslated entries in this chunk.

### Dependencies
- GNU gettext toolchain (`msgfmt`, runtime `libintl` behavior).
- libvirt source message extraction (`.pot` updates) and translation platform workflow (Weblate/Fedora translation infra).
- Runtime consumers: `virsh`, daemon/admin tools (`libvirtd`, `virtlogd`, `virtlockd`), and subsystem-specific drivers.

### Integration role
- Acts as localization data loaded at runtime for French locale.
- Touches many functional surfaces: migration, storage, networking, CPU/NUMA, security, snapshots/checkpoints, auth/TLS, device hotplug, etc.
- Maintains operator-facing consistency across CLI usage text and error handling.

### Risks observed in this chunk
- Placeholder fidelity risk: any mismatch in positional specifiers can break formatting/runtime output.
- Incomplete localization: multiple `msgstr ""` entries remain untranslated.
- Quality inconsistency: mixed terminology/style and occasional awkward/incorrect French phrasing.
- Potential drift: header shows newer POT date than revision date, so newer strings may lag.
- `fuzzy` entries may ship with low-confidence translations if not reviewed.

### Study notes
- Prioritize QA on `c-format` entries first (placeholder count/order/type).
- Run translation validation (`msgfmt --check-format`) before packaging.
- Audit untranslated/fuzzy entries and high-impact operator paths (auth failures, migration/storage errors, CLI usage).
- Keep glossary/style consistent for repeated technical terms (domain, pool, snapshot, checkpoint, bridge, etc.).
- This is only chunk `1/6`; final assessment should reconcile consistency across remaining chunks.

### Chunk 2: `chunk-53fed22f3cfd-00002-of-00006`

## Chunk Notes: `chunk-53fed22f3cfd-00002-of-00006`
**Source file (partial):** [fr.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/fr.po)

### Purpose
This chunk is a French gettext catalog segment for libvirt, translating runtime errors, virsh command help text, authorization messages, and capability/validation diagnostics.

### Important Symbols / Configuration
- `msgid` / `msgstr`: English source string to French translation mapping.
- `#, c-format` / `#, sh-format`: strings with positional placeholders (`%1$s`, `%2$d`, etc.) that must remain format-compatible.
- Many domain-specific tokens appear and should stay technically exact: `QEMU`, `NUMA`, `IOMMU`, `TPM`, `TLS`, `PCI`, `SEV`, `NVRAM`, `virsh` flags/options.
- Several entries are intentionally/unintentionally untranslated (`msgstr ""`), indicating i18n coverage gaps.

### Dependencies
- GNU gettext workflow (`xgettext`, `msgmerge`, `msgfmt`) for extraction, merge, and compile.
- Upstream libvirt codepaths that emit these `msgid`s (daemon, drivers, virsh CLI).
- Translator consistency with libvirt terminology and placeholder conventions.

### Integration Role
- Provides localized UX for:
  - Hypervisor/domain lifecycle failures (`start`, `shutdown`, `migrate`, `snapshot`, etc.).
  - Validation errors for XML/device/network/storage config.
  - Authorization/polkit-required operations.
  - virsh command descriptions and help output.
- This chunk is part of user-facing diagnostics; quality directly impacts operability in French locales.

### Risks
- Placeholder integrity risk: any mismatch/order/type drift in `%n$...` causes runtime format errors or broken messages.
- Technical mistranslations/false friends can mislead operators (some entries read awkwardly or semantically wrong).
- Untranslated empty `msgstr` entries produce mixed-language output.
- Terminology drift across similar strings can reduce searchability and support effectiveness.

### Study Notes
- Prioritize QA on `c-format` entries first (automated checks + manual review).
- Build a glossary for repeated virtualization terms (domain, pool, snapshot, filter, bridge, lockspace, etc.).
- Review suspicious translations and obvious anomalies in this range before relying on it for incident response.
- Track untranslated entries in this segment as actionable localization debt.

### Chunk 3: `chunk-53fed22f3cfd-00003-of-00006`

## `sources/virtualization-containers/libvirt/po/fr.po` (chunk `53fed22f3cfd-00003-of-00006`)

### Purpose
French localization catalog (`gettext` `.po`) for libvirt user-facing text: runtime errors, capability/validation failures, and CLI help/usage strings. This chunk is a mid-file slice, not a full file view.

### Important symbols/configuration
- `msgid`/`msgstr` pairs map English source strings to French translations.
- `#, c-format` and placeholders like `%1$s`, `%1$zu`, `%1$lld` indicate positional C `printf` formatting that translations must preserve exactly.
- Empty `msgstr ""` entries indicate untranslated strings in this locale chunk.

### Dependencies
- GNU gettext toolchain (`xgettext`/`msgfmt`) and libintl runtime locale loading.
- Upstream libvirt source strings (errors/help emitted by drivers, migration logic, virsh/virt-admin commands).

### Integration role
- Directly affects operator UX in French for:
  - Domain migration compatibility checks (`Target domain ... does not match source`).
  - Device/backend support validation (QEMU, VFIO, USB, TLS, storage, network).
  - Authorization and policy prompts.
  - Virsh/virt-admin help/usage text.
- No control-flow logic here, but this file strongly affects diagnosability and supportability.

### Risks
- Placeholder mismatch risk: any wrong `%...` token/order can cause malformed output or runtime formatting faults.
- Coverage gaps: several untranslated `msgstr ""` entries reduce localization completeness.
- Terminology quality risk: some translated strings appear awkward/inconsistent, which can confuse troubleshooting.
- Upstream churn risk: newly added `msgid`s (e.g., newer backend/features) may lag translation and create mixed-language output.

### Study notes
- This chunk is heavily clustered around:
  - Migration/device equivalence checks.
  - “Unable to …” system/IO/network/crypto failures.
  - “Unknown/Unsupported/Unexpected …” validation categories.
  - CLI usage/help and authorization requirements.
- Good audit targets for later passes:
  - Untranslated entries.
  - Consistency of technical nouns (domain, backend, controller, snapshot, checkpoint).
  - Strict verification of all positional format specifiers in translated strings.

### Chunk 4: `chunk-53fed22f3cfd-00004-of-00006`

## `sources/virtualization-containers/libvirt/po/fr.po` (chunk `00004/00006`)

### Purpose
This chunk is part of libvirt’s French gettext catalog, mapping English `msgid` strings to French `msgstr` translations for:
- CLI help/options (`virsh`-style command text),
- runtime errors/warnings,
- state/event messages (domain, migration, snapshot, network, storage, device handling).

### Important symbols / structure
- `msgid` / `msgstr`: source string to localized output.
- `#, c-format`: format-sensitive entries using positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
- Multi-line string literals and escaped newlines (`\n`) in event/log messages.
- Several entries have empty `msgstr ""` in this chunk, indicating untranslated strings.

### Dependencies
- GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`).
- Upstream libvirt code that emits these exact `msgid`s.
- Runtime locale selection (`fr`) in libvirt tools/daemons.

### Integration role
- Provides French UX for libvirt’s operational surface: migration, snapshot lifecycle, block jobs, hostdev, iothreads, guest agent, TLS/SSH, storage backends, and validation/parsing failures.
- Directly affects observability and operator troubleshooting quality in French environments.

### Risks in this chunk
- Placeholder integrity risk: `c-format` entries must preserve type/count/order exactly.
- Partial localization risk: empty `msgstr` entries will fall back to English.
- Terminology consistency risk across repeated technical terms (snapshot/checkpoint, hotplug, backing chain, etc.).
- Error clarity risk if long multi-clause messages are translated inconsistently.

### Study notes
- Review all `#, c-format` entries first (highest breakage impact).
- Diff this chunk against `msgid` for empty translations and placeholder parity.
- Track newer feature vocabulary appearing here (e.g., iothread queue mapping, guest agent timeout variants, migration/capability cache messages) for glossary consistency.

### Chunk 5: `chunk-53fed22f3cfd-00005-of-00006`

### `sources/virtualization-containers/libvirt/po/fr.po` (chunk `00005/00006`, bytes `1048576-1310720`)

- **Purpose**: French gettext catalog entries (`msgid`/`msgstr`) for libvirt/virsh runtime messages, mostly errors, capability checks, CLI help text, and status strings.
- **Important symbols/configuration**: 
  - Gettext structures: `msgid`, `msgstr`, `#, c-format`, `#, fuzzy`.
  - Positional format placeholders like `%1$s`, `%2$d`, `%1$zu` are heavily used and must stay exact.
  - Many feature/flag literals appear in strings and are user-visible contracts (examples: `VIR_MIGRATE_POSTCOPY`, `VIR_MIGRATE_TLS`, `qemu.conf`, `QEMU`, `NBD`, `SEV`, `SGX`, `virtiofs`, `vhostuser`).
- **Dependencies**:
  - Upstream source strings from libvirt C code and virsh command definitions.
  - Gettext/msgfmt validation pipeline.
  - Runtime behavior and capability probing of QEMU/libvirt drivers (qemu, xen, vz, storage/network backends), reflected in these messages.
- **Integration role**:
  - This file localizes diagnostics and command help across major subsystems: networking, storage pools/volumes, snapshots/checkpoints, migration, CPU/vCPU hotplug, security labeling (SELinux/AppArmor), and remote RPC limits.
  - Affects operator troubleshooting quality directly in French locales.
- **Risks observed in this chunk**:
  - Multiple untranslated entries (`msgstr ""`) remain.
  - `fuzzy` marks indicate potentially stale/inexact translations.
  - High placeholder density creates formatting-crash risk if specifiers diverge from `msgid`.
  - Some apparent semantic inconsistencies (e.g., wording drift like network/domain terms) can mislead operators.
  - Chunk ends mid-entry (`vz driver...`), so validation requires neighboring chunk continuity.
- **Study notes / follow-up**:
  - Run strict catalog checks (`msgfmt -c`) focusing on placeholder compatibility.
  - Prioritize untranslated and fuzzy entries in high-impact paths (migration, storage, security).
  - Spot-check repeated “already exists / not active / unsupported” messages for terminology consistency.
  - Review adjacent chunk(s) to ensure no broken multi-line string boundaries at this byte split.

### Chunk 6: `chunk-53fed22f3cfd-00006-of-00006`

### `sources/virtualization-containers/libvirt/po/fr.po` (chunk `53fed22f3cfd-00006-of-00006`)

**Purpose**
- French gettext catalog segment for libvirt user-facing text.
- This tail chunk contains both active translations and a large block of obsolete historical entries (`#~`), plus some untranslated active strings (`msgstr ""`).

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr`: source string to French translation mapping.
- `#, c-format`: string uses positional format placeholders (`%1$s`, `%1$d`, `%1$llu`), which must be preserved exactly.
- `#~`: obsolete entries retained by gettext tooling for history/reference; not normally used at runtime.
- `#, fuzzy`: approximate/needs-review translations in obsolete area.
- Escaped newlines and wrapped literals indicate CLI/help text formatting expectations.

**Dependencies**
- GNU gettext/intl pipeline (`po` -> compiled locale catalog).
- Exact coupling to upstream libvirt source `msgid` strings; any msgid change invalidates mapping.
- Runtime locale selection in libvirt/virsh decides when these strings are shown.

**Integration role**
- Provides localized diagnostics/help across multiple subsystems visible in this chunk: `vz` driver, QEMU capability/errors, network/firewalld behavior, disk/TPM/watchdog/XML parsing, virsh command/event output.
- Affects operator UX, troubleshooting, and script log readability for French users.

**Risks observed in this chunk**
- Active untranslated entries exist (empty `msgstr`, e.g. “waits for a certain domain event…”, “which condition to wait until”, BSD firewalld-zone message).
- Placeholder integrity risk: any mismatch in `%n$...` tokens can cause runtime formatting errors.
- Terminology inconsistencies/possible mistranslations (example: `wwn` rendered as “largeur de l'unité de disque”, “wipe a vol” translated literally/awkwardly).
- Very large obsolete block can hide relevant changes during review; stale fuzzy history may confuse maintainers.

**Study notes**
- For research, separate **active** vs **obsolete** entries first; only active entries impact runtime behavior.
- Prioritize QA on:
  1. empty `msgstr` in active entries,
  2. all `c-format` placeholder parity,
  3. critical operational errors (migration, storage, network, security) for translation accuracy.
- This chunk is the file tail; conclusions should avoid assuming full-file translation completeness without scanning earlier chunks.
