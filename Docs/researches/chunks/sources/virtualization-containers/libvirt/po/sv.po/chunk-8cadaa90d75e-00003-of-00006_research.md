### CHUNK Notes: `sources/virtualization-containers/libvirt/po/sv.po` (chunk `00003/00006`)

**Purpose**
- This chunk is part of the Swedish gettext catalog for libvirt (`sv.po`), translating runtime errors, warnings, and CLI/help text used by libvirt daemons and tools.

**Important Symbols / Configuration**
- `msgid` = canonical English source string; `msgstr` = Swedish translation.
- Format flags are critical:
  - `#, c-format`
  - `#, sh-format`
- Positional format tokens are heavily used and must stay intact/order-safe: `%1$s`, `%2$zu`, `%1$llu`, `%1$d`, etc.
- Strings include structured literals that must be preserved exactly: XML snippets (`<source>`, `<backend>`), CLI flags (`--live`, `--config`), URIs, and protocol/device names (QEMU, VFIO, vhostuser, TLS, NUMA, etc.).

**Dependencies**
- Gettext/i18n pipeline (`.po` -> compiled catalogs).
- Libvirt subsystems emitting these messages (QEMU/Xen/VBox/VZ/network/storage/security/migration paths).
- Runtime locale selection in libvirt clients/daemons (`virsh`, `virt-admin`, drivers).

**Integration Role**
- Provides localized diagnostics and usage output for virtualization operations.
- Strongly tied to libvirt API/CLI behavior; these messages are operator-facing and used in troubleshooting.

**Risks**
- Placeholder mismatch (type/order/count) can break formatting or produce wrong diagnostics.
- Terminology drift/inaccuracy can mislead operators in high-stakes flows (migration, cert validation, storage changes).
- Markup/flag corruption (XML snippets, quoted options, `%` tokens) can break tooling or runtime output.
- This chunk shows dense error coverage; consistency across near-duplicate strings is easy to lose.

**Study Notes**
- Dominant themes in this chunk:
  - Source/target domain mismatch checks during migration.
  - Unsupported capability/device/model errors.
  - TLS/certificate and permission/path validation failures.
  - I/O/socket/file/namespace/setup failures (`Unable to ...`, `cannot ...` families).
  - CLI usage/help/action descriptions.
- Chunk starts/ends mid-entry, so final semantic QA requires whole-file pass.
- Validation focus for this file: `msgfmt --check-format` and placeholder parity review for all `c-format`/`sh-format` entries.
