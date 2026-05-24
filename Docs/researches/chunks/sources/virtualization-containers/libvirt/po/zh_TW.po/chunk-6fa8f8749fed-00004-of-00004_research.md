## CHUNK Notes — `sources/virtualization-containers/libvirt/po/zh_TW.po` (bytes `786432-850997`)

### Purpose
This chunk is part of libvirt’s Traditional Chinese gettext catalog, mainly covering high-volume diagnostics/help text for:
- capability/validation failures (`unknown ...`, `unsupported ...`)
- virtualization/device domains (vCPU, virtio, vhost, VLAN, VNC, storage, migration, watchdog, Xen/VZ/QEMU paths)
- virsh-style command/help phrases (`usage`, `wait`, `which ...`, `where ...`)

### Important symbols and configuration patterns
- `msgid` = source English string; `msgstr` = zh_TW translation.
- Many entries are `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$zu`; order and type must be preserved exactly.
- Many entries marked `#, fuzzy` indicate uncertain/stale translations.
- Numerous untranslated entries have empty `msgstr ""`.
- Obsolete historical strings are present under `#~ msgid`/`#~ msgstr` (kept by gettext history, not active runtime output).

### Dependencies
- GNU gettext toolchain (`po`/`pot`/`mo`, `msgfmt`, merge/update flow).
- Upstream libvirt source modules that emit these exact `msgid`s (drivers and CLI layers such as QEMU/Xen/VZ/network/storage handling).

### Integration role
- At build/release/runtime, this PO contributes localized UI/CLI/error text for zh_TW users.
- The content bridges low-level backend validation logic and user-facing diagnostics; quality here directly affects debuggability in localized environments.

### Risks observed in this chunk
- Semantic mistranslations in some fuzzy lines (example pattern: non-OS errors translated as “unknown OS type”).
- Large untranslated surface (`msgstr ""`) causes fallback to English and inconsistent UX.
- Placeholder integrity risk: mistracking `%1$s`/`%1$d`/`%1$zu` can produce malformed output or format-check failures.
- Stale fuzzy/obsolete content can hide regressions when source messages evolve.

### Study notes
- Prioritize review of:
1. `unknown/unsupported` families (most frequent operational errors).
2. `vCPU/virtio/vhost/migration/storage` strings (high-impact troubleshooting paths).
3. All `fuzzy` and empty `msgstr` entries.
- Validate with format checks (`msgfmt --check-format`) and consistency sweeps for placeholder types/order.
- Treat `#~` entries as historical reference only; focus translation effort on active non-obsolete `msgid`s.
