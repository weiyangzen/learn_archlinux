## CHUNK Notes — `sources/virtualization-containers/libvirt/po/bn_IN.po` (bytes 524288–786432)

### Purpose
This chunk is part of libvirt’s Bengali (`bn_IN`) gettext catalog, translating high-volume runtime diagnostics and CLI/help text for virtualization operations.

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: source English string to Bengali translation mapping.
- Flags:
  - `#, fuzzy`: translation needs review (possibly stale/inexact).
  - `#, c-format` and `#, sh-format`: formatted strings with strict placeholder rules.
- Positional format placeholders are heavily used: `%1$s`, `%2$d`, `%1$llu`, etc.
- Multi-line messages and embedded docs/usage blocks are present (command help, TLS guidance, migration/network rules).
- There are many untranslated entries (`msgstr ""`) in this slice.

### Dependencies
- GNU gettext toolchain (`.po` -> compiled `.mo`).
- Libvirt/virsh/virt-admin code paths that emit these `msgid`s.
- Runtime locale selection (`bn_IN`) and C-format interpolation correctness.

### Integration role
This chunk localizes:
- Device/target mismatch validation messages (disk/video/serial/sysinfo/etc.).
- TLS/certificate/PKI validation and permission guidance.
- Platform/QEMU capability/unsupported-feature errors.
- I/O, filesystem, socket, process, and migration failure diagnostics.
- CLI command descriptions, usage text, and authorization notices.

### Risks observed
- Many `fuzzy` and empty `msgstr` entries imply mixed localization quality and fallback to English.
- Format-string risk: any placeholder mismatch/order/type error can break output or produce wrong diagnostics.
- Terminology consistency risk across repeated “Unsupported/Unable to/Unknown/Unexpected” families.
- This is a partial chunk: it starts and ends mid-entry, so completeness must be validated against full file context.

### Study notes
- Prioritize review of `fuzzy` + `c-format` lines first (highest user-impact + correctness risk).
- Audit untranslated security/operational messages (TLS certs, permissions, migration constraints).
- Validate placeholder parity (`msgid` vs `msgstr`) before merge/build.
- Group review by message families to enforce consistent Bengali wording for repeated error patterns.
