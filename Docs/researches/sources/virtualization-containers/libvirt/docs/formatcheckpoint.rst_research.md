# Research: sources/virtualization-containers/libvirt/docs/formatcheckpoint.rst

Source group: `group-029535-2b8a3bfce432`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/docs/downloads.rst`
- **Purpose:** Central index of libvirt project modules, where to get releases/source, and how release/versioning/signing works.
- **Important symbols/config:** Module tables (core, bindings, integrations, testing, docs), release schedule policy, version semantics (`major/minor/micro`), stable branch naming (`vmajor.minor-maint`), GPG key fingerprints.
- **Dependencies:** External infra: `download.libvirt.org`, GitLab group, GitHub mirrors, language package registries (PyPI/CPAN/crates/pkg.go.dev), mailing list workflow.
- **Integration role:** Reference entrypoint for maintainers/users locating artifacts and understanding contribution/release channels.
- **Risks:** Operational docs can drift quickly (URLs, key rotations, cadence); mirror confusion (GitHub read-only for issues/PRs).
- **Study notes:** Treat this as policy + directory metadata, not API behavior; cross-check key and release details against current infra before automation.

## `sources/virtualization-containers/libvirt/docs/drivers.rst`
- **Purpose:** Top-level map of libvirt internal drivers, especially hypervisor drivers.
- **Important symbols/config:** Driver categories and URI-context linkage; hypervisor list (`qemu`, `xen`, `bhyve`, `ch`, etc.).
- **Dependencies:** Depends conceptually on URI handling (`uri.html`) and per-driver docs.
- **Integration role:** Navigation hub explaining API dispatch to backend drivers by connection URI.
- **Risks:** Can become stale as drivers are added/removed.
- **Study notes:** Use as a taxonomy index, then jump to driver-specific docs for real constraints.

## `sources/virtualization-containers/libvirt/docs/drvbhyve.rst`
- **Purpose:** Full operational guide for FreeBSD bhyve backend in libvirt.
- **Important symbols/config:** URIs (`bhyve:///system`, `bhyve+ssh://...`), required kernel modules (`vmm`, `if_tap`, `if_bridge`, `nmdm`), domain XML patterns, many `:since:` feature gates, bhyve XML namespace (`xmlns:bhyve`).
- **Dependencies:** FreeBSD bhyve capabilities/changesets, firmware/bootloader packages, libvirt storage/network/console subsystems.
- **Integration role:** Specifies how libvirt domain XML maps to bhyve CLI and feature support boundaries.
- **Risks:** Feature availability depends heavily on FreeBSD/bhyve version; unsupported passthrough/commandline extensions can break on upgrade; VNC password handling is weak.
- **Study notes:** Track per-feature minimum libvirt version and host bhyve capability; many runtime failures come from host/kernel mismatch rather than XML syntax.

## `sources/virtualization-containers/libvirt/docs/drvch.rst`
- **Purpose:** Intro and baseline config for Cloud Hypervisor driver.
- **Important symbols/config:** URIs (`ch:///session`, `ch:///system`), config file paths (`/etc/libvirt/ch.conf`, `$XDG_CONFIG_HOME/libvirt/ch/ch.conf`), virtio-only note, firmware reference (`hypervisor-fw`).
- **Dependencies:** KVM, cloud-hypervisor binary capabilities (including tap creation via `cap_net_admin`).
- **Integration role:** Defines libvirt-to-Cloud-Hypervisor minimum viable domain shape and session-first usage model.
- **Risks:** Early-stage driver with limited feature coverage; assuming non-virtio/legacy devices will fail.
- **Study notes:** Good candidate for modern cloud workloads with constrained device model expectations.

## `sources/virtualization-containers/libvirt/docs/drvesx.rst`
- **Purpose:** Detailed VMware ESX/ESXi/GSX/VPX client-side driver behavior.
- **Important symbols/config:** URI grammar and query params (`transport`, `no_verify`, `auto_answer`, `proxy`, `cacert`, `vcenter`, `legacy_uuid`), auth via `virConnectOpenAuth`, VMX conversion commands.
- **Dependencies:** VMware VI/vSphere SOAP APIs, libcurl TLS validation, vCenter for migration.
- **Integration role:** Bridges libvirt APIs/XML with VMware-managed infrastructure without libvirtd on ESX host.
- **Risks:** Certificate trust issues, unsupported remote transport schemes (`esx+ssh` etc), UUID behavior changes (`legacy_uuid` fallback), restricted-account uncertainty.
- **Study notes:** High-value section is URI/query semantics and troubleshooting matrix for connection failures.

