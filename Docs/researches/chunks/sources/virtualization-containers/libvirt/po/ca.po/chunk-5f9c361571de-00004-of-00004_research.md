## `sources/virtualization-containers/libvirt/po/ca.po` (chunk `5f9c361571de-00004-of-00004`)

- **Purpose**
  - Catalan gettext catalog entries for libvirt/virsh/libvirtd messages, especially runtime errors, capability checks, and CLI help text.
  - This chunk is the tail section (`s`→`z` ranges), heavy on validation and unsupported-feature diagnostics.

- **Important symbols/config patterns**
  - `msgid`/`msgstr` pairs, with many empty `msgstr` (untranslated).
  - `#, c-format` markers with positional placeholders (`%1$s`, `%2$d`, `%1$zu`), indicating strict format compatibility requirements.
  - `#, fuzzy` entries mark uncertain/outdated translations.
  - `#~ msgid` / `#~ msgstr` are obsolete historical strings retained by gettext workflows.

- **Dependency signals in this chunk**
  - Depends on gettext toolchain behavior (`msgfmt`, merge/update flows).
  - Message domains clearly tied to libvirt subsystems: QEMU driver, storage pools/volumes, snapshots/checkpoints, migration, NUMA/vCPU hotplug, network filters, SELinux/AppArmor, virtio/vhost/vz backends.

- **Integration role**
  - Provides operator-facing text for `virsh` commands and daemon/API error paths.
  - Acts as the localization layer between low-level subsystem errors and user-visible diagnostics.
  - Incomplete translations imply mixed-language output (Catalan + English fallback) during real failures.

- **Risks**
  - Placeholder mismatch risk in `c-format` translations can break formatting or produce wrong diagnostics.
  - Many `fuzzy` and empty translations reduce clarity and consistency in production support workflows.
  - Obsolete `#~` entries can create maintenance noise if not periodically pruned.

- **Study notes**
  - Dominant themes here: unsupported/unknown types, strict schema/value validation, and cross-driver capability gating.
  - Useful for mapping what libvirt validates before execution (e.g., migration flags, storage format constraints, vCPU topology rules, virtio/vhost limitations).
  - Next review step: run catalog validation (`msgfmt -c`) and prioritize high-impact untranslated error families (migration, storage, security contexts).
