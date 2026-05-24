## CHUNK Notes — `sources/virtualization-containers/libvirt/po/ta.po` (chunk `00006/00008`)

### Purpose
This chunk is part of the Tamil (`ta`) gettext catalog for libvirt. It localizes user-facing diagnostics and CLI help text, mainly for:
- validation failures (`missing ...`, `no ...`, `only ... supported`)
- QEMU capability parsing
- network/storage/domain operations
- migration/snapshot/checkpoint workflows
- security/auth/TLS/SELinux/AppArmor messaging

### Important symbols/configuration surfaced
- Gettext entries: `msgid` (source English), `msgstr` (Tamil translation)
- Format-sensitive entries: `#, c-format` with placeholders like `%1$s`, `%2$d`
- Translation-state markers: `#, fuzzy` and several empty `msgstr ""` (untranslated)
- Feature/config names embedded in messages:
  - migration flags/flows (`VIR_MIGRATE_POSTCOPY`, tunnelled/offline/live semantics)
  - QEMU capability/cache fields (SEV/SGX, CPU model, machine data)
  - XML/config terms (`<source/>`, `<interface>`, `<portgroup>`, `qemu.conf`)
  - protocols/backends (`NBD`, `SSH`, `TLS`, `RDP`, `spice`, `vfio`, `xen`)

### Dependencies
- GNU gettext toolchain and libvirt i18n loading
- libvirt subsystems producing these messages (qemu, network, storage, nodedev, security drivers, virsh command layer)

### Integration role
This file is the localization boundary between libvirt internals and Tamil-speaking operators. It affects:
- virsh command usability/help clarity
- troubleshooting quality for runtime and validation errors
- operational safety where errors describe migration/security/storage constraints

### Risks
- `fuzzy`/empty translations can cause fallback to English or ambiguous UX
- `c-format` placeholder mismatch is high-risk (runtime formatting issues or wrong variable rendering)
- Security/operations strings (TLS, auth, SELinux/AppArmor, migration constraints) are sensitive to translation precision
- Chunk starts mid-entry (`issing cpu name...`), so local completeness checks must be done on full file

### Study notes
- Run placeholder integrity checks (`msgfmt --check-format`) on `ta.po`
- Audit and resolve `fuzzy` + empty `msgstr` entries first (especially security/migration/storage)
- Verify translated terminology consistency for QEMU/libvirt concepts across the full catalog
- For source tracing, map critical `msgid` strings back to libvirt callsites to confirm current behavior and wording intent
