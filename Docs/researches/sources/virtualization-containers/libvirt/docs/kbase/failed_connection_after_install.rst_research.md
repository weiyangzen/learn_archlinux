# Research: sources/virtualization-containers/libvirt/docs/kbase/failed_connection_after_install.rst

Source group: `group-029550-c7e4b0fb78c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/docs/kbase/backing_chains.rst`
- **Purpose:** Explains how libvirt models/manages disk backing chains (mostly QEMU) and how misconfigured chains break startup, security labeling, and snapshot/backup operations.
- **Important symbols/config:** `<backingStore>`, terminating `<backingStore/>`, explicit `<format type=...>`, `backingStoreInput` capability, `qemu-img create -F`, `qemu-img rebase -F`.
- **Dependencies:** QEMU image metadata semantics (`backing file`, `backing file format`), libvirt XML parsing/probing, host security setup.
- **Integration role:** Foundational reference for snapshot, backup, and block commit docs; drives safe chain creation and repair workflows.
- **Risks:** Format probing is security-sensitive; relative backing paths break after moves; incomplete chain detection with unsupported network storage.
- **Study notes:** Prefer explicit chain metadata in XML or image headers; use `qemu-img info` to verify `backing file format` exists before operations.

## `sources/virtualization-containers/libvirt/docs/kbase/debuglogs.rst`
- **Purpose:** Operational guide for collecting libvirt debug logs for bug reporting.
- **Important symbols/config:** `virt-admin daemon-log-outputs`, `daemon-log-filters`, `daemon-timeout --timeout 0`; config keys `log_filters`, `log_outputs`; env vars `LIBVIRT_LOG_OUTPUTS`, `LIBVIRT_LOG_FILTERS`.
- **Dependencies:** Daemon topology (modular `virtqemud` vs monolithic `libvirtd`), system/session URI, journald/syslog/file sinks.
- **Integration role:** Standardizes reproducible diagnostics and attachment checklist (daemon logs, domain logs, `virsh dumpxml`, core backtrace).
- **Risks:** Journald throttling can hide logs; runtime settings vanish on daemon timeout/restart; logs may expose sensitive infra data (incl. VNC/SPICE passwords).
- **Study notes:** Keep “more logs than less”; capture original filter/output settings for rollback after debugging.

## `sources/virtualization-containers/libvirt/docs/kbase/domainstatecapture.rst`
- **Purpose:** Compares domain state capture APIs and trade-offs (memory vs disk, consistency, downtime, incremental/full).
- **Important symbols/config:** `virDomainManagedSave`, `virDomainSave`, `virDomainSnapshotCreateXML`, `virDomainFSFreeze/FSThaw`, `virDomainCheckpointCreateXML`, `virDomainBackupBegin`, `virDomainBlockCommit`.
- **Dependencies:** Hypervisor capabilities (QEMU behavior emphasized), guest agent for quiesce, checkpoint/bitmap support.
- **Integration role:** Conceptual map linking snapshots, backups, checkpoints, and commit-based cleanup workflows.
- **Risks:** Partial state reverts can be crash-consistent only; interruption handling differs by method; external snapshots alter active XML/resource graph.
- **Study notes:** Prefer backup APIs/checkpoints for backup pipelines; use freeze/thaw when application-consistent disk state matters.

## `sources/virtualization-containers/libvirt/docs/kbase/failed_connection_after_install.rst`
- **Purpose:** Troubleshoots “failed to connect to hypervisor” immediately after install.
- **Important symbols/config:** `systemctl start virtqemud.socket`; URI requirement for remote/local connections.
- **Dependencies:** Distro service policy (no auto-start), daemon/socket model, chosen hypervisor driver.
- **Integration role:** Quick remediation reference linked from virsh error text.
- **Risks:** Starting wrong daemon/URI mismatch yields same symptom; root cause differs for remote targets.
- **Study notes:** First verify intended driver and init/systemd service/socket mechanics.

