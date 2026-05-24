## `sources/virtualization-containers/libvirt/po/el.po` (CHUNK `chunk-4014c84dd73f-00002-of-00004`, bytes `262144-524288`)

### Purpose
This chunk is part of libvirt’s Greek gettext catalog (`el.po`), mapping English runtime/CLI strings (`msgid`) to Greek (`msgstr`) for virsh/libvirt errors, status text, and help output.

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: canonical source string vs localized Greek string.
- Flags:
  - `#, fuzzy`: translation is uncertain/stale and needs review.
  - `#, c-format`, `#, sh-format`: string uses printf/shell placeholders and must preserve format compatibility.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu` are heavily used and order-sensitive.
- Many entries still have empty `msgstr ""`, meaning untranslated (fallback to English at runtime).

### Dependencies
- GNU gettext toolchain and PO/MO compilation.
- libvirt/virsh code paths that emit these exact `msgid` strings.
- Runtime locale selection (`LANG`, `LC_MESSAGES`) for activation.

### Integration role
- Provides localized operator-facing output for major subsystems: QEMU, migration, NUMA, network, storage, TLS/auth, snapshots, device hotplug, policy/authorization.
- This chunk is especially dense in:
  - capability/unsupported-feature diagnostics (`Unsupported ...`, `Unknown ...`)
  - failure paths (`Unable to ...`, `cannot ...`)
  - migration compatibility mismatch messages (`Target ... does not match source ...`)
  - virsh command help text and action descriptions.

### Risks
- Placeholder mismatch in translated `c-format`/`sh-format` strings can break formatting or cause runtime i18n errors.
- `fuzzy` entries may show outdated/incorrect Greek phrasing after upstream msgid changes.
- Empty `msgstr` coverage gaps reduce localization quality and operator clarity.
- Security/auth/TLS and destructive-operation strings require high translation precision to avoid operational mistakes.
- Source-string typos present in msgids (e.g., `Unnkown`) are frozen keys; “fixing” them only in PO can break lookup.

### Study notes
- For QA, prioritize `#, c-format` + `#, fuzzy` entries first.
- Keep terminology consistent across repeated error families (`Unable to...`, `cannot...`, `Unsupported...`, `Unknown...`).
- Migration and device-compatibility messages in this chunk are high-value for debugging; verify placeholder accuracy and semantic fidelity before broader stylistic polish.
