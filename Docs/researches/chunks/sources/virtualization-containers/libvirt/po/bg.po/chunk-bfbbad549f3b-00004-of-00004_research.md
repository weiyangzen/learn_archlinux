## `sources/virtualization-containers/libvirt/po/bg.po` (chunk `00004/00004`)

### Purpose
This chunk is the tail of libvirt’s Bulgarian gettext catalog (`.po`), mainly covering `msgid` strings alphabetically around `r` through `z`. It localizes CLI/help text, validation errors, and runtime failures across libvirt subsystems.

### Important Symbols / Configuration
- PO mechanics:
  - `msgid` = source English string, `msgstr` = Bulgarian translation.
  - `#, c-format` marks strings with printf-style placeholders (often positional: `%1$s`, `%2$d`).
  - `#, fuzzy` indicates tentative/outdated translations needing review.
  - `#~` marks obsolete/removed historical entries.
- Content patterns in this chunk:
  - Capability/compatibility checks: “not supported with this QEMU binary”.
  - Strict validation rules: ranges, device types, URI schemes, vCPU limits, storage/network constraints.
  - Virsh command/help phrases: start/stop/reset/snapshot/save/restore/report/etc.
  - Remote/RPC guardrails: “returned number ... exceeds limit”.

### Dependencies
- GNU gettext/msgfmt tooling and locale runtime (`bg` locale).
- Upstream libvirt source strings (the `msgid` keys).
- Correct formatting compatibility with C/libvirt logging and error APIs (placeholder count/order must match source).

### Integration Role
- User-facing localization layer for libvirt/virsh errors and help output.
- Bridges many components (QEMU driver, storage pools/volumes, networking, migration, security labeling, CPU/vCPU topology, virtio/vhost/swtpm), but contains no executable logic itself.

### Risks
- Many entries remain untranslated (`msgstr ""`), causing English fallback and mixed-language UX.
- `fuzzy` translations may be semantically stale.
- `c-format` placeholder mismatch risk (wrong specifier/order) can produce incorrect output or runtime formatting issues.
- Obsolete `#~` entries can confuse reviewers if mistaken for active strings.

### Study Notes
- This chunk is useful as a cross-cut index of libvirt failure modes (migration, snapshot, storage, network, security, virtio, vCPU hotplug).
- For code tracing, search source by exact `msgid` text to locate emitting paths and validation logic.
- Prioritize QA on:
  - `c-format` + untranslated/fuzzy entries.
  - High-impact operational messages (migration, storage corruption/snapshot warnings, security context failures).
