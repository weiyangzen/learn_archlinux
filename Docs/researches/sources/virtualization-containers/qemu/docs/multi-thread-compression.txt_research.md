# Research: sources/virtualization-containers/qemu/docs/multi-thread-compression.txt

Source group: `group-036161-557ba61aa559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/docs/block-replication.txt`
- **Purpose:** Design/operation doc for QEMU block replication used by COLO continuous checkpointing and FT/HA failover.
- **Important symbols/config:** `replication` filter driver modes (`primary`/`secondary`), `active-disk`, auto `hidden-disk`, NBD client/server wiring, `quorum`, `blockdev-backup sync=none`, lifecycle APIs `replication_start_all()`, `replication_do_checkpoint_all()`, `replication_get_error_all()`, `replication_stop_all()`.
- **Dependencies:** QEMU block graph features (quorum/filter/backup), embedded NBD, migration/checkpoint thread with I/O mutex, COLO framework.
- **Integration role:** Disk-state counterpart to VM-state checkpointing; forwards primary writes speculatively to secondary while buffering original/secondary-overwrite data until checkpoint/failover decisions.
- **Risks:** Ordering mistakes (secondary must start first), size mismatches across active/hidden/target disks, failover cleanup gaps (`x-blockdev-change` + `drive_del`), internal error classes delegated to FT/HA manager.
- **Study notes:** Track the 7 failure categories and who handles each; pay attention to “speculative write-through + COW buffer” semantics since correctness depends on drop/flush timing at checkpoint/failover.

## FILE: `sources/virtualization-containers/qemu/docs/bypass-iommu.txt`
- **Purpose:** Describes per-host-bridge IOMMU bypass so some devices bypass vIOMMU while others still use it.
- **Important symbols/config:** `bypass_iommu` on `pxb-pcie`; machine-level `default_bus_bypass_iommu` (only `q35` x86 and `virt` AArch64).
- **Dependencies:** Presence of a virtual IOMMU (`intel-iommu`, `AMD IOMMU`, Arm `smmuv3`); PCI host bridge traversal logic and RID/DMAR mapping generation.
- **Integration role:** Enables mixed trust/perf layouts (e.g., no-iommu passthrough plus protected devices in same VM).
- **Risks:** Explicit security warning: bypassed devices lose DMA isolation and can issue malicious DMA.
- **Study notes:** Implementation touches address-space selection and architecture-specific IOMMU table construction; default remains non-bypass unless set.

## FILE: `sources/virtualization-containers/qemu/docs/colo-proxy.txt`
- **Purpose:** COLO network proxy design for packet comparison and checkpoint trigger optimization.
- **Important symbols/config:** `filter-mirror`, `filter-redirector`, `colo-compare`, `filter-rewriter`; chardev socket mesh (`mirror`, `compare*`, `compare_out`); optional `vnet_hdr_support`.
- **Dependencies:** QEMU netfilter framework, TCP seq/ack rewriting path, COLO-frame and block replication.
- **Integration role:** Keeps secondary network path active, compares primary/secondary egress packets, and decides “forward vs checkpoint”.
- **Risks:** Startup ordering requirement (primary first for socket servers), only TCP rewrite support, miswiring chardev/filter directions (`rx/tx/all`) can break correctness.
- **Study notes:** Understand packet routes separately for guest receive and guest send paths; compare logic queues and releases/drops packets conditionally.

