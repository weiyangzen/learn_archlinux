### `sources/virtualization-containers/libvirt/po/gu.po` (chunk `00004/00007`, bytes `786432-1048576`)

- **Purpose**
  - Gujarati gettext catalog segment for libvirt/virsh/libvirtd user-facing text: CLI help, runtime status, validation errors, migration/snapshot/storage/network messages, and security/auth failures.

- **Important symbols/configuration in this chunk**
  - `msgid`/`msgstr` pairs, with many `#, c-format` and `#, sh-format` entries using positional placeholders like `%1$s`, `%2$d`.
  - `#, fuzzy` markers indicate tentative/outdated translations needing review.
  - Multiple untranslated `msgstr ""` entries are present (not yet localized).
  - Message content clusters include:
    - VM/domain lifecycle, migration, snapshots/checkpoints.
    - Disk/block backend constraints (`vhostuser`, `qcow2`, `raw`, block jobs).
    - Authz/authn and policy errors (SASL, certificates, permissions).
    - Network/bridge/device hotplug and XML/schema validation paths.

- **Dependencies**
  - GNU gettext toolchain and runtime locale loading (`.po` -> compiled `.mo` in build/install flow).
  - Tight coupling to libvirt source message keys (`msgid` must match code literals exactly).
  - Format-string semantics depend on C/virsh logging/printing paths honoring positional specifiers.

- **Integration role**
  - Provides localized diagnostics and command help across drivers (QEMU, Xen, bhyve, storage/network backends).
  - Acts as UX surface for operational failures; this file affects how Gujarati-speaking operators interpret incidents and CLI usage.

- **Risks observed**
  - Placeholder mismatch risk in translated `c-format` strings (can cause runtime format issues or broken output).
  - `fuzzy` and empty translations can produce mixed-language UX and reduce troubleshooting clarity.
  - Highly technical terms may be inconsistently translated across entries, increasing operator ambiguity.
  - This chunk begins/ends mid-entry, so completeness of adjacent messages cannot be validated here.

- **Study notes**
  - Prioritize QA on `c-format`/`sh-format` entries with numbered arguments.
  - Audit `fuzzy` + empty `msgstr` entries first; these are highest-value localization gaps.
  - Cross-check critical incident paths (migration, snapshot deletion, auth, storage failures) for clarity and terminology consistency.
