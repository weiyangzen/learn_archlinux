## `sources/virtualization-containers/libvirt/po/pa.po` (chunk `fdcbda795127-00002-of-00007`)

**Purpose**
- Punjabi (`pa`) localization catalog for libvirt/virsh/runtime diagnostics.
- This chunk is dominated by operational/error strings (`Failed to...`, `Invalid...`, `Missing...`) plus virsh help/action text and authorization prompts.

**Important symbols/configuration**
- `msgid` is source English; `msgstr` is Punjabi translation.
- Flags like `#, c-format` and `#, sh-format` indicate printf-style placeholders must remain valid.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- Positional placeholders (`%1$s`, `%2$d`, `%1$zu`, etc.) are heavily used and must be preserved exactly.
- Many entries have empty `msgstr` (not translated yet).

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and libvirt i18n loading.
- Tight coupling to upstream libvirt message keys from multiple subsystems (QEMU, Xen/libxenlight, storage, network, security, migration, virsh CLI).

**Integration role**
- Feeds user-facing text in CLI and daemon error paths for Punjabi locale.
- Covers both human guidance (help text, command descriptions) and low-level failure reporting.

**Risks observed in this chunk**
- High `fuzzy` density and several empty translations reduce quality/completeness.
- Apparently mismatched translations exist (semantic drift from `msgid`), which can mislead troubleshooting.
- Placeholder integrity is critical; any `%` spec mismatch can break formatting at runtime.
- Inconsistent terminology across related entries may confuse operators during incident response.

**Study notes**
- Message groups map well to subsystem boundaries: mount/fs, PCI/SCSI/NVMe, network/filter/port, migration, auth/TLS/SASL, NUMA/CPU model validation.
- This chunk includes many capability/feature-gate messages (`not supported`, authorization required), useful for building a platform support matrix.
- Priority review targets: all `fuzzy` + empty `msgstr` + high-severity operational errors.
