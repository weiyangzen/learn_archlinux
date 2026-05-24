## `sources/virtualization-containers/libvirt/po/gu.po` (chunk `de2d24353f8b-00007-of-00007`)

### Purpose
This chunk is a Gujarati gettext catalog segment for libvirt, mostly virtualization error/status text. It captures user-facing diagnostics around domain XML parsing, QEMU capability checks, device/network/storage validation, and virsh operation feedback.

### Important symbols/configuration
- `msgid` / `msgstr`: English source string to Gujarati translation.
- `#~`: obsolete entries (kept for history/reference, typically not active in built catalogs).
- `#, fuzzy`: translation marked uncertain/outdated.
- Format placeholders must stay consistent: `%s`, `%d`, `%zu`, `%llu`, etc.
- Many strings embed XML/config vocabulary (`<interface>`, `<source>`, `<hostdev>`, `startupPolicy`, `iothread`, `NUMA`, `TPM`, `spice`, `vnc`, `qemu`).

### Dependencies
- GNU gettext tooling (`po` workflow, msgfmt/msgmerge behavior).
- Upstream libvirt message keys (exact `msgid` text matching).
- Runtime producers of these messages: libvirt drivers/tooling (notably QEMU, network, storage, security, virsh paths).

### Integration role
- Provides Gujarati localization for operational and error output seen by users/admins.
- Helps map low-level validation/capability failures (QEMU unsupported features, malformed XML, unsupported device modes) into localized diagnostics.
- Includes virsh command result strings (domain start/stop/save/reboot/snapshot/checkpoint messaging).

### Risks
- High proportion of `#~` and `fuzzy` suggests staleness; many entries may be inactive or outdated.
- Placeholder mismatch risk can break formatting or produce unsafe runtime output.
- Technical terms are dense; inconsistent translation can mislead troubleshooting.
- Strings indicating security/capability constraints (TLS, auth, firewall, NAT, CPU/NUMA) are sensitive to mistranslation.

### Study notes
- Prioritize active (non-`#~`) entries when auditing effective localization coverage.
- Validate placeholder parity and ordering between `msgid` and `msgstr`.
- Group review by subsystem (QEMU features, network, storage, CPU/NUMA, virsh UX) to catch terminology drift.
- Track fuzzy/obsolete items likely tied to newer libvirt/QEMU feature evolution.
