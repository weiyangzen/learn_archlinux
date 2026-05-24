## CHUNK Notes: `sources/virtualization-containers/libvirt/po/ru.po` (chunk `00005/00007`)

**Purpose**
- This chunk is a Russian gettext catalog segment for libvirt, mapping English runtime/CLI strings (`msgid`) to Russian (`msgstr`).
- It mainly covers mid-alphabet diagnostics/help text around `f...q...`, with heavy focus on validation and operational errors.

**Important Symbols / Configuration**
- `msgid` / `msgstr`: source string to localized output.
- `#, c-format`: strings require printf-style placeholder fidelity.
- Positional placeholders like `%1$s`, `%2$d`, `%1$zu` are common and must remain structurally correct.
- Includes many literal XML/config tokens (`<vlan>`, `<memory>`, `qemu:property`, `iothread`, `NBD`, `SEV`, `SGX`, `TLS`, etc.) that should not be semantically altered in translation.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) for extraction/merge/compile.
- Upstream libvirt source defines canonical `msgid` values; this PO must track exact text.
- Runtime integration depends on locale loading by libvirt/virsh and related daemons/tools.

**Integration Role**
- Drives user-facing Russian text for:
  - Validation failures (`invalid ...`, `missing ...`, `malformed ...`).
  - Capability/compatibility checks (QEMU features, device/hypervisor support).
  - Migration, storage, network, memory, and guest-agent workflows.
  - Command help/options for virsh-like interfaces.

**Risks Observed in This Chunk**
- Some `msgstr` are empty, indicating untranslated fallbacks to English at runtime.
- High placeholder density raises risk of format-string breakage if placeholder order/type drifts.
- Terminology consistency risk across related strings (e.g., host/guest/device/network terms).
- Wrapped multi-line strings and escaped content (`\n`, quotes, XML-like fragments) are error-prone during edits.
- Minor style inconsistencies (capitalization/punctuation) may reduce UX coherence.

**Study Notes**
- This chunk is a rich map of libvirt failure modes; useful for understanding subsystem boundaries:
  - Host/guest device attachment and hotplug constraints.
  - Migration feature matrix and tunnel/post-copy restrictions.
  - Storage backend protocol/format requirements.
  - Strict schema/attribute validation patterns (`missing`, `invalid`, `not supported`).
- For QA/research, prioritize:
  - `c-format` entries,
  - empty translations,
  - security/migration/secret-handling messages where precision matters most.