## `sources/virtualization-containers/libvirt/docs/kbase/index.rst`
- **Purpose:** TOC for kbase docs (usage, debugging, internals).
- **Important symbols/config:** Cross-links to topical pages (`backing_chains`, `debuglogs`, `snapshots`, etc.).
- **Dependencies:** Sphinx/reST link integrity and generated HTML paths.
- **Integration role:** Navigation hub; defines discoverability of all kbase guidance.
- **Risks:** Broken links or omissions reduce supportability.
- **Study notes:** Use as dependency map for related troubleshooting flows.

## `sources/virtualization-containers/libvirt/docs/kbase/kvm-realtime.rst`
- **Purpose:** Real-time guest tuning guidance for KVM/libvirt XML.
- **Important symbols/config:** `isolcpus`, `<cputune>` (`emulatorpin`, `vcpupin`, `vcpusched fifo`), `<cpu mode='host-passthrough'>`, `<memoryBacking><hugepages/><locked/><nosharepages/>`, disable USB defaults and balloon.
- **Dependencies:** Host RT kernel/hardware setup, NUMA topology, hugepages availability, CPU pinning discipline.
- **Integration role:** Prescriptive host/guest partitioning model for low-latency workloads.
- **Risks:** Mis-pinning causes jitter; wrong NUMA/CPU IDs degrade latency; hyperthreading conflicts with RT assumptions.
- **Study notes:** Validate host topology (`virsh capabilities`) before applying cpusets.

## `sources/virtualization-containers/libvirt/docs/kbase/launch_security_sev.rst`
- **Purpose:** End-to-end enablement of AMD SEV guests, including attestation workflow.
- **Important symbols/config:** Host kernel params `mem_encrypt=on kvm_amd.sev=1`; `<launchSecurity type='sev'>`; OVMF/Q35 requirements; virtio `iommu='on'` (older QEMU); memory locking/hard-limit strategy; `virsh domlaunchsecinfo`; `virt-qemu-sev-validate`.
- **Dependencies:** CPU/firmware SEV support, libvirt/QEMU minimum versions, `/dev/sev` permissions/SELinux, `sevctl`.
- **Integration role:** Security feature onboarding + operational caveats + full XML examples.
- **Risks:** Wrong cgroup memory limits kill guest; insecure attestation from host is invalid; stale capability cache hides support.
- **Study notes:** Distinguish confidentiality runtime config from attestation trust model; prefer stateless firmware when measuring boot.

## `sources/virtualization-containers/libvirt/docs/kbase/live_full_disk_backup.rst`
- **Purpose:** Efficient live full backup guidance, preferring modern backup API over legacy snapshot/commit flow.
- **Important symbols/config:** `virsh backup-begin`, `virDomainBackupBegin()`, `domjobinfo --completed`, preserve-on-shutdown flag (`libvirt-11.10`), legacy `snapshot-create-as` + `blockcommit --active --pivot`.
- **Dependencies:** Modern path needs libvirt >=7.2.0 and QEMU >=4.2; legacy path requires overlay semantics and commit support.
- **Integration role:** Practical backup runbook with versioned fallback.
- **Risks:** Legacy flow has manual file lifecycle and data-loss risk if wrong file removed; guest shutdown interrupts backup without preserve flag.
- **Study notes:** Prefer push-mode backup API; treat legacy as compatibility-only.

## `sources/virtualization-containers/libvirt/docs/kbase/locking-lockd.rst`
- **Purpose:** Configure `virtlockd` lock manager plugin for VM disk mutual exclusion.
- **Important symbols/config:** `qemu-lockd.conf` (`file_lockspace_dir`, `scsi_lockspace_dir`, `lvm_lockspace_dir`), `qemu.conf` `lock_manager=lockd`, `lslocks`.
- **Dependencies:** POSIX `fcntl` locking behavior, shared filesystem for cross-host coordination, stable device paths.
- **Integration role:** Preferred locking implementation documentation referenced by generic locking page.
- **Risks:** Default direct file locking doesn’t protect `/dev`-backed disks across hosts; inconsistent config across hosts weakens guarantees.
- **Study notes:** Roll out identical lockd config cluster-wide before VM launches.

