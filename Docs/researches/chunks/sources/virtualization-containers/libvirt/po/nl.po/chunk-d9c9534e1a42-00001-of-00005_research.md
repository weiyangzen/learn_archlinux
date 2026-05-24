## `sources/virtualization-containers/libvirt/po/nl.po` (CHUNK `00001/00005`)

### Purpose
Dutch (`Language: nl`) gettext catalog for libvirt user-facing text: CLI help, status lines, errors, validation failures, and daemon/runtime diagnostics.

### Important Symbols / Configuration Seen
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-02-19`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Weblate 5.10`
- Translation units use standard gettext pairs:
  - `msgid` (source English) / `msgstr` (Dutch translation)
- Formatting-sensitive entries:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$llu`
- Quality markers:
  - `#, fuzzy` indicates potentially outdated/inexact translation.
- Many entries in this chunk have empty `msgstr ""` (untranslated yet).

### Dependencies
- GNU gettext PO tooling and libvirt i18n build pipeline.
- Runtime consumers are broad libvirt components visible in strings here:
  - virsh/CLI command help
  - libvirt daemons (`virtlockd`, `virtlogd`, admin/server messaging)
  - hypervisor/backend validation paths (QEMU, Xen/libxenlight, storage/network subsystems).

### Integration Role
- This file is a localization layer, not executable logic.
- It maps canonical libvirt message IDs to Dutch output shown to operators and scripts/users.
- Consistency of placeholders and wording directly affects diagnostics readability and operational support.

### Risks in This Chunk
- Placeholder mismatch risk in translated `c-format` entries (type/order errors can break runtime formatting).
- `fuzzy` entries may be semantically stale vs current source behavior/options.
- Empty `msgstr` entries cause fallback to English, leading to mixed-language UX.
- CLI help and error text are operationally sensitive; unclear translation can increase troubleshooting mistakes.
- Chunk ends mid-message (`"Invalid prefix or netmask for '%`), so full unit validation requires later chunks.

### Study Notes
- Validate with `msgfmt --check --check-format` to catch placeholder/format issues.
- Prioritize review of:
  - security/authentication prompts,
  - migration/storage/network error paths,
  - command synopsis/help blocks.
- Track untranslated + fuzzy counts across all 5 chunks before drawing completeness conclusions.
