## `sources/virtualization-containers/libvirt/po/sr@latin.po` (Chunk `00002/00004`)

### Purpose
This chunk is part of libvirt’s Serbian Latin gettext catalog (`.po`) and maps English runtime/CLI messages (`msgid`) to localized strings (`msgstr`) used across `virsh`, daemon services, and drivers.

### Important symbols/configuration
- `msgid` / `msgstr` pairs: core translation units.
- Flags:
  - `#, c-format`: string contains printf-style placeholders; translation must preserve placeholder semantics.
  - `#, fuzzy`: translation is uncertain/outdated and needs review.
- Positional placeholders like `%1$s`, `%2$d`, `%1$zu`: high-risk formatting tokens.
- Many entries in this chunk have empty `msgstr` (untranslated), especially newer feature areas.

### Dependency signals
- Gettext toolchain behavior (`xgettext/msgmerge/msgfmt`) is implied by PO structure and flags.
- Strong coupling to libvirt subsystems exposed by message content:
  - QEMU, Xen, bhyve, VZ/virtuozzo
  - storage/network/node-device APIs
  - migration, snapshots/checkpoints
  - security/TLS/SASL/ACL/Polkit
  - PCI/USB/NVMe/NUMA/TPM capabilities and validation paths

### Integration role
- Acts as a UI/diagnostic localization layer, not business logic.
- Message keys correspond directly to errors/help text emitted by core C code; this file determines operator-facing Serbian Latin wording during failures, validations, and CLI usage.

### Risks observed in this chunk
- Placeholder integrity risk (`c-format` entries): mistranslated or reordered tokens can break output or misreport data.
- Coverage gaps: many empty `msgstr` values mean fallback to English and inconsistent UX.
- `fuzzy` entries may carry stale or semantically wrong translations.
- Terminology drift risk across dense technical domains (migration, security, device models).

### Study notes
- This chunk is heavily concentrated on:
  - capability/support checks (`Unsupported...`, `Unable to...`, `cannot...`)
  - device/model validation and migration compatibility mismatches
  - authorization/security messages
  - virsh command help/action strings
- For review priority, start with:
  1. `c-format` + empty/fuzzy entries
  2. security/auth/TLS messages
  3. migration and storage error paths where precision matters most.