## `sources/virtualization-containers/libvirt/docs/drvhyperv.rst`
- **Purpose:** Hyper-V driver overview and connection/auth requirements.
- **Important symbols/config:** URI format (`hyperv://...`), `transport=http|https`, WinRM Basic auth commands, version-number packing formula.
- **Dependencies:** WS-Management over WinRM, Hyper-V server auth settings.
- **Integration role:** Client-side control path for Hyper-V from libvirt.
- **Risks:** Basic auth only (security posture concern), HTTP unencrypted mode discouraged, version reporting appears unusual in `virsh`.
- **Study notes:** Distinguish transport setup problems from libvirt API problems; many issues are WinRM policy-side.

## `sources/virtualization-containers/libvirt/docs/drvlxc.rst`
- **Purpose:** Comprehensive Linux container driver design/ops/security guide.
- **Important symbols/config:** Required cgroups/controllers, namespaces, default mount/device model, env vars, `lxc:///system`, `lxc:namespace` extension, capability controls (`<capabilities policy=...>`).
- **Dependencies:** Linux namespaces/cgroups, init/systemd behavior, optional SELinux sVirt.
- **Integration role:** Explains libvirt-managed containers as first-class domains with virsh lifecycle and security/auditing hooks.
- **Risks:** Weak isolation if UID/GID mapping, net/filesystem isolation, and sVirt are not configured carefully; host socket exposure via shared mounts.
- **Study notes:** Security sections are critical; defaults can prioritize flexibility over hard isolation.

## `sources/virtualization-containers/libvirt/docs/drvnetwork.rst`
- **Purpose:** FreeBSD-specific note for network driver firewall anchoring.
- **Important symbols/config:** `pf` anchors (`libvirt*`) and sample `pf.conf`.
- **Dependencies:** FreeBSD pf firewall configuration.
- **Integration role:** Documents required host firewall plumbing for libvirt-managed network rules on FreeBSD.
- **Risks:** Manual pf anchor omission breaks libvirt networking behavior; manual edits in managed subanchors are ephemeral.
- **Study notes:** Very focused file; mainly operational prerequisite.

## `sources/virtualization-containers/libvirt/docs/drvnodedev.rst`
- **Purpose:** Host device (node device) discovery and virtual-device lifecycle management.
- **Important symbols/config:** virsh nodedev commands (`list/info/dumpxml/create/define/start/update/...`), capability taxonomy (`pci`, `virt_functions`, `phys_function`, `mdev_types`, `mdev`, `vpd`), udev backend note.
- **Dependencies:** Host sysfs/device frameworks (SR-IOV, mdev, VFIO, NPIV), kernel support, permissions.
- **Integration role:** Core bridge between host hardware inventory/capabilities and libvirt domain passthrough workflows.
- **Risks:** Device-driver bind/unbind complexity; privilege requirements; capability presence is hardware/vendor-specific.
- **Study notes:** XML capability structure is key for automation; mediated devices now support persistent definitions and updates.

## `sources/virtualization-containers/libvirt/docs/drvopenvz.rst`
- **Purpose:** OpenVZ container driver setup and usage notes.
- **Important symbols/config:** `openvz:///system` URI family, bridge prerequisites, `vznetaddbr`/`vznet.conf`, VEID/domain name coupling.
- **Dependencies:** OpenVZ-enabled kernel + userspace tools, host bridge config.
- **Integration role:** Legacy container backend integration into libvirt domain model.
- **Risks:** Tight assumptions (VEID naming, older OpenVZ versions); networking setup is host-admin-sensitive.
- **Study notes:** Useful mostly for legacy environments; validate script/config availability before attempting domain creation.

## `sources/virtualization-containers/libvirt/docs/drvqemu.rst`
- **Purpose:** Primary QEMU/KVM/HVF driver reference, including security and advanced feature controls.
- **Important symbols/config:** URI variants (`session/system/embed`), config paths (`qemu.conf`), embedded mode root tree, security layers (uid/gid, SELinux/AppArmor, cgroups ACL), qemu namespace extensions (`qemu:commandline`, `qemu:capabilities`, `qemu:override`, `qemu:deprecation`).
- **Dependencies:** QEMU binaries, KVM `/dev/kvm`, HVF probe, host LSM/cgroup environment.
- **Integration role:** Main virtualization backend documentation and policy boundary for most libvirt deployments.
- **Risks:** Unsupported passthrough/override features can taint/break domains on upgrade; migration compatibility is fragile under host-model/passthrough CPU modes.
- **Study notes:** Migration CPU compatibility section is operationally critical; embedded mode has threading/event-loop caveats.

## `sources/virtualization-containers/libvirt/docs/drvsecret.rst`
- **Purpose:** Secret driver usage and embedded mode behavior.
- **Important symbols/config:** URI family (`secret:///session|system|embed`), embedded root directory layout (`etc/secrets`, `run/secrets`), link to secret encryption docs.
- **Dependencies:** Stateful drivers that consume secrets (commonly QEMU storage/network auth paths).
- **Integration role:** Shared secret storage/retrieval service for other libvirt components.
- **Risks:** Embedded mode lifecycle cleanup is caller responsibility; sensitive data handling needs careful file lifecycle controls.
- **Study notes:** Pair embedded secret driver with embedded hypervisor drivers for in-process workflows.

