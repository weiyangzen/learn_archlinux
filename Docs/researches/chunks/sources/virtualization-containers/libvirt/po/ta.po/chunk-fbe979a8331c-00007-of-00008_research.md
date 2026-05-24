### `sources/virtualization-containers/libvirt/po/ta.po` (CHUNK `00007/00008`)

**Purpose**
- Tamil (`ta`) gettext catalog for libvirt user-facing strings.
- This chunk is dominated by error/validation messages around VM config, device models, migration, storage/network, and QEMU capability limits.

**Important symbols / structure**
- Standard PO entries: `msgid` (English source), `msgstr` (Tamil translation).
- Flags seen:
  - `#, c-format` → formatted placeholders must be preserved.
  - `#, fuzzy` → translation is tentative/stale.
  - `#~` → obsolete/deprecated messages retained for history.
- Positional format tokens (`%1$s`, `%2$d`, `%1$zu`, etc.) are heavily used; order-sensitive and critical for correctness.
- Some entries have empty `msgstr` (not yet translated).

**Dependencies**
- GNU gettext PO/MO toolchain.
- Upstream libvirt source `msgid` stability (C/virsh/libvirtd strings).
- Runtime locale selection (`ta`) in libvirt/virsh environment.

**Integration role**
- Pure localization layer: no execution logic, but directly impacts diagnostics shown to Tamil users.
- Covers broad subsystem vocabulary (SELinux/AppArmor contexts, vCPU hotplug, virtio/vhost/vDPA/virtiofs, migration flags, network/storage XML validation), reflecting current libvirt feature surface.

**Risks**
- Placeholder mismatch or dropped specifiers can break formatting or produce incorrect runtime messages.
- `fuzzy` and empty translations can degrade clarity/consistency (mixed Tamil/English output).
- Obsolete (`#~`) strings may confuse maintenance if mistaken for active translations.
- High churn area: capability/error strings change frequently with QEMU/libvirt feature evolution.

**Study notes**
- Treat this file as an operational observability artifact: it reveals real error paths and supported/unsupported feature boundaries.
- For quality checks, prioritize:
  1. `c-format` placeholder parity,
  2. unresolved `fuzzy` entries,
  3. empty `msgstr` coverage,
  4. terminology consistency for virtualization terms.
