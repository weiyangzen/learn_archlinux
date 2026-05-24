## `sources/virtualization-containers/libvirt/po/pl.po` (chunk `af56188e6a8d` 4/5)

### Purpose
This chunk is part of libvirt’s Polish gettext catalog (`po/pl.po`), mapping English `msgid` runtime/CLI strings to Polish `msgstr` translations. It covers a large span of diagnostics and command help text, especially around migration, storage, networking, QEMU capabilities, and device hotplug/hotunplug behavior.

### Important symbols and configuration
- `msgid` / `msgstr`: source string and localized output.
- `#, fuzzy`: translation flagged as approximate/outdated; needs reviewer attention.
- `#, c-format`: string includes positional format placeholders like `%1$s`, `%2$d`; translation must preserve placeholder count/order/type.
- Many entries have empty `msgstr ""`: untranslated items in this locale segment.
- Text includes hard constraints shown to users, e.g. “must be non-negative”, range checks, protocol limitations, and feature gating by hypervisor/QEMU build options.

### Dependencies
- GNU gettext toolchain and `.po` parsing rules.
- libvirt runtime/CLI code that references these exact `msgid` keys.
- Underlying virtualization backends/features (QEMU, libxenlight, libssh, netlink, storage backends), reflected in message content.

### Integration role
- User-facing observability layer for libvirt: errors, warnings, option help, and state/status reporting.
- Impacts `virsh` UX and troubleshooting quality for Polish-speaking users.
- Critical for correctness in operational flows (migration flags, storage modes, network config, device model support).

### Risks
- Placeholder mismatch in translated strings can cause formatting/runtime issues.
- Fuzzy or empty translations reduce clarity and can mislead operators.
- Terminology inconsistency across related messages (migration/storage/network) can hurt supportability.
- Some Polish strings appear legacy while nearby English strings are newer, suggesting version drift.

### Study notes
- Prioritize review of `fuzzy` + empty `msgstr` entries in this chunk.
- Validate all `c-format` entries with `msgfmt --check-format`.
- Do terminology pass for repeated domains: migration states, “unsupported/missing/malformed”, and device model/bus names.
- Because this is chunk 4/5, final localization quality should be judged after checking cross-chunk consistency.
