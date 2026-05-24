## Chunk Notes: `sources/virtualization-containers/libvirt/po/it.po` (chunk 3/6)

### Purpose
This chunk is Italian localization data for libvirt error/help/status strings, mainly around:
- Domain migration compatibility checks (`"Target domain ... does not match source"`).
- QEMU/driver capability and unsupported-feature errors.
- TLS/X.509 certificate validation and file permission guidance.
- Large families of generic runtime failures (`"Unable to..."`, `"cannot..."`).
- Virsh/virt-admin command usage/help text and authorization-related messages.

### Important Symbols / Configuration Patterns
- `msgid` (English source) and `msgstr` (Italian translation).
- Flags:
  - `#, c-format` and `#, sh-format`: positional placeholders like `%1$s`, `%2$d` must remain valid.
  - `#, fuzzy`: translation is provisional and may be semantically wrong/outdated.
- Placeholder-heavy operational instructions (e.g., `chown/chmod` remediation lines), XML tag references (`<interface>`, `<backend>`, `<nat>`), and CLI options (`--live`, `--config`, etc.).
- Some entries have empty `msgstr` (untranslated in this chunk), which implies fallback behavior.

### Dependencies (Observed from Strings)
- GNU gettext localization flow (`.po` runtime lookup).
- Tight coupling with libvirt subsystems referenced in messages:
  - Hypervisors/drivers: QEMU, Xen, VirtualBox, bhyve, vz.
  - Networking/storage/security paths: OVS, cgroups, SELinux, TLS/PKI, migration stack.
- User-facing tools and daemons: virsh, virt-admin, libvirtd, guest agent interfaces.

### Integration Role
- This file is central to operator-facing diagnostics in Italian.
- Errors emitted by many modules resolve through these keys; quality here directly affects:
  - Troubleshooting accuracy.
  - Safety of remediation commands.
  - Admin understanding of migration/device constraints and authorization boundaries.

### Risks
- `fuzzy` entries can produce misleading or unrelated Italian text.
- Placeholder mismatch risk (order/type/count) can break formatting or show wrong values.
- Inconsistent terminology across similar messages (`dominio`, `rete`, device names) can confuse users.
- Security guidance lines (cert/key permissions) must be translated precisely; mistakes are high impact.
- XML/CLI tokens must stay literal and unaltered.

### Study Notes
- Prioritize review of:
  1. `fuzzy` entries in high-frequency paths (`Unable to...`, migration mismatches).
  2. Empty `msgstr` entries for critical errors.
  3. Placeholder integrity in `c-format`/`sh-format` messages.
- For source tracing, search by exact `msgid` in libvirt code to map each string family to module ownership before editing translations.