## `sources/virtualization-containers/libvirt/docs/kbase/locking-sanlock.rst`
- **Purpose:** Configure sanlock-based VM disk locking.
- **Important symbols/config:** install `libvirt-lock-sanlock`, `qemu-sanlock.conf` `host_id`, shared lease dir `/var/lib/libvirt/sanlock`, `qemu.conf` `lock_manager=sanlock`, optional `on_lockfailure`.
- **Dependencies:** `sanlock` + optional `wdmd`, shared storage, unique host IDs, stable disk paths.
- **Integration role:** Alternative lock plugin path (not default, oVirt-oriented).
- **Risks:** Non-unique host IDs or missing shared mount breaks lock safety; watchdog disabled reduces failure containment.
- **Study notes:** Capacity plan lease storage (~1MB per guest disk @512-byte sectors); periodic `virt-sanlock-cleanup`.

## `sources/virtualization-containers/libvirt/docs/kbase/locking.rst`
- **Purpose:** High-level lock manager framework overview.
- **Important symbols/config:** Plugins: `nop`, `lockd`, `sanlock`.
- **Dependencies:** Plugin-specific daemons/filesystems.
- **Integration role:** Entry point that routes to lockd/sanlock deep docs.
- **Risks:** `nop` means no mutual exclusion (possible corruption with shared writable disks).
- **Study notes:** Select plugin based on cross-host storage and ops model.

## `sources/virtualization-containers/libvirt/docs/kbase/memorydevices.rst`
- **Purpose:** Explains libvirt memory device models (volatile and non-volatile), especially `virtio-mem`.
- **Important symbols/config:** Models `dimm`, `virtio-mem`, `nvdimm`, `virtio-pmem`; `virtio-mem` fields `<size>`, `<block>`, `<requested>`, live-only `<current>`; update via `virDomainUpdateDeviceFlags()` / `virsh update-memory-device`.
- **Dependencies:** Guest kernel support (virtio-mem), NUMA configuration, PCI vs DIMM addressing.
- **Integration role:** Memory hotplug/resize and persistent memory reference for domain XML authors.
- **Risks:** Invalid `requested` alignment/limits rejected; guest may not realize requested size; async convergence via events.
- **Study notes:** Track `VIR_DOMAIN_EVENT_ID_MEMORY_DEVICE_SIZE_CHANGE` rather than assuming immediate resize.

## `sources/virtualization-containers/libvirt/docs/kbase/merging_disk_image_chains.rst`
- **Purpose:** Live techniques to shorten or fully collapse backing chains via block commit.
- **Important symbols/config:** `virsh blockcommit --base --top`, `--active --pivot --verbose`; backing-chain inspection (`qemu-img info --backing-chain`); index-addressed disks (`vda[n]`).
- **Dependencies:** Snapshot/overlay chain correctness, block job support, shell quoting for `[]`.
- **Integration role:** Complements backup/backing-chain docs for post-snapshot chain hygiene.
- **Risks:** Wrong base/top selection can corrupt expectations; overlays invalid after pivot and must not be reused.
- **Study notes:** Index-based addressing is key for non-file-backed storage where paths are unavailable.

## `sources/virtualization-containers/libvirt/docs/kbase/meson.build`
- **Purpose:** Build/install wiring for kbase docs HTML generation.
- **Important symbols/config:** `docs_kbase_files` list, `docs_rst2html5_gen.process`, XSLT `custom_target`, params (`pagesrc`, `timestamp`, `edit_href_base`), `install_web_deps/files`.
- **Dependencies:** Meson, rst->html generator, `xsltproc`, site/page XSL stylesheets.
- **Integration role:** Canonical source list and pipeline for publishing kbase pages.
- **Risks:** Missing filename in `docs_kbase_files` silently excludes page from build/install; bad XSL params affect links/edit URLs.
- **Study notes:** This list is effectively the registry of kbase documents.

