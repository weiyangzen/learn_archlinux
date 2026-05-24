## `sources/virtualization-containers/libvirt/po/cs.po` (chunk `524288-786432`)

### Purpose
This chunk is Czech localization data (`msgid` → `msgstr`) for libvirt runtime/CLI messages. It mainly covers:
- VM/device compatibility and migration validation errors (`Target ... does not match source ...`).
- Capability/unsupported-feature checks (QEMU, VFIO, USB, PCI, TPM, NUMA, etc.).
- Operational failures (`Unable to ...`, `cannot ...`, `Unexpected ...`, `Unknown ...`).
- Command/help/auth/policy text used by virsh/virt-admin/libvirtd flows.

### Important Symbols / Configuration Patterns
- GNU gettext PO structure: `msgid`, `msgstr`, translator flags like `#, c-format`, `#, sh-format`.
- Positional printf placeholders are heavily used: `%1$s`, `%2$llu`, `%1$zu`, `%1$d`.
- Strings include XML/config keywords (`<interface>`, `<backend>`, `type='passt'`, `VIR_DOMAIN_AFFECT_LIVE`, etc.) that must remain exact.
- Some entries are intentionally untranslated in this chunk (`msgstr ""`), indicating pending localization coverage.

### Dependencies
- gettext toolchain for extraction/merge/compile (`.po` → `.mo`).
- libvirt call sites emitting these exact `msgid` strings (C code, virsh/virt-admin command layers).
- Runtime components referenced by messages: QEMU, Xen, networking stack, TLS/PKI paths, cgroups, storage backends, guest agent.

### Integration Role
- Provides Czech UX for low-level libvirt diagnostics across drivers and tools.
- Critical for operator troubleshooting: many messages are direct error surfaces from validation and migration paths.
- Cross-cutting localization layer shared by daemon logs, API error propagation, and CLI output.

### Risks / Quality Concerns Seen in This Chunk
- Format-specifier fragility: any mismatch between `msgid` and `msgstr` placeholders can break formatting at runtime.
- Untranslated entries (`msgstr ""`) create mixed-language output.
- Dense technical strings include strict tokens/paths/flags; accidental translation of literals can mislead users.
- At least one visible placeholder inconsistency appears in translated text (e.g., `%1$z` vs expected `%1$zu`), which should be verified.

### Study Notes
- Prioritize auditing all `c-format` entries with automated placeholder checks.
- Track untranslated strings and high-severity error paths first (`cannot`, `Unable to`, migration/security failures).
- Keep glossary consistency for repeated terms (domain, checkpoint, snapshot, controller, backing store, guest/host).
- Treat this file as operationally sensitive: translation correctness affects debugging and incident response quality.
