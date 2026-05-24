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