## `sources/virtualization-containers/libvirt/docs/kbase/qemu-core-dump.rst`
- **Purpose:** How to enable/collect QEMU core dumps under libvirt.
- **Important symbols/config:** `qemu.conf` `max_core`, `dump_guest_core`; per-domain `<memory dumpCore="on">`; `coredumpctl`.
- **Dependencies:** Daemon restart (`libvirtd`/`virtqemud`), host core handler configuration (systemd-coredump preferred).
- **Integration role:** Crash-forensics playbook for VM process issues.
- **Risks:** Including guest RAM massively increases dump size; daemon restarts can interrupt long-running jobs.
- **Study notes:** Global `max_core` must be non-zero even for per-domain dump-core control.

## `sources/virtualization-containers/libvirt/docs/kbase/qemu-passthrough-security.rst`
- **Purpose:** Documents QEMU command-line passthrough XML and security consequences.
- **Important symbols/config:** Namespace `http://libvirt.org/schemas/domain/qemu/1.0`, `<qemu:commandline>`, `<qemu:arg>`, `<qemu:env>`; host-wide relaxations in `/etc/libvirt/qemu.conf`.
- **Dependencies:** SELinux/DAC/namespaces/seccomp/cgroups enforcement around QEMU.
- **Integration role:** Escape hatch for unsupported QEMU features, with explicit confinement trade-offs.
- **Risks:** Passthrough is opaque to libvirt resource labeling; can fail or tempt disabling protections globally.
- **Study notes:** Prefer per-VM access fixes over host-wide security disablement; understand mount namespace propagation (`mount --make-rshared /`).

## `sources/virtualization-containers/libvirt/docs/kbase/rpm-deployment.rst`
- **Purpose:** Fedora/RHEL-oriented package selection strategy for libvirt deployments.
- **Important symbols/config:** Profiles: client-only, minimal driver, full driver, all drivers; package taxonomy (`libvirt-daemon-driver-*`, `libvirt-daemon-*`, plugins).
- **Dependencies:** Distribution packaging split and build-time enabled drivers.
- **Integration role:** Installation planning reference to optimize footprint/capabilities.
- **Risks:** Installing convenience meta-packages can over-provision; missing specific driver packages yields runtime feature gaps.
- **Study notes:** For least footprint, compose exact `libvirt-daemon-driver-*` set plus hypervisor packages.

## `sources/virtualization-containers/libvirt/docs/kbase/s390_protected_virt.rst`
- **Purpose:** IBM s390x protected virtualization (Secure Execution) host/guest setup.
- **Important symbols/config:** Host boot `prot_virt=1`; facility check (`158`), `/sys/firmware/uv`; guest `<launchSecurity type='s390-pv'/>`; fallback virtio `iommu='on'`; disable balloon.
- **Dependencies:** z15/LinuxONE III+ hardware, kernel UV support, `genprotimg`, host-model CPU with `unpack`.
- **Integration role:** Confidential computing guidance for s390-specific libvirt flows.
- **Risks:** Missing virtio shared-buffer config (without launchSecurity) breaks I/O; stale capabilities cache can misreport support.
- **Study notes:** Distinguish modern launchSecurity path (preferred since 7.6.0) from legacy per-device iommu toggles.

## `sources/virtualization-containers/libvirt/docs/kbase/secureboot.rst`
- **Purpose:** Enable/disable Secure Boot via firmware feature selection and VM lifecycle handling.
- **Important symbols/config:** `<os firmware='efi'>` + `<firmware><feature ... secure-boot/enrolled-keys>`, older versions need `<loader secure='yes'/>`; `virsh start --reset-nvram`.
- **Dependencies:** Libvirt version gates (8.6.0 quick config, 8.1.0 reset-nvram), EDKII variants/templates.
- **Integration role:** Operational recipe for new VMs and retrofitting existing VMs.
- **Risks:** Editing XML alone doesn’t switch effective state; stale NVRAM/varstore causes mismatch/boot failures.
- **Study notes:** `secure-boot` capability and `enrolled-keys` policy are separate levers with different trust behavior.

