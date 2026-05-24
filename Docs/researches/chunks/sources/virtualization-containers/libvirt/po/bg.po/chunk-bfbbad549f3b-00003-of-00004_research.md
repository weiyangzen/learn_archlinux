## CHUNK: `sources/virtualization-containers/libvirt/po/bg.po` (bytes `524288-786432`)

### Purpose
This chunk is part of libvirt’s Bulgarian gettext catalog (`.po`) and localizes user-facing strings (mostly errors/help text) for virsh/libvirt workflows.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source English string vs Bulgarian translation.
- `#, c-format`: string contains printf-style placeholders; many use positional forms like `%1$s`, `%2$d`.
- `#, fuzzy`: translation is tentative/outdated and not fully trusted.
- Many entries have empty `msgstr ""`, meaning untranslated in this segment.
- Includes multiline strings and newline-sensitive output text (event/log formatting).

### Dependencies
- GNU gettext tooling and runtime locale loading.
- Upstream libvirt message keys must remain stable enough for translation mapping.
- Formatting safety depends on `msgfmt` checks for placeholder compatibility.

### Integration Role
- Consumed by libvirt/virsh at runtime to present localized CLI/help/error output.
- This chunk specifically covers broad operational surfaces: CPU/memory tuning, migration, snapshots/checkpoints, disk/network/pool/device handling, QEMU/Xen/agent paths, and event reporting.

### Risks
- High untranslated volume in this chunk implies frequent fallback to English.
- `fuzzy` entries can produce semantically wrong guidance in failure paths.
- Placeholder mismatch risk (`%1$s` etc.) can cause runtime formatting errors or broken output.
- Inconsistent terminology across domain/network/pool/snapshot/device messages can confuse operators during incident response.

### Study Notes
- Prioritize review of high-impact strings: migration, storage, snapshot deletion, auth/security, and fatal errors.
- Run strict validation (`msgfmt --check-format`) after edits.
- Preserve positional placeholders and newline structure exactly.
- Build/maintain a Bulgarian glossary for recurring libvirt terms to improve consistency and reduce fuzzy churn.
