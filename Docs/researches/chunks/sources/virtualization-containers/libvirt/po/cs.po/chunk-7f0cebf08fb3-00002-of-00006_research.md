## `sources/virtualization-containers/libvirt/po/cs.po` (chunk `00002/00006`)

**Purpose**
- Czech gettext catalog segment for libvirt/virsh runtime messages, mostly failures, validation errors, capability checks, and command help text.
- Localizes operator-facing output across VM lifecycle, storage, network, migration, security, and device management flows.

**Important symbols/configuration**
- `msgid` = canonical English source string; `msgstr` = Czech translation.
- Format flags like `#, c-format` and `#, sh-format` indicate placeholder-sensitive strings.
- Positional placeholders (`%1$s`, `%2$d`, `%1$zu`, etc.) are heavily used and must be preserved exactly.
- Some entries in this chunk have empty `msgstr` (untranslated), e.g. several newer/edge capability strings.

**Dependencies**
- GNU gettext toolchain (`.po` compilation/merge) and locale runtime loading.
- Tight coupling to libvirt source message keys; any upstream `msgid` change invalidates prior translation match.
- Depends on printf-style formatting behavior in C/libvirt logging and CLI output paths.

**Integration role**
- Provides Czech UX for `virsh` commands, daemon errors, auth/ACL prompts, and hypervisor-driver diagnostics (QEMU, Xen, bhyve, VZ, sanlock, etc.).
- Cross-cuts many modules: parsing, XML config, CPU/NUMA topology, migration, TLS/SSH/SASL, storage pools/volumes, network filters/ports.

**Risks**
- Placeholder/order mismatch in translated strings can cause runtime formatting errors or misleading diagnostics.
- Untranslated `msgstr ""` entries cause mixed-language output.
- Terminology inconsistency (e.g., varying renderings of VM/domain, network/filter terms) can reduce operator clarity.
- A few translations appear awkward or typo-prone; while non-fatal, they can hinder troubleshooting in incident response.

**Study notes**
- Prioritize QA on `c-format` entries with multiple typed placeholders.
- Track untranslated lines in this chunk as likely newly introduced upstream messages.
- Treat this file as presentation-only: no behavioral logic, but high operational impact on observability and supportability for Czech-speaking users.
