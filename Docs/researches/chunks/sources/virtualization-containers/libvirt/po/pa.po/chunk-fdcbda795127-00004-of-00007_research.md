## `sources/virtualization-containers/libvirt/po/pa.po` (chunk `00004/00007`)

### Purpose
This chunk is part of libvirt’s Punjabi (`pa`) gettext catalog, mapping English `msgid` strings to Punjabi `msgstr` translations for runtime errors, driver diagnostics, and virsh CLI/help text.

### Important symbols/configuration
- `msgid` / `msgstr`: source string to localized output mapping.
- `#, fuzzy`: translation marked uncertain/stale and needs review.
- `#, c-format`: string contains formatted placeholders and must preserve format semantics.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu`: translation must keep argument ordering/type compatibility.
- Empty `msgstr ""`: untranslated entry (falls back to source language at runtime).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`) and PO parsing rules.
- libvirt code paths that emit these exact `msgid` strings.
- C format-string safety constraints (especially positional specifiers).

### Integration role
- Feeds localized output across many subsystems visible in this slice:
  - Domain lifecycle/snapshots/checkpoints/migration
  - Disk/storage/network/interface operations
  - Security (AppArmor/SELinux/SASL/TLS)
  - Driver-specific paths (QEMU, Xen/libxenlight, VZ, RBD, netlink, virtiofs)
  - virsh command help/status/event output

### Risks observed in this chunk
- Many `fuzzy` entries can produce misleading wording.
- Several untranslated/empty `msgstr` values reduce Punjabi coverage.
- Format-string mismatch risk in translated `c-format` messages can cause runtime formatting issues.
- Semantic drift: some Punjabi strings appear copied from unrelated errors in nearby entries.
- Initial garbled bytes in the excerpt suggest possible encoding/extraction artifact; worth validating file encoding and parser cleanliness.

### Study notes
- Prioritize QA on high-frequency `cannot ...`, `failed to ...`, and command-help lines.
- Validate all `c-format` entries with `msgfmt --check-format`.
- Review fuzzy entries in this range first; they likely correspond to newer upstream libvirt messages.
- Cross-check domain/snapshot/checkpoint terminology consistency, since this slice mixes all three heavily.
