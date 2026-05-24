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
