## File: `sources/virtualization-containers/libvirt/po/pt_BR.po` (chunk `d8682fc4f059-00003-of-00005`)

### Purpose
This chunk is part of libvirt’s Brazilian Portuguese gettext catalog, mapping English `msgid` strings to localized `msgstr` strings. It mainly covers runtime errors, capability/unsupported-feature diagnostics, and virsh/virt-admin command help text.

### Important symbols / configuration patterns
- `msgid` / `msgstr`: translation source and target.
- Flags:
  - `#, c-format` and `#, sh-format`: placeholders must remain format-compatible.
  - `#, fuzzy`: translation is marked uncertain/needs review.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu` are heavily used and must stay exact.
- Many entries have empty `msgstr` (untranslated), especially newer features.
- Large clusters of related strings:
  - `Unable to ...` / `cannot ...` / `failed to ...`
  - `Unknown ...` / `Unsupported ...` / `Unexpected ...`
  - virsh command help/usage and authorization wording.

### Dependencies
- GNU gettext tooling and PO workflow (merge/update/compile).
- libvirt subsystems generating these messages: QEMU, Xen, storage, network, security (SELinux/AppArmor), migration, snapshots/checkpoints, node devices, TLS/certs, cgroups.
- CLI surfaces (`virsh`, `virt-admin`) that consume these localized strings.

### Integration role
This file is a cross-cutting UI/UX layer for diagnostics and help output. The same catalog text is reused across daemon logs, API error propagation, and command-line feedback, so translation quality directly affects operability and supportability.

### Risks observed in this chunk
- Placeholder integrity risk: any mismatch in `%n$...` tokens can break formatting at runtime.
- High volume of `fuzzy` and empty `msgstr` implies incomplete localization coverage.
- Mixed terminology consistency issues (same concept translated differently across entries) can confuse operators.
- Potential typo/grammar quality issues in some existing `msgstr` entries; may reduce clarity in incident handling.

### Study notes
- Prioritize QA on `c-format`/`sh-format` entries first (highest runtime break risk).
- Audit all `fuzzy` and empty `msgstr` entries in this range.
- Build a terminology pass for recurring technical terms (`snapshot`, `checkpoint`, `lockspace`, `hostdev`, `vhostuser`, `VFIO`, etc.).
- Validate with `msgfmt --check-format` and runtime spot-checks in virsh error/help paths.
