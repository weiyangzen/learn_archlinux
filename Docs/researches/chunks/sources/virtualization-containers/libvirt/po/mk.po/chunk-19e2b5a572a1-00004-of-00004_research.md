## `sources/virtualization-containers/libvirt/po/mk.po` (chunk `786432-929216`, partial)

- **Purpose**
  - GNU gettext PO catalog for libvirt’s Macedonian (`mk`) localization.
  - This chunk is an alphabetic tail segment (`restore...` through `z...`) with many CLI/help/error strings for `virsh`, libvirtd, and hypervisor drivers.

- **Important symbols / configuration patterns**
  - `msgid` = source English string; `msgstr` = Macedonian translation.
  - `#, c-format` marks format-checked strings; positional placeholders like `%1$s`, `%1$d`, `%1$llu` must be preserved exactly.
  - `#, fuzzy` indicates tentative/outdated translations needing review.
  - `#~ msgid/#~ msgstr` are obsolete entries retained for translator history.
  - Many `msgstr ""` entries are currently untranslated in this chunk.

- **Dependencies**
  - gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and PO/MO compilation flow.
  - Upstream libvirt message definitions from multiple modules (QEMU, storage, networking, migration, security, remote APIs), inferred from message content.
  - Runtime locale loading by libvirt/virsh through standard i18n mechanisms.

- **Integration role**
  - Provides localized operator-facing UX for command help, validation failures, migration/snapshot/storage diagnostics, and backend capability errors.
  - Acts as a cross-cutting translation layer over many subsystems rather than owning business logic.

- **Risks**
  - Placeholder mismatch risk in `c-format` lines can break formatting or produce wrong diagnostics.
  - Fuzzy and empty translations reduce quality/consistency and may fall back to English unpredictably.
  - High-volume repeated “unknown/unsupported/unexpected” strings make semantic consistency hard to maintain.
  - Obsolete (`#~`) entries can create review noise and hide active gaps if not filtered during maintenance.

- **Study notes**
  - This chunk is valuable for subsystem surface mapping: migration (post-copy/tunnel/TLS), snapshots, storage pools/volumes, vCPU hotplug, virtio/vhost/vz, security labeling, and network update flows.
  - For deeper source research, use these `msgid` tokens as grep anchors to locate emitting code paths and associated validation logic.
  - Prioritize reviewing `fuzzy` + `c-format` + empty `msgstr` intersections first; they are highest impact for correctness and usability.
