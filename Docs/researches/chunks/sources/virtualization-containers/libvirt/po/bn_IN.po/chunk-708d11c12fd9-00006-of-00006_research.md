## CHUNK Notes: `sources/virtualization-containers/libvirt/po/bn_IN.po` (`chunk-708d11c12fd9-00006-of-00006`)

### Purpose
This chunk is the tail of the Bengali (`bn_IN`) gettext catalog for libvirt, primarily containing translated runtime/CLI error and status strings for virtualization workflows (domain lifecycle, XML validation, storage/network/device parsing, QEMU capability checks).

### Important symbols/configuration
- `msgid` / `msgstr`: source English string and Bengali translation.
- `#~`: obsolete/deactivated entries kept for history; many lines here are obsolete.
- `#, fuzzy`: translation marked uncertain/outdated.
- `c-format`: strings with positional format placeholders (`%s`, `%1$s`, `%zu`, etc.) that must be preserved exactly.
- Strong concentration of validation/error text around:
  - QEMU feature support gating (`"...not supported with this QEMU binary"`).
  - Domain XML parsing and schema-like checks (`missing ... attribute`, `unknown ... value`).
  - Device/network/storage models (TPM, virtiofs, vhostuser, NUMA, PCI/USB/SCSI, snapshot/migration).

### Dependencies
- GNU gettext PO tooling and libvirt i18n pipeline.
- Runtime callers across libvirt drivers (notably QEMU, network, storage, virsh CLI) that emit these `msgid` keys.

### Integration role
This file localizes user-facing diagnostics and operational messages. It directly affects operator experience in Bengali for:
- `virsh` command feedback.
- libvirt daemon/log errors during VM define/start/migrate/snapshot operations.
- XML/config parsing failures and capability mismatch reporting.

### Risks
- Placeholder mismatch risk in translated `c-format` strings can cause malformed output or runtime formatting issues.
- High volume of `#~` + `fuzzy` entries suggests translation drift versus current upstream messages.
- Some Bengali strings appear semantically off relative to `msgid` (likely stale carryover), reducing troubleshooting clarity.
- Minor encoding/artifact signal at chunk start (`�`) may indicate text corruption in at least one line context.

### Study notes
- Prioritize auditing active (non-`#~`) entries first; obsolete entries are lower immediate impact.
- Run placeholder consistency checks (`msgfmt --check-format`) before shipping locale updates.
- Focus review on repeated capability-gating templates and XML validation families, since they dominate operational errors and are highly reused.

