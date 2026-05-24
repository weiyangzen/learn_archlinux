## `sources/virtualization-containers/libvirt/po/pt.po` (chunk 1/6)

**Purpose**
- Portuguese (`pt`) gettext catalog for libvirt user-facing text.
- Maps English `msgid` strings to Portuguese `msgstr` for CLI help, daemon logs, validation errors, and runtime diagnostics.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-03-03`
  - `Language: pt`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Weblate 5.16.1`
- Heavy use of `#, c-format` entries with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
- Many strings include literal CLI flags/options (`--help`, `--version`, `--migrate-disks`, etc.) and XML element names (`<virtualport>`, `<snapshot>`, `<cpu>`), which must remain exact.
- Includes default path/help text using env vars (`$XDG_CONFIG_HOME`, `$XDG_RUNTIME_DIR`) and daemon artifacts (`virtlockd`, `virtlogd`).

**Dependencies**
- GNU gettext PO/MO toolchain (`msgfmt`, runtime locale loading).
- libvirt source code uses these exact English `msgid` keys at runtime.
- Translation workflow appears tied to Fedora/Weblate contribution flow.

**Integration role**
- Directly affects Portuguese localization quality across:
  - `virsh`/admin command help
  - hypervisor and device validation errors
  - migration, storage, network, security/auth messages
- Critical for operator troubleshooting: errors must preserve technical semantics and placeholders.

**Risks observed in this chunk**
- Placeholder integrity risk (`%...` types/order) can cause formatting/runtime failures if mismatched.
- Terminology consistency risk across a very large catalog (e.g., “pool”, “checkpoint”, “snapshot”, “daemon”).
- Some entries show possible typo/quality issues in translations; can reduce clarity in high-severity errors.
- Security-sensitive prompts (SSH host key verification, auth/cert errors) must stay precise to avoid unsafe operator action.

**Study notes**
- Validate with format checks (`msgfmt --check-format`) and placeholder parity audits.
- Prioritize review of:
  - security/auth/TLS/SSH messages
  - migration/storage/network failure paths
  - command help blocks where spacing/flags must stay exact.
- Since this is chunk 1/6, defer completeness judgments until remaining chunks are reviewed (consistency and duplicate-term checks across full file).
