# Research: sources/virtualization-containers/libvirt/po/si.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/si.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/si.po/chunk-14fe79b522cf-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/si.po/chunk-14fe79b522cf-00002-of-00003_research.md` |
| 3 | 524288-748952 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/si.po/chunk-14fe79b522cf-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-14fe79b522cf-00001-of-00003`

## `sources/virtualization-containers/libvirt/po/si.po` (chunk `00001-of-00003`)

### Purpose
This is a GNU gettext PO catalog for **Sinhala (`si`) localization** of libvirt user-facing text.  
The chunk contains help text, status messages, and large volumes of error/validation strings used across libvirt tooling and daemons.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 7.1.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2021-08-18`
  - `Language: si`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
- Format-sensitive entries:
  - Many `#, c-format` messages with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - These placeholders are contract-critical and must be preserved exactly in translations.
- `msgid`/`msgstr` pairs:
  - In this chunk, many `msgstr` are empty, indicating untranslated or not yet updated strings.

### Dependencies
- GNU gettext toolchain (`.po` -> `.mo`).
- libvirt i18n loading at runtime (locale-dependent message lookup).
- Message producers span many libvirt components (CLI help, QEMU/Xen drivers, network/storage/auth subsystems).

### Integration role
- Provides localized output for libvirt commands/daemons (e.g., virsh/admin help and runtime diagnostics).
- Acts as a cross-cutting UX layer for operational and error feedback across virtualization/container workflows.

### Risks
- **Staleness risk:** header shows old PO revision vs newer POT creation date; translation coverage likely lagging.
- **Runtime clarity risk:** empty `msgstr` means fallback to English, giving mixed-language UX.
- **Formatting risk:** any placeholder mismatch in translated strings can break formatting or produce misleading errors.
- **Operational/security messaging risk:** prompts/errors related to TLS/SSH/auth/migration need precise translation to avoid operator mistakes.

### Study notes
- This chunk is heavily weighted toward:
  - CLI usage/help text,
  - domain/network/storage lifecycle operations,
  - strict validation and parsing failures.
- It is useful as an index of libvirt’s user-visible failure modes and feature surface.
- The chunk ends mid-entry (`"Refresh a given ..."`), so full semantic grouping requires chunks 2/3 and 3/3.

### Chunk 2: `chunk-14fe79b522cf-00002-of-00003`

## `sources/virtualization-containers/libvirt/po/si.po` (chunk `00002/00003`)
### Purpose
This chunk is a **gettext PO localization segment** for libvirt (Slovenian catalog, `si.po`), containing English source strings (`msgid`) and currently empty translations (`msgstr ""`). It covers a large operational surface: `virsh` command help, runtime errors, capability checks, and authorization messages.

### Important symbols / configuration patterns
- PO entries use:
  - `msgid` / `msgstr`
  - format flags like `#, c-format` and `#, sh-format`
- Heavy use of positional placeholders (`%1$s`, `%2$d`, `%1$llu`), indicating strict argument-order safety for translators.
- Message classes visible in this chunk:
  - Permission/polkit gates (“requires authorization”)
  - Capability/compatibility checks (“not supported by this QEMU binary/driver”)
  - State/migration/snapshot consistency checks (“Target ... does not match source ...”)
  - CLI help/usage text for `virsh`/`virt-admin` subcommands and options.

### Dependencies and subsystem signals
The strings reference many libvirt backends and dependencies:
- Hypervisors/drivers: QEMU/KVM, Xen, LXC, bhyve, vbox, vz
- Security/auth: SASL, TLS/x509, SELinux, AppArmor, PolicyKit
- Storage/network stack: RBD/Ceph, iSCSI, NBD, OVS, bridge/macvtap, cgroups, VFIO, TPM/SEV/TDX
- Guest/agent paths: QEMU guest agent, monitor commands, event streams

### Integration role
This file is part of libvirt’s i18n pipeline and directly affects:
- User-facing CLI UX (help, warnings, operational feedback)
- Diagnostics fidelity for admins (migration mismatch, storage/device errors)
- Automation observability where scripts parse or display localized output

### Risks
- `msgstr` are empty in this chunk: likely fallback to English for Slovenian users.
- Format-string risk: any future translation must preserve placeholder count/types/order.
- Operational ambiguity risk: many similarly worded failures (`Unable to...`, `failed to...`, `cannot...`) can hinder triage if inconsistently translated.
- Parsing risk: localized text can break brittle log/CLI parsers that expect exact English strings.

### Study notes
- This chunk is especially dense in:
  - migration/source-vs-target validation messages
  - storage/snapshot lifecycle errors
  - capability gating by architecture/machine type/driver
- Good follow-up when researching behavior:
  1. Map repeated message stems (`Unable to`, `Unsupported`, `Target ... does not match source`) to emitting code paths.
  2. Correlate “requires authorization” messages with policy rules.
  3. Treat format-annotated entries as high-priority QA cases in localization reviews.

### Chunk 3: `chunk-14fe79b522cf-00003-of-00003`

## `sources/virtualization-containers/libvirt/po/si.po` (chunk `14fe79b522cf-00003-of-00003`)

- **Purpose**: GNU gettext PO catalog segment for libvirt Sinhala locale (`si`), mapping English UI/runtime strings (`msgid`) to localized output (`msgstr`) for virsh commands, daemon logs, and driver error paths.
- **What this chunk contains**: Late-file alphabetic block (`g`→`z`) with a very large set of operational strings:
  - virsh command help/options (`list`, `migrate`, `snapshot`, `set`, `show`, `wait`, etc.)
  - runtime and validation errors (`invalid`, `missing`, `unsupported`, `unknown`, `unable to`, `unexpected`)
  - subsystem-specific diagnostics (QEMU/QMP, migration, storage pools/volumes, network, node devices, security labels, vCPU/memory hotplug).
- **Important symbols/configuration patterns**:
  - `msgid` / `msgstr` pairs; most `msgstr` are empty in this slice (untranslated).
  - `#, c-format` marks format-string messages requiring exact placeholder preservation (`%1$s`, `%2$d`, `%zu`, etc.).
  - Many strings encode API/CLI contract semantics (flag constraints, required fields, supported backends).
- **Dependencies**:
  - gettext/libintl tooling (`xgettext`, `msgfmt`, runtime locale loading).
  - libvirt source call sites that reference these message IDs across drivers (qemu, network, storage, remote, xen, lxc, vz, etc.).
- **Integration role**:
  - Directly affects user-facing localization quality for `virsh`, `libvirtd` logs, and API error reporting.
  - Serves as stable i18n surface for operations and troubleshooting; placeholder compatibility is critical to avoid runtime formatting faults.
- **Risks observed in this chunk**:
  - High untranslated volume (`msgstr ""`) means fallback-to-English behavior for most strings.
  - Any translator edit that changes/removes format specifiers in `c-format` entries can cause broken/interpreted output.
  - Inconsistent terminology across many domains (migration/storage/network) can reduce usability if later translated without glossary control.
- **Study notes**:
  - Prioritize translation QA on high-frequency operational paths: `invalid/missing/unsupported/unable to`.
  - Validate all `c-format` entries with `msgfmt --check-format`.
  - Build a terminology sheet for repeated concepts (`domain`, `pool`, `snapshot`, `migration`, `hostdev`, `vCPU`) before bulk translation.