## `sources/virtualization-containers/libvirt/docs/kbase/secureusage.rst`
- **Purpose:** Security best practices for libvirt consumers/admins.
- **Important symbols/config:** Guidance around disk format probing/backing files/logical size validation, migration network isolation/encryption, storage encryption, libguestfs use.
- **Dependencies:** QEMU/libvirt image semantics, network architecture, storage stack.
- **Integration role:** Threat-model baseline influencing higher-level workflow docs.
- **Risks:** Auto-probing and untrusted backing files can expose arbitrary host/LAN data; host mounting untrusted images risks kernel compromise.
- **Study notes:** Treat uploaded images as untrusted metadata; validate before attach.

## `sources/virtualization-containers/libvirt/docs/kbase/snapshots.rst`
- **Purpose:** Manual snapshot mode for storage not managed by libvirt.
- **Important symbols/config:** Disk `snapshot='manual'` in snapshot XML or `virsh snapshot-create-as --diskspec ... snapshot=manual`.
- **Dependencies:** External storage provider tooling and operator-driven resume.
- **Integration role:** Coordination contract between libvirt memory/disk pause and third-party storage snapshot systems.
- **Risks:** VM remains paused until operator resumes; sequencing mistakes can cause long downtime or inconsistent capture.
- **Study notes:** Manual mode is for explicit orchestration, not turnkey snapshots.

## `sources/virtualization-containers/libvirt/docs/kbase/systemtap.rst`
- **Purpose:** Using systemtap with libvirt probes for tracing.
- **Important symbols/config:** Build flags (`--with-dtrace` pre-6.7, `meson -Ddtrace=enabled`), tapsets `/usr/share/systemtap/tapset/libvirt_*`, sample probe `libvirt.qemu.monitor_send_msg`.
- **Dependencies:** Systemtap runtime/kernel debuginfo, libvirt built with probes.
- **Integration role:** Low-level observability complement to debug logs.
- **Risks:** Missing tapsets or prep leads to silent inability to trace; attaching wrong PID gives no useful signal.
- **Study notes:** Start with QMP trace script and `virsh domstats` trigger for quick validation.

## `sources/virtualization-containers/libvirt/docs/kbase/tlscerts.rst`
- **Purpose:** TLS PKI setup/troubleshooting for libvirt client-server auth, including multi-cert and PQC/hybrid support.
- **Important symbols/config:** Cert/key paths under `/etc/pki/...` and `$HOME/.pki/...`; `certtool` templates; indexed cert naming (`servercertNN.pem`); `tls_priority`; socket units `virtproxyd-tls.socket` / `libvirtd-tls.socket`.
- **Dependencies:** GnuTLS/certtool, daemon mode (modular/monolithic), URI options (`pkipath`, `no_verify`).
- **Integration role:** Canonical secure remote access configuration guide.
- **Risks:** CN/SAN mismatch breaks verification; permissive defaults may over-trust clients; hybrid mode can face downgrade concerns.
- **Study notes:** Prefer SAN-based identity and explicit client auth policy; use `virt-pki-validate` for diagnostics.

## `sources/virtualization-containers/libvirt/docs/kbase/virtiofs.rst`
- **Purpose:** Configure host directory sharing into guests via virtiofs.
- **Important symbols/config:** `<filesystem><driver type='virtiofs'/>...`, mount tag semantics, required `<memoryBacking><source type='memfd'/><access mode='shared'/>`, optional `<binary ...>` settings, external virtiofsd socket mode.
- **Dependencies:** Guest kernel virtiofs support (Linux >=5.4), virtiofsd version behaviors, vhost-user shared-memory backend.
- **Integration role:** Filesharing feature guide with privileged/unprivileged and legacy memory-backend variants.
- **Risks:** Older virtiofsd lacks migration/save/snapshot-memory compatibility; libvirt snapshots do not include shared virtiofs state.
- **Study notes:** In `qemu:///session`, ID mapping via `/etc/subuid`/`/etc/subgid` is central for permission correctness.

