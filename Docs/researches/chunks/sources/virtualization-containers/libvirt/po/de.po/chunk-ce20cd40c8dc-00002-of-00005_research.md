## CHUNK Notes — `sources/virtualization-containers/libvirt/po/de.po` (bytes 262144–524288)

**Purpose**
- This chunk is part of the German gettext catalog for libvirt/virsh.
- It localizes runtime errors, capability checks, authorization prompts, and CLI help text, especially for virtualization/storage/network operations.

**Important symbols/configuration**
- `msgid`/`msgstr` pairs define source English and German translation.
- Flags:
  - `#, c-format` indicates C printf-style placeholders (many positional placeholders like `%1$s`, `%2$d`).
  - `#, sh-format` indicates shell-format substitutions (e.g., `$uri`).
  - `#, fuzzy` marks potentially outdated or uncertain translations needing review.
- High-density error families in this slice: `Invalid ...`, `Missing ...`, `No ...`, `Unable to ...`, plus migration/CPU/device compatibility diagnostics.

**Dependencies**
- Depends on GNU gettext tooling and PO/MO compilation.
- Consumed by libvirt components (daemon, drivers, virsh) that emit these exact message IDs.
- Format correctness depends on C/shell call sites that supply matching argument counts/types/order.

**Integration role**
- Provides operator-facing German output across many subsystems (QEMU, Xen, bhyve, storage pools, network filters, migration, security/TLS, auth/polkit).
- Encodes capability matrix/user guidance via text (what is unsupported, required, or authorization-gated).

**Risks**
- Placeholder mismatch risk in translated `msgstr` for `c-format` entries can cause runtime formatting errors or wrong diagnostics.
- Many `fuzzy` and empty `msgstr ""` entries suggest partial translation quality and mixed-language UX.
- Security/ops-sensitive wording (TLS/cert/authz/policy) must stay precise; mistranslation can lead to unsafe admin actions.
- Chunk boundaries truncate context (starts/ends mid-message region), so consistency must be validated against adjacent chunks.

**Study notes**
- Prioritize QA on `c-format`/`sh-format` entries: placeholder parity, ordering, and type.
- Review `fuzzy` lines and empty translations first for high-impact paths (migration, security, storage/network management).
- Build a taxonomy map from this segment (`Invalid/Missing/Unable`) to identify common failure surfaces in libvirt workflows.
