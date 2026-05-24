## Chunk Notes: `sources/virtualization-containers/libvirt/po/de.po` (bytes `786432-1048576`)

### Purpose
This chunk is part of libvirt’s German localization catalog (`gettext` `.po`), mapping English `msgid` runtime strings to German `msgstr` translations for virsh/libvirt CLI, daemon logs, and hypervisor-driver error reporting.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source string to German translation mapping.
- Flags:
  - `#, c-format`: string uses positional format placeholders like `%1$s`, `%2$d`; translation must preserve semantics/order.
  - `#, fuzzy`: translation is provisional/outdated and needs review.
- Many entries use empty `msgstr ""`, indicating untranslated strings in this range.
- This chunk is a partial file slice (starts mid-entry), so it should be interpreted as non-self-contained context.

### Dependencies
- GNU gettext PO tooling (`msgfmt`, `msgmerge`, QA checks) for compile-time/runtime localization validation.
- libvirt code paths that emit these exact `msgid` strings (virsh commands, qemu/libxl/network/storage/migration subsystems).
- Correct C format handling in i18n runtime (placeholder type/count compatibility).

### Integration Role
- Provides user-visible German messages for:
  - CLI help/options (`list`, `set`, `query`, migration/snapshot flags).
  - Validation/parsing failures (`invalid ...`, `missing ...`, `malformed ...`).
  - Runtime states/errors (migration, storage pools/volumes, network ports, guest agent, QEMU capability checks).
- Acts as a stability layer between internal error generation and localized operator UX.

### Risks
- Placeholder mismatch risk in `c-format` entries (can cause runtime formatting errors or incorrect diagnostics).
- `fuzzy` entries may lag source semantics and mislead users.
- Empty translations degrade localization quality and produce mixed-language output.
- Terminology drift across related subsystems (snapshot/checkpoint, pool/volume, hostdev/network-port) can confuse operations.

### Study Notes
- This span is dense in operational surfaces: migration, snapshot/checkpoint, network filtering/ports, storage backend formats, QEMU capability gating, and guest-agent interactions.
- For source research, these `msgid`s are useful anchors to locate corresponding validation and error paths in C code (`invalid/missing/malformed/...` patterns).
- Prioritize auditing:
  1. `c-format` + `fuzzy` lines.
  2. Empty `msgstr` lines in high-frequency operator paths (migration/storage/network).
