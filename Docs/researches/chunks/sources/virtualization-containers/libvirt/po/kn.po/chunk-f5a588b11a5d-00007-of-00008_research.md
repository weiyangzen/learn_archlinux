### CHUNK: `sources/virtualization-containers/libvirt/po/kn.po` (partial, bytes `1572864-1835008`)

**Purpose**
- Kannada (`kn`) gettext catalog segment for libvirt.
- Maps English `msgid` runtime/CLI diagnostics to Kannada `msgstr`, heavily focused here on validation and capability errors (`unexpected`, `unknown`, `unsupported`, migration/device/vCPU/network/storage cases).

**Important symbols / configuration patterns**
- PO metadata markers in this chunk:
  - `#, c-format`: message uses printf-style placeholders and ordering (`%1$s`, `%2$d`, `%1$zu`, etc.).
  - `#, fuzzy`: translation marked uncertain/outdated.
  - `#~`: obsolete/removed historical entries retained for reference.
- Many entries have empty `msgstr ""` (not yet translated), so fallback behavior is likely English.
- Strong taxonomy in message keys:
  - Input/schema validation (`unexpected ...`, `unknown ...`)
  - Capability gating (`... is not supported with this QEMU binary`)
  - VM lifecycle/migration/device config constraints (virtio/vhost/vCPU/vNUMA/VNC/volume/network).

**Dependencies**
- GNU gettext toolchain and libvirt i18n plumbing (`msgid` lookup at runtime).
- Tight coupling to libvirt source message strings: if upstream `msgid` changes, translations go fuzzy/obsolete.

**Integration role**
- User-facing diagnostics for libvirt tools/daemons (including virsh/libvirt drivers) in Kannada locale.
- Improves operator usability for virtualization/network/storage troubleshooting by localizing low-level errors.

**Risks observed in this chunk**
- Placeholder integrity risk: reordered/typed format specifiers must exactly match (`%1$s` vs `%s`, integer widths, etc.).
- Fuzzy/outdated translations can mislead; example pattern visible where URI suggestion text appears inconsistent across drivers.
- Mixed untranslated strings reduce consistency and may produce English/Kannada hybrid output.
- Obsolete `#~` history can confuse maintenance if not periodically pruned/reviewed.

**Study notes**
- Prioritize QA on high-frequency error families: `unexpected/unknown/unsupported`.
- Validate all `c-format` entries with `msgfmt --check-format`.
- Review fuzzy entries first, then empty `msgstr` entries for critical paths (migration, storage, network, vCPU hotplug).
- Track driver-specific URI hint strings carefully (qemu/openvz/xen/vmware) to avoid incorrect remediation guidance.
