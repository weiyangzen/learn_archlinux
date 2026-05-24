## `sources/virtualization-containers/libvirt/po/bg.po` (chunk `00002/00004`)

**Purpose**
- Bulgarian gettext catalog content for libvirt/virsh/virt-admin user-facing text.
- This chunk is heavily error/validation/help messaging, especially around migration, device models, networking, storage, auth/TLS, and QEMU capability checks.

**Important symbols/configuration**
- `msgid` = source English key; `msgstr` = Bulgarian translation (many still empty in this chunk).
- Flags:
  - `#, c-format` and `#, sh-format` indicate printf/shell-style placeholders must be preserved.
  - `#, fuzzy` marks uncertain/outdated translations.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu` are common and order-sensitive.
- Contains literal XML/CLI tokens (`<source>`, `<nat>`, `--option`, URI schemes) that must remain exact.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, fuzzy handling, msgfmt validation).
- Runtime consumers are libvirt daemons and CLI tools (virsh/virt-admin), across QEMU/Xen/VZ/bhyve-related code paths.
- Relies on correct format-string compatibility with C code emitting these messages.

**Integration role**
- Provides localized diagnostics and command help for operational flows: migration safety checks, domain/network/pool lifecycle ops, permissions/auth failures, TLS cert handling, and device compatibility constraints.
- This chunk reflects broad cross-module integration because messages reference many subsystems (NUMA, NVMe, PCI/USB/SCSI, snapshots, secrets, network filters, etc.).

**Risks**
- High untranslated volume (`msgstr ""`) means fallback to English, reducing localization coverage.
- `fuzzy` entries risk stale or semantically wrong Bulgarian text.
- Placeholder mismatch risk is critical (`%N$...` ordering/type); can cause broken output or runtime format issues.
- Technical terms and strict tokens (XML elements, option names, URI schemes) are easy to mistranslate and must not be altered.

**Study notes**
- Prioritize QA on `c-format`/`sh-format` entries first (automated placeholder checks).
- Review fuzzy entries in this chunk before filling empty strings.
- Keep canonical terms consistent for repeated patterns (`Missing`, `Unable to`, `Unsupported`, `Unknown`, `cannot ...`), since this chunk is dominated by structured diagnostics.
