## `sources/virtualization-containers/libvirt/po/cs.po` (chunk `00004/00006`)

**Purpose**
- Czech gettext catalog entries (`msgid` → `msgstr`) for libvirt/virsh runtime messages.
- This chunk is heavily focused on operational errors, capability checks, migration/snapshot flows, device handling, and CLI help text.

**Important symbols/configuration in this chunk**
- Gettext structures: `msgid`, `msgstr`, `#, c-format`.
- Positional format placeholders that must stay intact: `%1$s`, `%2$d`, `%1$llu`, etc.
- Embedded technical tokens that must remain literal: XML snippets (`<domain>`, `<vlan>`, `<memory>`), CLI flags (`--timeout`, `--list`), constants (`VIR_DOMAIN_*`, `REMOTE_*`), protocol/device names (`vhostuser`, `iothread`, `qcow2`, `RBD`, `NBD`, `QEMU`, `libxenlight`).
- Some entries in this span appear untranslated (`msgstr ""`), indicating localization gaps.

**Dependencies**
- GNU gettext/msgfmt localization pipeline.
- Upstream libvirt source strings (virsh CLI, daemon, drivers like QEMU/Xen/LXC/network/storage/security layers).
- Runtime components referenced by messages: QEMU, Xen/libxenlight, dnsmasq, PolicyKit/SASL, libssh, RADOS/RBD, kernel/netlink/cgroup/BPF paths.

**Integration role**
- Supplies user-visible Czech diagnostics and command help for libvirt tools and services.
- Bridges low-level subsystem failures to operator-facing messages across virtualization, networking, storage, and migration workflows.
- Supports troubleshooting by preserving exact parameterized context (device IDs, paths, statuses, protocol names).

**Risks**
- Placeholder/order mismatches in `c-format` strings can cause broken output or runtime formatting issues.
- Untranslated/empty `msgstr` entries create mixed-language UX.
- Inconsistent terminology/capitalization can reduce clarity for operators.
- Literal tokens (XML, flags, constants) must not be “localized” incorrectly, or guidance becomes technically wrong.

**Study notes**
- This chunk is a strong index of libvirt feature surface: snapshots/checkpoints, live migration, hostdev/IOMMU, storage backends, guest-agent, network filters, and capability probing.
- For source research, cluster strings by prefix (`failed to`, `invalid`, `missing`, `migration`, `disk`, `domain`, `interface`) to map error pathways to subsystems.
- Track untranslated entries and `c-format` lines first; those are highest-impact for localization quality and correctness.
