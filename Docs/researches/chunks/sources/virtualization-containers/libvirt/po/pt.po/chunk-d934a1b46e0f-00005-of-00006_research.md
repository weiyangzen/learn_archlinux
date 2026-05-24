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
