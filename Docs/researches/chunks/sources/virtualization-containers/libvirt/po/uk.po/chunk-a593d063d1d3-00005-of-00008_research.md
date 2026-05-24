### `sources/virtualization-containers/libvirt/po/uk.po` (chunk `a593d063d1d3-00005-of-00008`)

- **Purpose**
  - Ukrainian localization catalog for libvirt/virsh strings (`msgid` English source, `msgstr` Ukrainian translation).
  - This chunk is heavily focused on operational diagnostics and CLI help text (domain lifecycle, storage/snapshots, migration, networking, auth/security, device hotplug).

- **Important symbols / configuration surfaced in this chunk**
  - Gettext structures and format markers: `msgid`, `msgstr`, `#, c-format`, positional placeholders like `%1$s`, `%2$d`.
  - Libvirt/QEMU constants and knobs visible in text:
    - Flags/options: `VIR_DOMAIN_AFFECT_CONFIG`, `VIR_DOMAIN_BLOCK_REBASE_RELATIVE`, `--wait`, `--abort`, `--active`.
    - XML paths/attrs: `/domain/os/type/@arch`, `<bandwidth classID>`, `<vlan trunk='yes|no'>`, `qemu:property`.
    - Feature gates: `vhostuser`, `iothread`, `dirty-ring`, `freePageReporting`, `io_uring`, snapshot mode constraints, CPU/topology checks.
  - Many virsh command descriptions and option semantics are translated here.

- **Dependencies implied by message surface**
  - Hypervisor/backends: QEMU, Xen, VirtualBox.
  - Storage/network stacks: RADOS/RBD, Gluster, iSCSI, dnsmasq, netlink, firewalld.
  - Security/auth: SASL, PolicyKit, TLS/x509, AppArmor, SSH/libssh.
  - System integration: udev, systemd-resolved, cgroups/BPF.

- **Integration role**
  - Central UX layer for errors/help across libvirt daemon and virsh client.
  - Supports validation feedback, event output, and troubleshooting paths without changing control flow.
  - Couples to many subsystems through shared message IDs, so translation consistency affects broad operator experience.

- **Risks in this chunk**
  - Placeholder integrity risk (`%1$s`, `%1$llu`, etc.): any mismatch can break formatting at runtime.
  - Terminology drift/inconsistency across repeated domains (snapshot/checkpoint, domain state, interface/network terms).
  - Mixed quality artifacts visible (e.g., awkward strings, possible typo/garbling near chunk boundary), suggesting potential fuzzies or stale translations.
  - Operational ambiguity risk: translated help text for safety-critical flags (migration/snapshot/delete) must remain precise.

- **Study notes**
  - This chunk can be indexed into themes for faster review:
    - Domain lifecycle/events/job states.
    - Disk/snapshot/blockjob/migration constraints.
    - Interface/network/filter/VLAN validation.
    - Auth/security/cert/secret handling.
    - Generic parser/argument/JSON/XML error patterns.
  - For verification passes, prioritize:
    - `c-format` entries with multiple positional specifiers.
    - Destructive-action help text (`delete`, `destroy`, `force`, migration flags).
    - Feature-gated messages tied to specific QEMU/libvirt capabilities.