## `sources/virtualization-containers/libvirt/docs/drvtest.rst`
- **Purpose:** Mock driver for testing libvirt clients.
- **Important symbols/config:** `test:///default` and custom-config URI path semantics.
- **Dependencies:** None external; in-memory state plus optional config file.
- **Integration role:** Deterministic fake backend for API/tool testing.
- **Risks:** Behavior differs from real hypervisors; overreliance can hide production integration issues.
- **Study notes:** Best for client logic/unit tests, not performance or real-device behavior validation.

## `sources/virtualization-containers/libvirt/docs/drvvbox.rst`
- **Purpose:** VirtualBox driver scope, URI usage, and sample domain XML.
- **Important symbols/config:** `vbox:///session` URI family, daemonization/licensing note (libvirtd mediation since 1.0.6), rich sample device configuration.
- **Dependencies:** VirtualBox runtime and libvirtd support; platform limitations noted for Windows.
- **Integration role:** Session-scoped virtualization backend for VirtualBox ecosystems.
- **Risks:** Cross-platform expectations may fail (Windows note); feature parity depends on VirtualBox version.
- **Study notes:** Sample XML illustrates broad device mapping patterns specific to vbox backend.

## `sources/virtualization-containers/libvirt/docs/drvvirtuozzo.rst`
- **Purpose:** Virtuozzo driver basics and example VM definition.
- **Important symbols/config:** `vz:///system` URI family, requirement for at least one disk in new domains.
- **Dependencies:** Virtuozzo platform/version support.
- **Integration role:** Vendor-specific backend integration under libvirt.
- **Risks:** Minimal docs imply hidden constraints; storage path semantics are important for provisioning location.
- **Study notes:** Start from provided minimal XML; verify driver-specific defaults in practice.

## `sources/virtualization-containers/libvirt/docs/drvvmware.rst`
- **Purpose:** VMware Workstation/Player/Fusion driver overview using VIX/vmrun.
- **Important symbols/config:** URI schemes (`vmwareplayer`, `vmwarews`, `vmwarefusion`) and session model.
- **Dependencies:** VMware VIX API + `vmrun` utility.
- **Integration role:** Desktop VMware family integration (not ESX/vCenter path).
- **Risks:** Dependency on legacy VIX ecosystem; compatibility is bounded by VMware/VIX support matrix.
- **Study notes:** Distinguish this driver from `drvesx.rst` (different stack/API and deployment assumptions).

## `sources/virtualization-containers/libvirt/docs/drvxen.rst`
- **Purpose:** Xen libxl driver documentation, conversion flows, and XML examples.
- **Important symbols/config:** `xen:///system` URI family, config file (`/etc/libvirt/libxl.conf`), native formats (`xen-xm`, `xen-xl`, removed `xen-sxpr`), xen namespace passthrough (`xmlns:xen`).
- **Dependencies:** Xen host with libxl toolstack.
- **Integration role:** Maps libvirt domain model to modern Xen management and legacy config interoperability.
- **Risks:** Legacy format/tooling deprecations; passthrough commandline can create unsupported/fragile configs.
- **Study notes:** Conversion commands are key for migration from legacy Xen configs.

## `sources/virtualization-containers/libvirt/docs/errors.rst`
- **Purpose:** Library-wide error-handling semantics and callback precedence.
- **Important symbols/config:** `virSetErrorFunc`, `virConnSetErrorFunc`, `virGetLastError`, `virConnGetLastError`, `virDefaultErrorFunc`, `virError` fields.
- **Dependencies:** Connection-scoped vs global error state, thread-awareness in clients.
- **Integration role:** Core guidance for robust libvirt client error handling across sync/callback/async styles.
- **Risks:** Misusing global error state in multithreaded code; ignoring reset/retrieval sequencing.
- **Study notes:** Callback order and connection association rules are the practical heart of this doc.

## `sources/virtualization-containers/libvirt/docs/favicon-16x16.png`
- **Purpose:** 16x16 favicon raster asset for docs/site branding.
- **Important symbols/config:** PNG with small indexed palette; not code/config.
- **Dependencies:** Web/doc tooling that serves static icon assets.
- **Integration role:** UI identity artifact referenced by generated docs/pages.
- **Risks:** Binary asset corruption or mismatch with other favicon sizes.
- **Study notes:** Track together with 32x32 and `.ico` for consistent browser behavior.

