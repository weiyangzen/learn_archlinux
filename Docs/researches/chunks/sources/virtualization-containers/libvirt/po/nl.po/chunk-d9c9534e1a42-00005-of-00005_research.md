### `sources/virtualization-containers/libvirt/po/nl.po` (chunk `d9c9534e1a42-00005-of-00005`)

- **Purpose:** Dutch localization catalog content for libvirt, focused here on virtualization error/status messages (QEMU capability checks, domain lifecycle, device parsing, migration/snapshot/security/network paths).
- **Important symbols/config:**
  - Uses gettext PO primitives: `msgid` (source string), `msgstr` (Dutch translation).
  - Most entries in this chunk are `#~` obsolete translations; many also marked `#, fuzzy` (needs review, potentially stale/inexact).
  - Heavy use of format placeholders (`%s`, `%d`, `%zu`, `%lld`, etc.) and quoted multiline strings.
- **Dependencies:** Tied to gettext/msgfmt tooling and libvirt message extraction pipeline; message domains clearly map to libvirt subsystems (qemu, virsh CLI output, storage/network parsing, DBus/HAL legacy paths, Xen/libxl references).
- **Integration role:** Provides operator-facing Dutch text for logs/CLI/errors; does not change behavior, but affects diagnosability and usability for `nl` locale users.
- **Risks:**
  - Obsolete/fuzzy entries can drift from current source behavior and terminology.
  - Placeholder mismatches in translated strings can cause format/runtime issues if promoted back to active entries.
  - Mixed legacy/new wording suggests possible inconsistency across similar errors.
- **Study notes:**
  - Prioritize audit of fuzzy entries around capability/support checks (`is not supported by this QEMU binary`) and XML parsing errors (high-frequency troubleshooting paths).
  - Run `msgfmt --check-format` on `nl.po` during validation.
  - Compare obsolete entries against current POT to identify removals vs. candidates for reactivation/refresh.
