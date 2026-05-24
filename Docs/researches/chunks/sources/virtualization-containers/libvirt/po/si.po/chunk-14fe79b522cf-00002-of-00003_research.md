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