## `sources/virtualization-containers/libvirt/docs/favicon-32x32.png`
- **Purpose:** 32x32 favicon raster asset.
- **Important symbols/config:** PNG binary; larger companion to 16x16 icon.
- **Dependencies:** Static site/documentation packaging.
- **Integration role:** Higher-resolution favicon for UI contexts needing larger icon.
- **Risks:** Inconsistent visual updates if only one size is changed.
- **Study notes:** Keep synchronized with other favicon variants.

## `sources/virtualization-containers/libvirt/docs/favicon.ico`
- **Purpose:** Multi-resolution ICO favicon container for broad browser compatibility.
- **Important symbols/config:** ICO bundle (contains multiple icon sizes/bitmaps).
- **Dependencies:** Browser favicon loading behavior and doc web root placement.
- **Integration role:** Legacy/common favicon endpoint.
- **Risks:** Binary merge conflicts likely; difficult manual diffing.
- **Study notes:** Prefer regenerating from source artwork when updating branding.

## `sources/virtualization-containers/libvirt/docs/firewall.rst`
- **Purpose:** Deep explanation of libvirt virtual networking and nwfilter firewall rule mechanics.
- **Important symbols/config:** Network modes (`isolated`, `nat`, `routed`), iptables/ebtables chain patterns, firewalld `libvirt` zone behavior, nwfilter XML model (`filter`, `rule`, `filterref`, protocol elements).
- **Dependencies:** iptables/ebtables/ip6tables, firewalld backend behavior, libpcap learning mode.
- **Integration role:** Connects virtual network driver and nwfilter driver to host firewall state.
- **Risks:** Host firewall restarts can wipe rules; rule duplication impacts scale; learning mode is weaker than explicit IP pinning.
- **Study notes:** Useful for troubleshooting packet flow and understanding how libvirt segregates its chains from admin rules.

## `sources/virtualization-containers/libvirt/docs/format.rst`
- **Purpose:** Index of libvirt XML object schemas and validation entrypoint.
- **Important symbols/config:** Links to domain/network/storage/etc formats; `virt-xml-validate` usage.
- **Dependencies:** Relax-NG schemas installed locally.
- **Integration role:** Schema discovery and pre-flight validation gateway for all XML-managed objects.
- **Risks:** Assuming schema validation equals runtime support (feature may still depend on backend/version).
- **Study notes:** Use `virt-xml-validate` early in tooling pipelines.

## `sources/virtualization-containers/libvirt/docs/formatbackup.rst`
- **Purpose:** XML contract for `virDomainBackupBegin()` full/incremental backup workflows.
- **Important symbols/config:** `domainbackup` with `mode` (`push`/`pull`), `incremental`, `server`, `disks/disk`, `target`, `scratch`, per-disk overrides (`backupmode`, `exportname`, `exportbitmap`), fd transport support.
- **Dependencies:** Hypervisor backup implementation (notably QEMU), NBD ecosystem for pull mode, checkpoint integration.
- **Integration role:** Orchestrates backup job definition across disk-level policy and transport endpoints.
- **Risks:** Pull mode scratch sizing/lifecycle complexity; format/location mismatch can break jobs; incremental correctness tied to checkpoint lineage.
- **Study notes:** Distinguish output XML (resolved defaults/indexes) from input intent; monitor with `virDomainBackupGetXMLDesc()`.

## `sources/virtualization-containers/libvirt/docs/formatcaps.rst`
- **Purpose:** Schema and semantics for `virConnectGetCapabilities()` XML.
- **Important symbols/config:** `capabilities/host/guest` structure, host CPU baseline+features model, topology/cells/cpus, secmodel, guest `features` flags.
- **Dependencies:** Hypervisor-reported capabilities, host kernel/firmware/cpu exposure.
- **Integration role:** Capability discovery layer for management software planning guest definitions.
- **Risks:** Misreading host CPU model as literal hardware identity; capabilities differ from domain-capabilities precision for CPU config.
- **Study notes:** Use this for high-level support matrix; combine with domain capabilities for actionable VM config decisions.

## `sources/virtualization-containers/libvirt/docs/formatcheckpoint.rst`
- **Purpose:** XML definition for disk checkpoints enabling incremental backup workflows.
- **Important symbols/config:** `domaincheckpoint` elements (`name`, `description`, `disks/disk`, `creationTime`, `parent`, `domain`), `checkpoint='bitmap|no'`, bitmap naming, redefine semantics.
- **Dependencies:** Primarily QEMU qcow2 bitmap support for current incremental path; backup APIs.
- **Integration role:** State anchor linking full and incremental backups and tracking changed blocks.
- **Risks:** Unsupported disk formats/external snapshot interactions can block checkpoint creation; stale lineage breaks incremental restore assumptions.
- **Study notes:** Parent chain and per-disk participation are key for backup graph correctness.

