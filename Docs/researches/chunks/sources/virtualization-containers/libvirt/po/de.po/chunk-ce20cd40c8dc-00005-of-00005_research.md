## CHUNK Notes: `sources/virtualization-containers/libvirt/po/de.po` (`chunk-ce20cd40c8dc-00005-of-00005`)

### Purpose
This chunk is part of libvirt’s German localization catalog (`.po`), mapping English `msgid` strings to German `msgstr` translations for runtime/CLI diagnostics (notably virsh/libvirt/QEMU-related errors, warnings, and option help).

### Important symbols / configuration
- `msgid` / `msgstr`: source string to localized string mapping.
- `#, c-format`: marks printf-style format strings; placeholder integrity is critical (`%1$s`, `%1$d`, `%1$llu`, etc.).
- `#, fuzzy`: translation is uncertain/stale and may need review.
- Empty `msgstr ""`: untranslated entries still present.
- `#~ msgid` / `#~ msgstr`: obsolete/deprecated entries retained for translator history.
- Frequent option/help text entries indicate CLI UX localization, not only error paths.

### Dependencies
- GNU gettext toolchain (`po` workflow: extraction/merge/compile).
- Source code that emits these exact `msgid`s (C/libvirt drivers, virsh commands, QEMU integration paths).
- Locale runtime selection (`de`) for message resolution.

### Integration role
- Provides German output for a broad span of virtualization subsystems shown in this chunk: migration, vCPU hotplug, storage, network, security labels (SELinux/AppArmor), virtio/virtiofs/vhost, VMware/Xen/vz drivers, and virsh command help.
- Acts as a stable interface layer between rapidly evolving backend error strings and end-user/operator observability.

### Risks
- `fuzzy` + empty translations can degrade operator clarity in non-English environments.
- Placeholder mismatch risk in `c-format` strings (ordering/type errors can break formatting or misreport values).
- Obsolete (`#~`) entries can create maintenance noise; may hide drift between current code and translation coverage.
- Subtle semantic drift: source `msgid` updates may leave old German wording technically inaccurate.

### Study notes
- Prioritize QA on `c-format` entries with indexed placeholders.
- Audit all `fuzzy` and empty `msgstr` entries first; they are highest impact.
- Compare active vs obsolete strings to understand recent API/behavior changes (many legacy QEMU/libvirt capability messages appear here).
- Since this is the final chunk, it likely contains newer/less-settled strings plus historical residue, useful for change-history inference.
