# Research: sources/virtualization-containers/qemu/docs/system/devices/ivshmem-flat.rst

Source group: `group-036178-838ff54112ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/can.rst`
- **Purpose:** Documents QEMU CAN bus emulation architecture, supported CAN controller/board models, and host bridging via Linux SocketCAN.
- **Important symbols/config:** `-object can-bus,id=...`, `-object can-host-socketcan,if=can0,canbus=...`, devices `kvaser_pci`, `pcm3680_pci`, `mioe3680_pci`, `ctucan_pci`; guest setup with `ip link` + `candump`/`cangen`.
- **Dependencies:** Linux host with SocketCAN (`can0` or `vcan`), `can-utils`, guest CAN drivers (`kvaser_pci`, `ctucanfd`, `ctucanfd_pci`).
- **Integration role:** Bridges virtual CAN networks between QEMU devices and optional physical/virtual host CAN interfaces; supports multi-bus and cross-architecture testing.
- **Risks/limitations:** Host CAN bitrate/config is not auto-propagated from guest; CAN FD delivery depends on host CAN FD capability; examples include older kernels and may need modern adaptation.
- **Study notes:** Useful baseline for reproducible CAN simulation workflows and CI-like host/guest traffic validation.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/canokey.rst`
- **Purpose:** Describes the CanoKey virtual USB secure key device in QEMU.
- **Important symbols/config:** Build with `--enable-canokey`; runtime `-device canokey,file=$HOME/.canokey-file`; debug via `-DQEMU_DEBUG_OUTPUT=ON`, `--trace "canokey_*"`, `pcap=...`.
- **Dependencies:** External `libcanokey-qemu` library, CanoKey upstream project artifacts.
- **Integration role:** Adds a virtual FIDO2/OpenPGP/PIV/HOTP/TOTP USB token to guests for development, debugging, and CI without physical keys.
- **Risks/limitations:** Single-QEMU-instance/multi-device constraint due to global state in `libcanokey-qemu`; no file locking, so concurrent instances must not share one state file; state file is sensitive.
- **Study notes:** Clear split of responsibilities: `libcanokey-qemu.so` (core logic) vs QEMU `canokey.c` (USB platform glue).

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/ccid.rst`
- **Purpose:** Covers QEMU USB CCID smartcard reader emulation and passthrough flows.
- **Important symbols/config:** Devices `usb-ccid`, `ccid-card-emulated`, `ccid-card-passthru`; passthrough chardev socket + `vscclient`; certificate backend options (`backend=certificates,db=...,cert1..3`).
- **Dependencies:** `libcacard` (build/runtime), NSS tools (`certutil`, `modutil`), optional CoolKey PKCS#11 support in guest, `vscclient`.
- **Integration role:** Enables host+guest smartcard usage, full virtual card testing, and remote/pass-through card protocol testing.
- **Risks/limitations:** Certificate backend requires exactly three certs; passthrough requires protocol compatibility (`cac_card/vscard_common.h`) and extra tooling; client/server setup complexity is high.
- **Study notes:** Message-sequence table is key for debugging attach/insert/APDU/remove lifecycle and where failures originate.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/cxl.rst`
- **Purpose:** Provides conceptual and practical guidance for QEMU CXL 2.0+ emulation (focus on Type 3 memory and topology/decoder behavior).
- **Important symbols/config:** Machine `-M q35,cxl=on` (or `virt,...,cxl=on`), `pxb-cxl`, `cxl-rp`, `cxl-upstream`, `cxl-downstream`, `cxl-type3`, `cxl-fmw.*`; memory backends (`memory-backend-file`/`ram`), optional `lsa=`, `x-256b-flit=on`, `hdm-db=on`.
- **Dependencies:** Guest firmware/OS ACPI CEDT parsing and Linux CXL configs (`CONFIG_CXL_*` list), host files for persistent regions.
- **Integration role:** Maps CXL components onto PCIe-like QEMU objects to model expandable/interleaved memory systems and switch fabrics.
- **Risks/limitations:** QEMU scope excludes coherency protocol fidelity and fabric management; only QTG 0 currently supported; deprecated `memdev` on Type 3 may break old/new mixups.
- **Study notes:** Decoder layering (CFMW → HB HDM → RP/switch → Type3 HDM DPA translation) is the core mental model for troubleshooting address routing.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/emmc.rst`
- **Purpose:** Documents QEMU eMMC emulation and required backing image layout.
- **Important symbols/config:** Partition order in image: boot0, boot1, RPMB, user; creation helper `scripts/mkemmc.sh`; runtime `-device emmc,...,boot-partition-size=...,rpmb-partition-size=...`; RPMB `auth-key=...` or `-global emmc.auth-key=...`.
- **Dependencies:** SDHCI attachment (`sdhci-pci` or machine-provided controller), correctly aligned raw image file.
- **Integration role:** Lets board/firmware stacks test eMMC boot/RPMB behavior in system emulation.
- **Risks/limitations:** Strict alignment/size enforcement can reject malformed images; RPMB key programming is emulated but key state is not persisted across restarts.
- **Study notes:** `mkemmc.sh` is the practical path to avoid subtle partition/alignment mistakes.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/igb.rst`
- **Purpose:** Describes QEMU Intel `igb` (82576) emulation, with SR-IOV-oriented testing use.
- **Important symbols/config:** Device family note, SR-IOV guest enablement pointer, test commands `meson test qtest-x86_64/qos-test` and `--suite thorough func-x86_64-netdev_ethtool`.
- **Dependencies:** Guest drivers (Linux/Windows/DPDK contexts called out), LTP/HLK/DPDK test ecosystems.
- **Integration role:** Provides higher-feature Intel NIC emulation in network stack and virtualization validation pipelines.
- **Risks/limitations:** Explicitly incomplete versus real hardware; behavior outside covered test domains may fail.
- **Study notes:** Maintainers are instructed to propagate compatible fixes across `igb`/`e1000e`/`e1000`, indicating shared lineage and likely shared bug surfaces.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/ivshmem-flat.rst`
- **Purpose:** Introduces non-PCI `ivshmem-flat` for platforms without PCI (e.g., MCU-class machines).
- **Important symbols/config:** Requires ivshmem server; no `memdev` option; optional IRQ wiring (notifications disabled if input IRQ absent); MMR set follows ivshmem spec (`INTRMASK`, `INTRSTATUS`, `IVPOSITION`, `DOORBELL`).
- **Dependencies:** ivshmem server-provided shared memory FD + eventfds; consumer OS/RTOS driver logic.
- **Integration role:** Enables inter-VM shared memory + optional interrupt doorbells on constrained/non-PCI targets and interop with PCI ivshmem peers.
- **Risks/limitations:** Without IRQ input, only shared-memory transport remains; operational dependence on external server is hard requirement.
- **Study notes:** Good for minimal RTOS implementations because register model is direct and small.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/ivshmem.rst`
- **Purpose:** Documents PCI-based ivshmem plain/doorbell modes, server setup, migration semantics, hugepage usage.
- **Important symbols/config:** `ivshmem-plain,memdev=...`, `ivshmem-doorbell,vectors=...,chardev=...`; server tool `contrib/ivshmem-server`; migration property `master=on/off`.
- **Dependencies:** Linux host shared memory backend (`memory-backend-file`, `/dev/shm` or hugepages), optional ivshmem-server socket.
- **Integration role:** Provides shared memory channel across VMs with optional inter-VM interrupts and VM ID addressing.
- **Risks/limitations:** With `master=off`, migration requires detach/reattach workflow; only one master per shared-memory group during migration orchestration.
- **Study notes:** Distinguish backend-only sharing from server-mediated interrupt-capable mode when designing topology.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/keyboard.rst`
- **Purpose:** Explains Sparc32 SUN keyboard layout emulation via dip-switch modeling.
- **Important symbols/config:** Global property `escc.chnA-sunkbd-layout` accepts hex/decimal/language code (default `0x21` = `en-us`); table maps values to Solaris keytable choices.
- **Dependencies:** Relevant for Sparc firmware/OS combinations (Solaris/OpenBoot/OpenBIOS behavior differences noted).
- **Integration role:** Supplies guest-visible keyboard layout identity expected by legacy SUN software stacks.
- **Risks/limitations:** Not all dip-switch combinations are supported by Solaris/OpenBoot; duplicate mapping (`be` and `nl-be`) and incomplete language-code coverage.
- **Study notes:** Use numeric value when language code is missing/ambiguous.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/net.rst`
- **Purpose:** Main overview of QEMU networking backends and topology options (TAP, user/SLIRP, passt, socket interconnects, hubs).
- **Important symbols/config:** Legacy `-net` and modern `-netdev`/`-nic`; TAP helpers; user net defaults (`10.0.2.x`); host forwarding; passt direct mode (`-nic passt`), stream mode, vhost-user mode, migration with `passt-repair`.
- **Dependencies:** Host kernel/net config (`/dev/net/tun`, `ping_group_range`), optional passt daemon + `passt-repair` capability (`CAP_NET_ADMIN`), QEMU monitor for migration commands.
- **Integration role:** Core networking glue for connecting guest NICs to host network, other VMs, and migration-aware user-mode stacks.
- **Risks/limitations:** ICMP limitations under user-mode stack; TAP requires host privilege setup; passt migration preservation depends on external helper availability/capabilities.
- **Study notes:** Prefer passt/vhost-user when unprivileged operation + migration continuity are priorities.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/nvme.rst`
- **Purpose:** Comprehensive NVMe emulation guide (`nvme`, `nvme-ns`, `nvme-subsys`) including advanced optional features.
- **Important symbols/config:** Base attach (`-device nvme,drive=...`), multi-namespace (`nvme-ns` params: `nsid`, `uuid`, `nguid`, `eui64`, `bus`), subsystem (`nvme-subsys`, `shared`, `detached`), features (`cmb_size_mb`, `legacy-cmb`, zoned params, metadata/PI params, FDP params), SR-IOV experimental params (`sriov_*`).
- **Dependencies:** Guest NVMe tooling/driver support (examples use `nvme virt-mgmt` + sysfs), backing drives, subsystem wiring for multipath/SR-IOV/FDP.
- **Integration role:** High-fidelity storage emulation platform spanning basic controller behavior to datacenter/namespace virtualization features.
- **Risks/limitations:** Stated exceptions (SMART counters reset on power cycle, no interrupt coalescing); SR-IOV interface marked experimental/subject to change; FDP requires non-zero `fdp.nruh`.
- **Study notes:** The document is option-dense; building test matrices by feature cluster (namespaces, zoned, FDP, SR-IOV) is essential.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/usb-u2f.rst`
- **Purpose:** Describes U2F USB key support via host passthrough and software emulation.
- **Important symbols/config:** `u2f-passthru,hidraw=/dev/hidrawN` (or autoscan with libudev), `u2f-emulated` modes: ephemeral, `dir=...`, or manual `cert`/`priv`/`counter`/`entropy`.
- **Dependencies:** Linux `hidraw` device access for passthrough; `libu2f-emu` for emulated device mode.
- **Integration role:** Enables guest authentication testing with either real tokens or deterministic software token material.
- **Risks/limitations:** Emulated key material handling is security-sensitive; autoscan behavior depends on libudev presence and host device enumeration.
- **Study notes:** Configuration mode choice impacts reproducibility: ephemeral for convenience, directory/manual for persistent identity and controlled test vectors.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/usb.rst`
- **Purpose:** General USB emulation guide covering controllers, virtual devices, host passthrough, hotplug, and traffic capture.
- **Important symbols/config:** Controllers `qemu-xhci`, `usb-ehci`, UHCI/OHCI companion model; device inventory (`usb-storage`, `usb-uas`, `usb-bot`, `usb-host`, `usb-ccid`, `u2f-*`, `canokey`, etc.); bus/port addressing (`bus=`, `port=`); `pcap=<file>`.
- **Dependencies:** Host USB facilities and permissions for passthrough, optional `/proc/bus/usb` legacy expectations on Linux; matching drive/chardev/netdev backends per USB function.
- **Integration role:** Foundation document tying many specialized device docs together (smartcard, U2F, CanoKey, USB networking/storage workflows).
- **Risks/limitations:** Host passthrough marked experimental and can be slow; problematic device firmware/reset behavior may require tuning `guest-reset*`; port/bus mapping pitfalls across USB speed classes.
- **Study notes:** Prefer XHCI by default for modern guests and lower emulation overhead; use explicit `id`/`bus` naming for deterministic setups.

### FILE: `sources/virtualization-containers/qemu/docs/system/devices/vfio-user.rst`
- **Purpose:** Brief intro to QEMU’s `vfio-user` client for userspace PCI device emulation via sockets.
- **Important symbols/config:** Device JSON example with `driver=vfio-user-pci` and UNIX socket path.
- **Dependencies:** External `vfio-user` server implementation (e.g., SPDK, `libvfio-user` ecosystem).
- **Integration role:** Decouples device model execution from QEMU process, analogous to `vhost-user` but for arbitrary PCI devices.
- **Risks/limitations:** Usability depends on server correctness/availability and socket lifecycle; this page is intentionally minimal and requires external spec/docs for full operational detail.
- **Study notes:** Treat as integration entrypoint, then follow `libvfio-user` and specific backend project docs for protocol/features.

