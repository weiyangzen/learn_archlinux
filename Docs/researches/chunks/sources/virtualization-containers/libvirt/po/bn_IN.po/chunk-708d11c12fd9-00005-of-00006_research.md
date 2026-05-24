### `sources/virtualization-containers/libvirt/po/bn_IN.po` (chunk `00005/00006`)
**Purpose**
- Bengali (`bn_IN`) gettext catalog for libvirt/virsh-facing text.
- This chunk is a mid-file slice (roughly `m` through `z` msgids), dominated by runtime errors, validation failures, and CLI help text.

**Important symbols / configuration signals**
- `msgid` / `msgstr`: source English string vs Bengali translation.
- `#, c-format`: string contains printf-style placeholders (often positional like `%1$s`, `%2$d`) that must be preserved exactly.
- `#, fuzzy`: translation needs review (potentially stale or approximate).
- Empty `msgstr ""`: untranslated entries.
- `#~ msgid`: obsolete/removed historical strings retained as comments.

**Dependencies**
- GNU gettext PO workflow (`msgfmt`, merge/update tooling).
- libvirt subsystems that emit these messages (QEMU driver, network, storage, migration, node device, security labeling, virsh command layer).
- Runtime locale selection in libvirt/virsh for message lookup.

**Integration role**
- Converts low-level libvirt failures and command descriptions into Bengali for operators.
- This slice heavily covers:
  - Network/port/filter checks
  - Storage pool/volume errors
  - QEMU capability gating (“not supported by this QEMU binary”)
  - Migration/snapshot/save-restore lifecycle paths
  - CLI option/argument validation and usage text

**Risks**
- High untranslated density in this chunk (`msgstr ""`) causes fallback to English and mixed-language UX.
- `fuzzy` entries can be semantically wrong for current upstream msgids.
- Placeholder integrity risk: reordered/incorrect `%N$` specifiers can break formatting or misreport values.
- Technical tokens (`<xml>`, option names, URI schemes, device models) must remain exact; translation drift can mislead troubleshooting.

**Study notes**
- Prioritize review of repeated capability-gating strings and “unsupported/unknown/unexpected” families; they are frequent and user-visible.
- Validate all `c-format` entries with strict format checks before shipping locale updates.
- Keep consistency for key domain terms (network/pool/volume/snapshot/migration) to reduce operator confusion across virsh workflows.