## FILE: `sources/virtualization-containers/qemu/docs/conf.py`
- **Purpose:** Central Sphinx config used both per-manual and top-level docs builds.
- **Important symbols/config:** `needs_sphinx='3.4.3'`; extensions (`depfile`, `hxtool`, `kerneldoc`, `qapi_domain`, `qapidoc`, `qmp_lexer`, plus `dbusdoc`/`fakedbusdoc` by Sphinx version); dynamic `version/release` from `../VERSION`; generated substitutions (`CONFDIR`, machine deprecation/deletion versions); RTD theme and HTML context.
- **Dependencies:** Python modules (`sphinx`, `sphinx_rtd_theme`), local QEMU doc extensions in `docs/sphinx`, scripts path (`../scripts`), `defs.rst.inc`.
- **Integration role:** Defines cross-manual behavior (roles, indices, manpage outputs, theme, JS/CSS, qapi namespaces/fields) and ties doc text to project version policy.
- **Risks:** Missing `sphinx_rtd_theme` raises `ConfigError`; version parsing assumes semver triplet; stale constants must track board deprecation constants in C headers.
- **Study notes:** Key coupling points are `rst_epilog` injection and machine-version threshold math (`major/minor/micro` plus dev-snapshot adjustment).

## FILE: `sources/virtualization-containers/qemu/docs/defs.rst.inc`
- **Purpose:** Global rST substitutions injected into every docs page via `conf.py`.
- **Important symbols/config:** `|qemu_system|`, `|qemu_system_x86|`, `|I2C|`, `|I2S|`.
- **Dependencies:** Included by `conf.py` into `rst_epilog`.
- **Integration role:** Provides consistent token expansion across manuals and avoids repeated literal formatting.
- **Risks:** Misformatting here propagates globally; comments note manpage rendering sensitivity for parsed-literal usage.
- **Study notes:** Small file but high blast radius due to universal inclusion.

## FILE: `sources/virtualization-containers/qemu/docs/glossary.rst`
- **Purpose:** Canonical glossary of QEMU developer/user terms and acronyms.
- **Important symbols/config:** Anchors (`.. _guest:`, `.. _host:`, `.. _machine:`, etc.) and many cross-references to other docs sections.
- **Dependencies:** Sphinx cross-reference targets throughout docs tree.
- **Integration role:** Shared terminology baseline for manuals (guest/host/target, TCG, QOM, migration, etc.).
- **Risks:** Terminology drift can cause ambiguous guidance (notably “target” dual meaning); broken links if anchors/pages move.
- **Study notes:** Useful orientation file before subsystem deep dives; especially for newcomers to QEMU-specific vocabulary.

