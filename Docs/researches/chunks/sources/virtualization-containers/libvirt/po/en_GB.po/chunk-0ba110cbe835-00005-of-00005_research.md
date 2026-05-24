## File: `sources/virtualization-containers/libvirt/po/en_GB.po` (chunk `1048576-1217440`)

- **Purpose**
  - This chunk is part of libvirt’s gettext catalog for British English, mapping runtime/CLI message IDs (`msgid`) to localized strings (`msgstr`).
  - It heavily covers validation/capability errors around vCPU, virtio/vhost devices, migration, video/VNC, VLAN, storage volumes, and backend/platform support checks.

- **Important symbols/configuration**
  - `msgid` / `msgstr`: source message and translation.
  - Flags:
    - `#, c-format`: string includes positional format placeholders like `%1$s`, `%2$u`.
    - `#, fuzzy`: translation is tentative/outdated and needs review.
    - `#~`: obsolete/deleted historical entries retained for translator context.
  - Many entries have empty `msgstr ""`, indicating untranslated or intentionally deferred text in this locale file.

- **Dependencies**
  - Gettext tooling and PO/MO compilation flow (`msgfmt`-style format checks are especially relevant for `c-format` strings).
  - Upstream libvirt/QEMU/libxl/vz code paths that emit these exact `msgid` strings.
  - CLI/daemon surfaces (notably virsh/libvirtd error/reporting paths).

- **Integration role**
  - Provides user-facing diagnostics and help text; this file is not logic itself but a UX and operability layer for libvirt features.
  - Encodes feature-gating feedback (for example, “not supported by this QEMU binary”) that mirrors runtime capability probing elsewhere in source.

- **Risks**
  - `fuzzy` or empty translations can cause inconsistent UX or fallback behavior.
  - Positional format placeholders must stay exactly compatible; mismatch can break formatting or produce misleading errors.
  - Obsolete (`#~`) and active messages coexisting increases maintenance drift risk during rebases/version bumps.
  - Terminology inconsistency across near-duplicate capability errors can reduce operator clarity.

- **Study notes**
  - Prioritize auditing active `fuzzy` + empty `msgstr` entries in high-frequency areas: vCPU hotplug, migration, virtiofs, VNC/video, and storage volume operations.
  - Track recurring “not supported with this QEMU binary” strings as a proxy map of capability checks in core drivers.
  - Treat `#~` blocks as historical context only; do not assume they are reachable in current code paths.
