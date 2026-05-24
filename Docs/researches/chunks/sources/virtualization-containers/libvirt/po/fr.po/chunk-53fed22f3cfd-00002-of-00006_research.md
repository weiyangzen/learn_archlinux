## Chunk Notes: `chunk-53fed22f3cfd-00002-of-00006`
**Source file (partial):** [fr.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/fr.po)

### Purpose
This chunk is a French gettext catalog segment for libvirt, translating runtime errors, virsh command help text, authorization messages, and capability/validation diagnostics.

### Important Symbols / Configuration
- `msgid` / `msgstr`: English source string to French translation mapping.
- `#, c-format` / `#, sh-format`: strings with positional placeholders (`%1$s`, `%2$d`, etc.) that must remain format-compatible.
- Many domain-specific tokens appear and should stay technically exact: `QEMU`, `NUMA`, `IOMMU`, `TPM`, `TLS`, `PCI`, `SEV`, `NVRAM`, `virsh` flags/options.
- Several entries are intentionally/unintentionally untranslated (`msgstr ""`), indicating i18n coverage gaps.

### Dependencies
- GNU gettext workflow (`xgettext`, `msgmerge`, `msgfmt`) for extraction, merge, and compile.
- Upstream libvirt codepaths that emit these `msgid`s (daemon, drivers, virsh CLI).
- Translator consistency with libvirt terminology and placeholder conventions.

### Integration Role
- Provides localized UX for:
  - Hypervisor/domain lifecycle failures (`start`, `shutdown`, `migrate`, `snapshot`, etc.).
  - Validation errors for XML/device/network/storage config.
  - Authorization/polkit-required operations.
  - virsh command descriptions and help output.
- This chunk is part of user-facing diagnostics; quality directly impacts operability in French locales.

### Risks
- Placeholder integrity risk: any mismatch/order/type drift in `%n$...` causes runtime format errors or broken messages.
- Technical mistranslations/false friends can mislead operators (some entries read awkwardly or semantically wrong).
- Untranslated empty `msgstr` entries produce mixed-language output.
- Terminology drift across similar strings can reduce searchability and support effectiveness.

### Study Notes
- Prioritize QA on `c-format` entries first (automated checks + manual review).
- Build a glossary for repeated virtualization terms (domain, pool, snapshot, filter, bridge, lockspace, etc.).
- Review suspicious translations and obvious anomalies in this range before relying on it for incident response.
- Track untranslated entries in this segment as actionable localization debt.