## FILE: `sources/virtualization-containers/qemu/docs/igd-assign.txt`
- **Purpose:** Detailed guidance for Intel IGD passthrough with `vfio-pci`, including legacy and UEFI/GOP paths.
- **Important symbols/config:** `x-igd-opregion`, `x-igd-lpc`, `x-igd-legacy-mode`, `x-igd-gms`, `x-vga`; required conditions table (#1–#6); fw_cfg entries `etc/igd-opregion`, `etc/igd-bdsm-size`.
- **Dependencies:** Host firmware behavior, i915/vfio binding strategy, machine type constraints (notably `i440fx` for LPC ID copy), guest firmware support (SeaBIOS, custom OVMF DXE chain).
- **Integration role:** Bridges QEMU device model and firmware responsibilities to satisfy IGD-specific OpRegion/DSM/BDSM expectations.
- **Risks:** Host driver rebinding faults, framebuffer ownership conflicts (`vesafb`/`efifb`), DMAR warnings interpretation, analog VGA compatibility issues, potential guest corruption from bad DSM/label handling.
- **Study notes:** Distinguish “auto legacy mode” vs forced `x-igd-legacy-mode=on`; firmware integration is the hardest practical dependency.

## FILE: `sources/virtualization-containers/qemu/docs/image-fuzzer.txt`
- **Purpose:** Spec and architecture for image fuzzing of `qemu-img`/`qemu-io` with structurally valid but field-corrupted images.
- **Important symbols/config:** Runner args `--seed`, `--config`, `--command`; alias variables `$test_img/$off/$len`; generator API `create_image(...)`; qcow2 modules `fuzz.py` and `layout.py`.
- **Dependencies:** Python runtime (legacy target 2.4–2.7), SUT binaries availability, environment setup for core dumps, optional backing-file creation.
- **Integration role:** Regression-friendly fuzz harness with reproducibility via seed/action vector and artifact collection.
- **Risks:** Legacy Python requirement, incomplete command/environment setup can reduce crash triage quality, generator must avoid changing global RNG semantics expected by runner.
- **Study notes:** Conceptual model is “template + action pool/vector + seed”; config supports both broad random fuzz and deterministic field-focused regression tests.

## FILE: `sources/virtualization-containers/qemu/docs/index.rst`
- **Purpose:** Root Sphinx toctree entry for QEMU documentation.
- **Important symbols/config:** Toctree includes `about/system/user/tools/interop/specs/devel/glossary`.
- **Dependencies:** Presence of referenced subtree `index` files and glossary.
- **Integration role:** Defines docs navigation hierarchy and entry point.
- **Risks:** Broken/renamed child docs break top-level build.
- **Study notes:** Minimal but authoritative for documentation structure.

## FILE: `sources/virtualization-containers/qemu/docs/memory-hotplug.txt`
- **Purpose:** User how-to for RAM hotplug/hot-unplug via `pc-dimm`.
- **Important symbols/config:** `-m size,slots=n,maxmem=size`; monitor commands `object_add`, `device_add`, `device_del`, `object_del`; backends `memory-backend-ram` and `memory-backend-file`.
- **Dependencies:** Guest OS hotplug support; backend resources (e.g., hugetlbfs paths) and correct slot/maxmem planning.
- **Integration role:** Operational interface for dynamic memory provisioning and reclamation.
- **Risks:** Deleting backend before successful device removal, misconfigured slots/maxmem caps, guest support gaps.
- **Study notes:** Understand separation between backend object lifecycle and front-end DIMM device lifecycle.

## FILE: `sources/virtualization-containers/qemu/docs/meson.build`
- **Purpose:** Meson logic for docs build/test/install targets.
- **Important symbols/config:** `sphinx_build` discovery, `SPHINX_ARGS`, `build_docs` probe run, `-W` and `kerneldoc_werror`, manual/manpage custom targets, alias targets (`sphinxdocs`, `html`, `man`), QAPI schema regression tests.
- **Dependencies:** Python Sphinx toolchain, meson options (`docs`, `werror`, `pkgversion`), feature flags (`have_ga`, `have_tools`, etc.).
- **Integration role:** Build-system gate that conditionally enables docs and installs generated HTML/manpages.
- **Risks:** Silent doc skip when optional docs dependencies missing (unless docs option forced), tool/version mismatch causes disabled docs path.
- **Study notes:** Probe builds a temporary tiny Sphinx project with QEMU `conf.py` to validate minimum requirements.

## FILE: `sources/virtualization-containers/qemu/docs/multi-thread-compression.txt`
- **Purpose:** Explains multi-threaded compression/decompression in live migration.
- **Important symbols/config:** Migration capability `compress`; parameters `compress-threads`, `decompress-threads`, `compress-level` (0–9).
- **Dependencies:** Source/destination QEMU support and sufficient CPU headroom; zlib behavior assumptions.
- **Integration role:** Bandwidth-vs-CPU tradeoff control in migration pipeline to reduce transferred RAM and downtime.
- **Risks:** Can hurt total time under CPU contention; stale performance numbers/environment are illustrative only.
- **Study notes:** Rule-of-thumb from doc: compression threads about 4x decompression threads (if CPUs comparable).

## FILE: `sources/virtualization-containers/qemu/docs/multiseat.txt`
- **Purpose:** Practical multiseat/multihead setup guide for QEMU UI and guest seat assignment.
- **Important symbols/config:** Extra seat via `pci-bridge`/`secondary-vga` + input devices with `display=video.2`; alternative virtio input; VNC per-seat displays with `-display ... ,display=video.2`; guest udev rules for seat tagging.
- **Dependencies:** UI backend support (sdl2/gtk/vnc), guest Linux/systemd/loginctl and kernel features, optionally `pci-bridge-seat`.
- **Integration role:** Demonstrates end-to-end host/guest configuration for routed input and separate displays.
- **Risks:** Spice limitation for multiseat input source handling; guest rule mismatch prevents second seat creation.
- **Study notes:** `pci-bridge-seat` simplifies udev matching by stable vendor/device IDs.

## FILE: `sources/virtualization-containers/qemu/docs/nvdimm.txt`
- **Purpose:** Usage and caveats for virtual NVDIMM (persistent-memory mode).
- **Important symbols/config:** `-machine ...,nvdimm=on`; `memory-backend-file/ram`; `-device nvdimm` options `unarmed`, `label-size`; backend options `share`, `readonly`, `align`, `pmem`; machine option `nvdimm-persistence={mem-ctrl|cpu}`.
- **Dependencies:** Guest NFIT driver support, backend type (DAX device/file for persistence guarantees), host kernel MAP_SYNC support, optional libpmem build support.
- **Integration role:** Maps host-backed persistent memory semantics into guest ACPI/NFIT model with hotplug support.
- **Risks:** Historical file-size/alignment behavior across versions, label area consuming tail of backend file, false persistence assumptions if non-DAX or missing MAP_SYNC/pmem/share.
- **Study notes:** Distinguish “guest-visible NVDIMM” from “true crash persistence guarantees”; `unarmed=on` is recommended for non-persistent backends.

## FILE: `sources/virtualization-containers/qemu/docs/pci_expander_bridge.txt`
- **Purpose:** Documents PXB as extra lightweight host bridge on i440fx to create multiple PCI root buses.
- **Important symbols/config:** `-device pxb,...,bus=pci.0,bus_nr=...,numa_node=...`; internal types `TYPE_PXB_HOST`, `TYPE_PXB_DEVICE`, auto `TYPE_PCI_BRIDGE_DEV`.
- **Dependencies:** i440fx machine model; root bus placement requirement.
- **Integration role:** Enables NUMA-aware placement and expanded hierarchy for passthrough/device topology modeling.
- **Risks:** Must explicitly set `bus=pci.0` to avoid invalid auto-placement; bus numbering/resource planning still required.
- **Study notes:** PXB bus is treated as primary bus (not classic bridge secondary bus semantics).

## FILE: `sources/virtualization-containers/qemu/docs/pcie.txt`
- **Purpose:** Best-practice guide for PCIe/PCI topology on `q35` (x86) and `virt` (AArch64).
- **Important symbols/config:** Recommended use of `pcie-root-port`, `pcie-pci-bridge`, `pxb-pcie`; warnings about integrated endpoints, IO space scarcity, bus-number budgeting, hotplug planning.
- **Dependencies:** Firmware resource allocation behavior (SeaBIOS/OVMF), machine-type PCIe support.
- **Integration role:** Architecture-level policy for stable, scalable device layouts and hotplug compatibility.
- **Risks:** IO port exhaustion when using IO-BAR-heavy PCIe hierarchies; bus-number starvation (single 0..255 domain) especially with deep switch topologies.
- **Study notes:** Core doctrine: separate PCIe and legacy PCI hierarchies; keep PCIe hierarchy flat and pre-plan root ports for hotplug.

## FILE: `sources/virtualization-containers/qemu/docs/pcie_pci_bridge.txt`
- **Purpose:** Describes generic `pcie-pci-bridge` replacing old DMI-to-PCI bridge model.
- **Important symbols/config:** Root-port vendor capability fields (`bus_res`, `io`, `mem`, `mem_pref_{32,64}`), root-port `bus-reserve` property for bridge hotplug.
- **Dependencies:** SeaBIOS support for extra bus reservation, guest OS hotplug behavior, SHPC controller behavior.
- **Integration role:** Cross-platform legacy PCI hierarchy under PCIe with bridge/device hotplug support.
- **Risks:** Hotplug bridge only works on root ports with reserved buses; older Windows and some Linux setups have bridge hotplug limitations unless kernel/MSI conditions are met.
- **Study notes:** Distinguish two levels: hotplugging the bridge itself vs hotplugging PCI devices behind the bridge.

## FILE: `sources/virtualization-containers/qemu/docs/pcie_sriov.txt`
- **Purpose:** Developer guide for implementing SR-IOV in emulated PCIe devices.
- **Important symbols/config:** PF init flow (`pcie_endpoint_cap_init`, optional `pcie_ari_init`, `pcie_sriov_pf_init`, `pcie_sriov_pf_init_vf_bar`, `pcie_sriov_pf_exit`); VF BAR registration with `pci_register_bar`.
- **Dependencies:** PCIe capability plumbing, ARI for >7 functions scenarios, guest driver support (sysfs `sriov_numvfs` or module params).
- **Integration role:** Provides reusable framework for PF/VF emulation and VF BAR address calculations.
- **Risks:** Incorrect function offset/stride/ARI assumptions lead to invalid VF enumeration; standard requirement to disable VFs before changing VF count is enforced.
- **Study notes:** Conceptual split is PF control-plane + VF data-plane devices with properties derived from PF SR-IOV capability.

## FILE: `sources/virtualization-containers/qemu/docs/qcow2-cache.txt`
- **Purpose:** Explains qcow2 L2/refcount caches and tuning formulas.
- **Important symbols/config:** Cache knobs `l2-cache-size`, `refcount-cache-size`, `cache-size`, `l2-cache-entry-size`, `cache-clean-interval`; formulas relating cache bytes to covered disk size; extended L2 entry adjustment.
- **Dependencies:** qcow2 metadata structure (cluster size, refcount bits), platform behavior (Linux supports MADV_DONTNEED cleanup path).
- **Integration role:** Performance/memory tuning guidance for qcow2-heavy deployments.
- **Risks:** Mis-sized caches hurt performance; non-Linux lower defaults and no cleanup feature; assumptions differ for extended L2 entries (needs 2x L2 metadata).
- **Study notes:** Refcount cache usually less critical than L2 cache unless heavy internal snapshot workloads.

## FILE: `sources/virtualization-containers/qemu/docs/qdev-device-use.txt`
- **Purpose:** Migration guide from legacy CLI options to modern `-device`/`-drive`/`-chardev` usage.
- **Important symbols/config:** Bus/address property mappings per bus type; old-to-new mappings for block, char, net, graphics, audio, USB, watchdog, host assignment; default-device suppression behavior and `-nodefaults`.
- **Dependencies:** QOM/qdev bus model, machine-type-specific defaults, per-device option support.
- **Integration role:** Canonical translation reference for command-line modernization and explicit topology definition.
- **Risks:** Some paths historically unavailable/buggy; subtle defaults (e.g., default NIC suppression behavior) can surprise migrations.
- **Study notes:** Important conceptual split: host backend object vs guest frontend device, especially for block and char devices.

## FILE: `sources/virtualization-containers/qemu/docs/qemu-option-trace.rst.inc`
- **Purpose:** rST include documenting `-trace` option semantics.
- **Important symbols/config:** `enable=PATTERN`, `events=FILE`, `file=FILE`, `-trace help`.
- **Dependencies:** Tracing backend support at build time (`simple`, `log`, `ftrace`; `file=` only for `simple`).
- **Integration role:** Shared option fragment inserted into broader CLI docs.
- **Risks:** Users may configure unsupported trace options when backend not compiled in.
- **Study notes:** Event files allow glob patterns and one entry per line from `trace-events-all`.

## FILE: `sources/virtualization-containers/qemu/docs/qemupciserial.inf`
- **Purpose:** Windows INF mapping QEMU PCI serial device IDs to built-in `serial.sys`.
- **Important symbols/config:** PCI IDs `VEN_1B36&DEV_0002/0003/0004` for 1x/2x/4x cards; manufacturer sections for `NTx86` and `NTAMD64`; child resource maps and `*PNP0501` IDs.
- **Dependencies:** Windows INF install flow and `mf.inf` include/needs sections.
- **Integration role:** Enables proper Windows device-manager recognition and driver binding for emulated QEMU PCI serial cards.
- **Risks:** Stale device IDs or resource maps would break plug-and-play matching.
- **Study notes:** It is metadata-only; serial driver is native Windows component.

## FILE: `sources/virtualization-containers/qemu/docs/rdma.txt`
- **Purpose:** Spec for RDMA live migration transport/protocol and operational tuning.
- **Important symbols/config:** Capabilities (`rdma-pin-all`), bandwidth param (`max-bandwidth`), URI `rdma:host:port`; protocol version/flags in RDMA private data; control-message header (`Length`, `Type`, `Repeat`); command types 2..12.
- **Dependencies:** OFED stack (`librdmacm`, `libibverbs`), pinned/registered memory, CQ/RQ flow control, QEMU migration core.
- **Integration role:** Hybrid transport: RAM pages via RDMA writes; control/state via SEND-message protocol over “control channel”.
- **Risks:** Memory pinning pressure and mlock/cgroup limits can abort migration; any single message failure aborts entire migration; large-VM pin-all startup cost.
- **Study notes:** Critical to understand READY handshake pattern and dynamic registration/unregistration command flow for chunked memory transfer.

## FILE: `sources/virtualization-containers/qemu/docs/requirements.txt`
- **Purpose:** ReadTheDocs Python dependency pinning for docs.
- **Important symbols/config:** `sphinx==6.2.1`, `sphinx_rtd_theme==1.2.2`.
- **Dependencies:** Should match `pythondeps.toml` “installed” set.
- **Integration role:** Reproducible hosted documentation builds.
- **Risks:** Drift from Meson/conf expectations can cause build inconsistencies between local and RTD.
- **Study notes:** Tight pins reduce variation but require periodic coordinated updates.

## FILE: `sources/virtualization-containers/qemu/docs/spice-port-fqdn.txt`
- **Purpose:** Reserved reverse-FQDN names for Spice port channels used by QEMU.
- **Important symbols/config:** `org.qemu.monitor.hmp.0`, `org.qemu.monitor.qmp.0`, `org.qemu.console.serial.0`, `org.qemu.console.debug.0`.
- **Dependencies:** Spice client/server handling of named channels.
- **Integration role:** Standard naming contract so clients can identify channel semantics.
- **Risks:** Name collisions or misuse can confuse client-side routing/UX.
- **Study notes:** Small registry-like doc; effectively an interface namespace reservation.

## FILE: `sources/virtualization-containers/qemu/docs/throttle.txt`
- **Purpose:** Detailed guide to QEMU I/O throttling infrastructure and APIs.
- **Important symbols/config:** Drive/QMP limits for `iops*`/`bps*`, burst knobs `*-max` and `*-max-length`, `iops-size`, grouping via `throttling.group`, `throttle-group` QOM object and `throttle` block filter.
- **Dependencies:** `throttle.c` leaky-bucket implementation, block layer and QMP (`block_set_io_throttle`, `object-add`, `blockdev-add`, `qom-set`).
- **Integration role:** Enforces per-device and shared-group QoS, including graph-level filtering for complex policy composition.
- **Risks:** Group updates are shared and “last write wins”; misconfigured totals vs read/write exclusivity invalid; unstable `x-` CLI properties for throttle-group limits.
- **Study notes:** Algorithm model is “leaky bucket as meter”; bursts consume accumulated credit and recover during under-utilization.

## FILE: `sources/virtualization-containers/qemu/docs/xen-save-devices-state.txt`
- **Purpose:** Describes `xen-save-devices-state` QMP command and resulting binary format.
- **Important symbols/config:** Header magic/version, repeated per-device `QEMU_VM_SECTION_FULL` records (`section_id`, `idstr`, `instance_id`, `version_id`, device payload), terminator `QEMU_VM_EOF`.
- **Dependencies:** QEMU migration savevm machinery and device-specific state serializers.
- **Integration role:** Device-state-only snapshot path (without RAM/block data), complementary to full migration.
- **Risks:** Format consumers must parse big-endian fields correctly; incomplete state expectations if used outside intended Xen workflows.
- **Study notes:** Useful for understanding savevm section framing independent of full migration stream.

