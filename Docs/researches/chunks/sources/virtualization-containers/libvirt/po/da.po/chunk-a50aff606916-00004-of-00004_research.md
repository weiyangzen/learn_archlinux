## `sources/virtualization-containers/libvirt/po/da.po` (chunk `a50aff606916-00004-of-00004`)

### Purpose
This chunk is the tail of the Danish gettext catalog for libvirt. It localizes runtime/CLI diagnostics, especially validation and capability errors around virtualization devices/features (`unknown...`, `unsupported...`, `vcpu...`, `virtio...`, `vhost...`, `vlan...`, `vnc...`), plus command help text and legacy/obsolete strings (`#~`).

### Important symbols/configuration
- `msgid` / `msgstr`: source English string and Danish translation.
- Flags:
  - `#, c-format`: string contains positional format placeholders (`%1$s`, `%2$u`) that must be preserved exactly.
  - `#, fuzzy`: translation is provisional/outdated and needs review.
- Obsolete entries start with `#~` and are retained for translator history, not active runtime translation.
- Many entries have empty `msgstr ""`, indicating untranslated messages in this locale snapshot.

### Dependencies
- GNU gettext PO pipeline (`xgettext`, `msgmerge`, `msgfmt`) for extraction/merge/compile.
- Upstream libvirt message IDs from C code and drivers (notably QEMU/Xen/storage/networking/virsh paths).
- Runtime locale loading where compiled MO files are used by libvirt/virsh.

### Integration role
- User-facing internationalization layer for Danish output in libvirt tools and APIs.
- Translates critical diagnostics for domain XML validation, migration, storage/network setup, and device compatibility checks.
- Helps operators troubleshoot host/guest feature mismatches in localized environments.

### Risks
- `fuzzy` or empty translations can cause mixed-language UX and reduced operability during incidents.
- `c-format` placeholder mistakes (order/type/count) risk malformed output or runtime formatting errors.
- Terminology drift across similar messages (`unknown`, `unsupported`, device/model/type variants) can confuse troubleshooting.
- Large obsolete block (`#~`) may hide churn and make maintenance harder if not periodically pruned/reconciled.

### Study notes
- This chunk is message-dense around capability gating and schema validation; useful for mapping libvirt failure surfaces by subsystem.
- Repeated patterns suggest centralized error taxonomy in libvirt (parser/type-resolution/capability-check failures).
- For deeper research, cross-reference high-frequency `msgid` families (`unknown ...`, `unsupported ...`, `vcpu ...`) back to originating C modules to understand where validation occurs and which drivers emit each class of error.
