## `sources/virtualization-containers/libvirt/po/zh_Hant.po` (chunk `00003/00005`)

- **Purpose**
  - Traditional Chinese gettext catalog segment for libvirt user-facing text: daemon/driver errors, validation failures, and `virsh`/`virt-admin` command help strings.

- **Important symbols/config**
  - PO primitives: `msgid` (English source), `msgstr` (translation target), `#:` source references, and `#, c-format` markers.
  - This chunk is dominated by `msgstr ""` entries (untranslated in this slice).
  - High placeholder density (`%1$s`, `%2$d`, etc.) means positional format preservation is required.

- **Dependencies**
  - Upstream strings come from many components referenced in `#:` paths: `src/qemu/*`, `src/lxc/*`, `src/rpc/*`, `src/util/*`, `src/conf/*`, `src/vbox/*`, `tools/virsh-*`, etc.
  - Runtime dependency is gettext/libintl; build-time validation typically via `msgfmt` format checks.

- **Integration role**
  - Bridges core C modules and CLI tools to localized output.
  - Covers broad operational flows: migration, storage, networking, device hotplug, snapshots/checkpoints, auth/TLS/SASL, cgroups, and capability validation.
  - Includes both hard errors (`Unable to...`, `cannot...`, `Unsupported...`) and operator guidance/help (`Usage:`, command descriptions/options).

- **Risks**
  - Empty `msgstr` causes English fallback and inconsistent UX for zh_Hant users.
  - `c-format` placeholder mismatch can cause runtime formatting errors or broken diagnostics.
  - Terminology drift risk is high due to repeated near-duplicate error families (“Unable to…”, “cannot…”, “Unknown…”).

- **Study notes**
  - This slice is error-heavy and infrastructure-focused; useful for mapping libvirt failure surfaces by subsystem.
  - Source references can be mined to build a cross-module error taxonomy (QEMU, LXC, RPC, storage, network).
  - Prioritize translation QA for high-frequency operator paths: migration flags/URI handling, disk/snapshot workflows, authentication, and virsh command help.
