## `sources/virtualization-containers/libvirt/po/hu.po` (chunk `00004/00004`)

- **Purpose**
  - Hungarian gettext catalog segment for libvirt, mainly `msgid` entries for runtime errors, validation failures, unsupported features, and virsh/help text.
  - This tail chunk is dominated by messages from `unable...`, `unexpected...`, `unknown...`, `unsupported...`, `vcpu...`, `virtio...`, `vlan...`, `vnc...`, etc., plus obsolete entries (`#~`).

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr` pairs, with many `msgstr ""` still untranslated in this region.
  - `#, c-format` flags indicate positional printf placeholders like `%1$s`, `%2$d`, `%1$llu`; translations must preserve placeholder count/order/types.
  - `#, fuzzy` marks uncertain/outdated translations requiring review.
  - `#~` marks removed/obsolete historical strings retained by gettext tooling.

- **Dependencies**
  - GNU gettext PO workflow and tooling (`msgfmt`, merge/update flows).
  - libvirt error/reporting paths across multiple drivers (QEMU, Xen, VMware, VZ, storage/network/security subsystems), inferred from message text only.

- **Integration role**
  - Provides user-facing localization for CLI and daemon diagnostics.
  - Acts as a compatibility layer between evolving libvirt internals and Hungarian-speaking operators; broad subsystem coverage here suggests high operational visibility (migration, storage, vCPU hotplug, SELinux/AppArmor, virtio/vhost, VNC, VLAN, snapshots).

- **Risks**
  - Empty `msgstr` entries cause English fallback and uneven UX.
  - `fuzzy` or stale translations can mislead troubleshooting.
  - Any placeholder mismatch in `c-format` strings can produce runtime formatting issues or dropped diagnostics.
  - Obsolete (`#~`) strings can create maintenance noise if not periodically pruned/validated.

- **Study notes**
  - Prioritize QA on high-frequency error families in this chunk: `unknown/unsupported/unexpected` and migration/storage/vCPU paths.
  - Validate all `c-format` entries with strict format checks before release.
  - Review `fuzzy` entries first, then fill empty `msgstr` for operationally critical commands/errors.
  - Treat this as a partial file view; upstream source locations for each message are not visible in this chunk alone.
