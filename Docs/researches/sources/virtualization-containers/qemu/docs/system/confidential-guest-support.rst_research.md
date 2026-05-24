# Research: sources/virtualization-containers/qemu/docs/system/confidential-guest-support.rst

Source group: `group-036176-07985827dfa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/system/authz.rst`
- **Purpose:** Defines post-authentication client authorization for QEMU network backends (TLS/SASL) to enforce finer-grained access control.
- **Important symbols/config:** `tls-creds-x509 verify-peer`, `sasl-authz`, `tls-authz`, `authz-simple`, `authz-list`, `authz-list-file`, `authz-pam`, `object-add`.
- **Dependencies:** TLS x509 identity (DN), SASL username, optional PAM stack (`/etc/pam.d/...`), optional inotify for list-file refresh.
- **Integration role:** Bridges authn→authz by attaching authz object IDs to service backends (e.g., VNC).
- **Risks:** Mis-typed IDs (`auth0` vs `authz0` style mistakes), overly broad glob rules, stale ACL files if refresh disabled, weak PAM configs.

### `sources/virtualization-containers/qemu/docs/system/barrier.rst`
- **Purpose:** Documents `input-barrier` object to route keyboard/mouse from Barrier KVM software to guests.
- **Important symbols/config:** `-object input-barrier,id=...,name=...[,server][,port][,x-origin][,y-origin][,width][,height]`.
- **Dependencies:** External Barrier server protocol compatibility.
- **Integration role:** Alternative input path, especially useful with GPU passthrough where QEMU display path is not primary.
- **Risks:** Manual reconnect required after Barrier server restart (`object_del`/`object_add`), default geometry may mismatch guest layout.

### `sources/virtualization-containers/qemu/docs/system/bootindex.rst`
- **Purpose:** Explains per-device `bootindex` ordering as flexible alternative to `-boot order=`.
- **Important symbols/config:** Device-level `bootindex=N` on `-device` with long-form `-drive`/`-device`.
- **Dependencies:** Guest firmware support; varies by architecture (e.g., s390x requires bootindex approach).
- **Integration role:** Deterministic boot selection across disks/NICs in complex VM definitions.
- **Risks:** Mixing `bootindex` with `-boot order` gives undefined behavior; firmware limitations may ignore intended fallback order.

### `sources/virtualization-containers/qemu/docs/system/confidential-guest-support.rst`
- **Purpose:** High-level entry for confidential guest mechanisms and common CLI pattern.
- **Important symbols/config:** `-object <confidential-guest-object,id=...>` + `-machine confidential-guest-support=<id>`.
- **Dependencies:** Platform-specific backends (SEV, TDX, PEF, PV, Nitro).
- **Integration role:** Common abstraction that machine config references regardless of mechanism.
- **Risks:** Mechanism-specific parameters are mandatory but not detailed here; misconfigured object IDs block boot.

### `sources/virtualization-containers/qemu/docs/system/cpu-hotplug.rst`
- **Purpose:** End-to-end QMP walkthrough for x86 vCPU hotplug and hot-unplug.
- **Important symbols/config:** `-smp 1,maxcpus=2`, `query-hotpluggable-cpus`, `device_add`, `device_del`, `query-cpus-fast`.
- **Dependencies:** ACPI guest support and guest cooperation for unplug path.
- **Integration role:** Operational guide for runtime CPU topology changes via QMP.
- **Risks:** `device_del` is only a request; unplug can stall/fail if guest kernel doesn’t off-line CPU.

### `sources/virtualization-containers/qemu/docs/system/cpu-models-mips.rst.inc`
- **Purpose:** Lists supported/preferred MIPS CPU models by host generation.
- **Important symbols/config:** Model names (`I6400`, `34Kf`, `R4000`, `I7200`, etc.), migration compatibility guidance.
- **Dependencies:** Host/guest architecture match and migration fleet homogeneity.
- **Integration role:** Reference table used by broader CPU-model documentation.
- **Risks:** Model mismatch can break migration compatibility; document has minor formatting typo (`20Kc` line missing `)`).

### `sources/virtualization-containers/qemu/docs/system/cpu-models-x86-abi.csv`
- **Purpose:** Data table mapping x86 CPU model versions to x86-64 ABI levels (`baseline`, `v2`, `v3`, `v4`).
- **Important symbols/config:** Stable model-version rows (`Skylake-Server-v5`, `EPYC-Rome-v4`, etc.) with compatibility markers.
- **Dependencies:** Included by RST CSV table renderer.
- **Integration role:** Machine-readable compatibility matrix feeding docs.
- **Risks:** If stale, operators may choose models inconsistent with toolchain/OS ABI targets.

### `sources/virtualization-containers/qemu/docs/system/cpu-models-x86.rst.inc`
- **Purpose:** Main x86 CPU modeling guidance (passthrough vs named vs host-model) with mitigation feature advice.
- **Important symbols/config:** `-cpu host`, named models, ABI table include, feature flags (`pcid`, `spec-ctrl`, `stibp`, `ssbd`, `md-clear`, `bhi-no`, `gds-no`, `rfds-no`, etc.).
- **Dependencies:** Host microcode, kernel vulnerability reporting files, libvirt CPU XML modes.
- **Integration role:** Security/performance/migration policy anchor for x86 deployments.
- **Risks:** Wrong feature exposure can degrade security or migration safety; multiple minor doc typos (`IvyBridge-IBR`, stray brace).

### `sources/virtualization-containers/qemu/docs/system/device-emulation.rst`
- **Purpose:** Conceptual model of device frontend/backend/bus/pass-through in QEMU.
- **Important symbols/config:** `--device`, `--device help`, `bus=`, `addr=`, backend knobs (`--chardev`, `--blockdev`).
- **Dependencies:** Machine type bus topology and device-specific backend implementations.
- **Integration role:** Orientation page before specific device docs.
- **Risks:** Ambiguous auto-placement on buses in complex topologies can cause miswiring if IDs/addrs omitted.

### `sources/virtualization-containers/qemu/docs/system/device-url-syntax.rst.inc`
- **Purpose:** URL-style storage backend syntax for iSCSI, NBD, SSH, HTTP(S)/FTP(S).
- **Important symbols/config:** `iscsi://`, `nbd://`, `nbd+unix://`, `ssh://`, protocol driver options (`readahead`, `sslverify`, `timeout`, `force-range`).
- **Dependencies:** External libs/services (libiscsi, ssh-agent, curl-capable drivers, NBD servers).
- **Integration role:** Included by invocation/manpage docs as storage URI reference.
- **Risks:** Credentials in URL leak via process lists; shell escaping pitfalls (`?` in NBD unix URI); disabling SSL verify weakens security.

### `sources/virtualization-containers/qemu/docs/system/gdb.rst`
- **Purpose:** Full guide to QEMU gdbstub usage for system debugging.
- **Important symbols/config:** `-s -S`, `-gdb`, `target remote|extended-remote`, multi-inferior workflow, `qqemu.sstep*`, `Qqemu.PhyMemMode`.
- **Dependencies:** GDB remote protocol support; unix-socket mode requires GDB >= 9.0.
- **Integration role:** Debugging reference for kernel/firmware/low-level bring-up.
- **Risks:** GDB socket has no authn/authz/encryption; exposing TCP listener is high-risk.

### `sources/virtualization-containers/qemu/docs/system/generic-loader.rst`
- **Purpose:** Documents `loader` device for injecting values/files and optionally setting CPU PC at startup.
- **Important symbols/config:** `-device loader,addr=...,data=...,data-len=...`, `file=...`, `cpu-num=...`, `force-raw=on`.
- **Dependencies:** CPU address-space semantics; executable format parsers (ELF/U-Boot/HEX).
- **Integration role:** Bootstrapping and bring-up helper for bare-metal/firmware flows.
- **Risks:** `cpu-num` side effect sets PC when loading file; easy to accidentally alter boot path.

### `sources/virtualization-containers/qemu/docs/system/guest-loader.rst`
- **Purpose:** Specialized loader for hypervisor guest blobs and FDT module entries.
- **Important symbols/config:** `-device guest-loader,addr=...,kernel=...,bootargs=...,initrd=...`, `/chosen/module@<addr>`.
- **Dependencies:** FDT-based boot; currently Arm/RISC-V `virt`.
- **Integration role:** Fast hypervisor debugging path without full firmware/bootloader chain.
- **Risks:** Limited machine support; incorrect blob addresses/FDT entries break guest discovery.

### `sources/virtualization-containers/qemu/docs/system/igvm.rst`
- **Purpose:** Explains IGVM-based deterministic VM launch config, especially for confidential computing.
- **Important symbols/config:** `igvm-cfg` object, `-machine ...,igvm-cfg=...`, interplay with `ConfidentialGuestSupport`.
- **Dependencies:** Platform support matrix (SEV/SEV-ES/SEV-SNP/non-conf), IGVM directive compatibility, external `buildigvm`.
- **Integration role:** Unifies firmware/config/measurement pipeline for attestation-ready launches.
- **Risks:** Unsupported directives abort launch; IGVM conflicts with `-bios`/pflash; strict VMSA field and GPA constraints.

### `sources/virtualization-containers/qemu/docs/system/images.rst`
- **Purpose:** Intro to disk images, snapshot mode, and VM snapshots.
- **Important symbols/config:** `qemu-img create`, `-snapshot`, monitor `commit/savevm/loadvm/delvm/info snapshots`.
- **Dependencies:** VM snapshot needs writable non-removable `qcow2` device.
- **Integration role:** Entry point before full block driver reference include.
- **Risks:** `-snapshot` semantics can surprise users; removable/USB snapshot limitations can cause inconsistent restore.

### `sources/virtualization-containers/qemu/docs/system/index.rst`
- **Purpose:** Top-level table of contents for system emulation docs.
- **Important symbols/config:** `.. toctree::` ordering of major chapters.
- **Dependencies:** All referenced RST files.
- **Integration role:** Navigation root for users and Sphinx builds.
- **Risks:** Missing/incorrect references break docs discoverability.

### `sources/virtualization-containers/qemu/docs/system/introduction.rst`
- **Purpose:** System-emulation overview: accelerators, device/block/chardev abstractions, interfaces, command-line anatomy.
- **Important symbols/config:** accelerator table, option categories, full worked `qemu-system-aarch64` example.
- **Dependencies:** External tools/frameworks (libvirt, virt-manager), machine-specific capabilities.
- **Integration role:** Foundational orientation before detailed chapters.
- **Risks:** Example-focused defaults (e.g., TCG) may be misapplied to production if readers skip accelerator/security docs.

### `sources/virtualization-containers/qemu/docs/system/invocation.rst`
- **Purpose:** Core invocation syntax plus generated option reference inclusion.
- **Important symbols/config:** `|qemu_system| [options] [disk_image]`, comma-escaping rule (`a,,b`), includes `qemu-options.hx` and device URL syntax.
- **Dependencies:** Generated docs toolchain (`hxtool-doc`).
- **Integration role:** Canonical CLI reference entry.
- **Risks:** Parsing pitfalls for comma-containing string parameters.

### `sources/virtualization-containers/qemu/docs/system/keys.rst`
- **Purpose:** Thin wrapper to include GUI keybinding docs.
- **Important symbols/config:** `.. include:: keys.rst.inc`.
- **Dependencies:** `keys.rst.inc`.
- **Integration role:** Stable anchor (`GUI_keys`) used by other docs.
- **Risks:** None beyond include coupling.

### `sources/virtualization-containers/qemu/docs/system/keys.rst.inc`
- **Purpose:** GUI frontend key combos for display/grab/console switching.
- **Important symbols/config:** `Ctrl+Alt` modifier defaults, `-display ... grab-mod=...`, console switching keys.
- **Dependencies:** Frontend support (SDL/other graphical displays).
- **Integration role:** Operator usability and troubleshooting reference.
- **Risks:** Keybinding conflicts with host desktop/window manager shortcuts.

### `sources/virtualization-containers/qemu/docs/system/linuxboot.rst`
- **Purpose:** Direct Linux kernel boot usage (`-kernel`, `-append`, optional `-initrd`).
- **Important symbols/config:** `-nographic`, serial/monitor switch via `Ctrl+a c`.
- **Dependencies:** Guest kernel image and compatible root disk/initrd.
- **Integration role:** Fast kernel testing workflow.
- **Risks:** Minimal boot path bypasses firmware behaviors, so results may differ from production boot chains.

### `sources/virtualization-containers/qemu/docs/system/managed-startup.rst`
- **Purpose:** Explains paused startup (`-S`) vs pre-VM-creation preconfig (`--preconfig`).
- **Important symbols/config:** `x-exit-preconfig`, limited preconfig QMP command set.
- **Dependencies:** QMP management tooling.
- **Integration role:** Enables orchestration flows requiring pre-launch inspection/modification.
- **Risks:** Misunderstanding `-S` vs `--preconfig` leads to trying immutable creation-time changes too late.

### `sources/virtualization-containers/qemu/docs/system/monitor.rst`
- **Purpose:** Introduces HMP monitor capabilities and command sets.
- **Important symbols/config:** Includes `hmp-commands.hx`, `hmp-commands-info.hx`, integer expression parsing with `$reg`.
- **Dependencies:** HMP command generator sources.
- **Integration role:** Operator control plane for runtime operations.
- **Risks:** Powerful host-affecting commands make monitor exposure security-sensitive.

### `sources/virtualization-containers/qemu/docs/system/multi-process.rst`
- **Purpose:** Usage notes for multi-process QEMU orchestration model.
- **Important symbols/config:** `x-remote` machine, `x-remote-object`, `x-pci-proxy-dev`, `memory-backend-memfd`.
- **Dependencies:** External orchestrator managing socketpair/FDs and process lifecycle.
- **Integration role:** Process-isolation architecture for device emulation splitting.
- **Risks:** Descriptor/socket wiring mistakes can break device connectivity; feature documented as orchestration-dependent.

### `sources/virtualization-containers/qemu/docs/system/mux-chardev.rst`
- **Purpose:** Wrapper page for multiplexer escape key docs.
- **Important symbols/config:** `.. include:: mux-chardev.rst.inc`.
- **Dependencies:** Included file content.
- **Integration role:** Provides anchor for cross-links (e.g., linuxboot).
- **Risks:** None beyond include coupling.

### `sources/virtualization-containers/qemu/docs/system/mux-chardev.rst.inc`
- **Purpose:** Escape sequences for character backend multiplexer (default in `-nographic`).
- **Important symbols/config:** Prefix `Ctrl+a` (customizable with `-echr`), commands like `x`, `s`, `c`, `Ctrl+a`.
- **Dependencies:** Multiplexer-enabled chardev setups.
- **Integration role:** Essential operational shortcuts for headless sessions.
- **Risks:** Accidental `Ctrl+a x` exits emulator.

### `sources/virtualization-containers/qemu/docs/system/nitro.rst`
- **Purpose:** Native AWS Nitro Enclaves support in QEMU (`-accel nitro`, `-M nitro`).
- **Important symbols/config:** `debug-mode`, `enclave-cid`, EIF handling, vsock bus, core/hugepage prerequisites.
- **Dependencies:** EC2 Nitro-capable host, `/dev/nitro_enclaves`, allocator-configured CPU/memory pools.
- **Integration role:** Confidential VM launch path tightly integrated with Nitro hypervisor.
- **Risks:** Debug mode zeros PCRs (attestation impact); CPU topology/pool misconfig and hugepage shortages prevent launch.

### `sources/virtualization-containers/qemu/docs/system/pr-manager.rst`
- **Purpose:** Persistent reservation delegation for Linux SCSI passthrough (`scsi-block`, `scsi-generic`).
- **Important symbols/config:** `pr-manager-helper`, `path=/var/run/qemu-pr-helper.sock`, `file.pr-manager=...`.
- **Dependencies:** External `qemu-pr-helper`; optional `libmpathpersist` for multipath integration.
- **Integration role:** Enables clustered storage semantics without granting full privileged command path to QEMU.
- **Risks:** Helper/socket misconfiguration blocks PR commands; wrong multipath settings can break reservation recovery.

### `sources/virtualization-containers/qemu/docs/system/qemu-block-drivers.rst`
- **Purpose:** Orphan wrapper page for block driver reference include.
- **Important symbols/config:** Includes `qemu-block-drivers.rst.inc`.
- **Dependencies:** Included comprehensive driver doc.
- **Integration role:** Dedicated manual page target for block formats/protocols.
- **Risks:** None significant; mostly structural.

### `sources/virtualization-containers/qemu/docs/system/qemu-block-drivers.rst.inc`
- **Purpose:** Comprehensive block formats/protocols/options reference.
- **Important symbols/config:** Format options across `raw`, `qcow2`, `luks`, `vmdk`, `vhdx`, network/host-device usage, locking, filter drivers.
- **Dependencies:** Underlying block drivers, host OS features (OFD locks, btrfs NOCOW, vfio for NVMe, libssh/libiscsi).
- **Integration role:** Authoritative storage behavior and tuning reference.
- **Risks:** Security pitfalls (deprecated AES modes, `host_key_check=no`, `locking=off`, shared writes without coordination), data-loss pitfalls with direct host disks and unsupported fsync over SSH.

### `sources/virtualization-containers/qemu/docs/system/qemu-colo.rst`
- **Purpose:** COLO fault-tolerance architecture and step-by-step operational runbook.
- **Important symbols/config:** `migrate-set-capabilities x-colo`, replication/quorum/nbd/filter objects, failover commands (`x-colo-lost-heartbeat`), resume flows.
- **Dependencies:** Paired primary/secondary topology, matching QEMU versions, coordinated network+block replication setup.
- **Integration role:** High-availability workflow combining migration, block replication, and packet comparison.
- **Risks:** Complex, order-sensitive command sequences; heartbeat not implemented (manual trigger required); mis-sized disks or command ordering can corrupt/abort replication.

### `sources/virtualization-containers/qemu/docs/system/qemu-cpu-models.rst`
- **Purpose:** Orphan aggregator for CPU model docs (`x86` + `mips` includes).
- **Important symbols/config:** Includes `cpu-models-x86.rst.inc`, `cpu-models-mips.rst.inc`.
- **Dependencies:** Included files remain consistent.
- **Integration role:** Single entry for CPU modeling reference material.
- **Risks:** Inherited from included docs (staleness/typos/feature drift).

### `sources/virtualization-containers/qemu/docs/system/qemu-manpage.rst`
- **Purpose:** Skeleton for `qemu.1` manpage combining generated options and selected includes.
- **Important symbols/config:** includes `qemu-options.hx`, keybinding includes, device URL syntax in Notes.
- **Dependencies:** Generated `.hx` docs and included `.inc` files.
- **Integration role:** Consolidated CLI manpage composition.
- **Risks:** Divergence between manpage subset and full HTML manual can confuse users.

### `sources/virtualization-containers/qemu/docs/system/replay.rst`
- **Purpose:** Deterministic record/replay architecture, usage, and reverse debugging flow.
- **Important symbols/config:** `-icount shift=auto,rr=record|replay,rrfile=...`, `blkreplay`, `filter-replay`, `rrsnapshot`.
- **Dependencies:** icount mode, matching device topology between record/replay runs.
- **Integration role:** Reproducibility and debugging toolchain for complex VM behaviors.
- **Risks:** Missing replay filters or inconsistent device config breaks determinism; reverse debugging efficiency depends on snapshot strategy.

### `sources/virtualization-containers/qemu/docs/system/secrets.rst`
- **Purpose:** Secure secret injection patterns via `secret`/`secret_keyring` objects.
- **Important symbols/config:** inline `data=`, `file=`, `format=base64`, encrypted inline with `keyid` + `iv`, Linux keyring serial.
- **Dependencies:** File ACLs/MAC policies, optional Linux keyring.
- **Integration role:** Shared security primitive reused by block/network/console backends.
- **Risks:** Explicit warning against plaintext inline secrets (process lists/logs); IV reuse with same master key is critical cryptographic failure.

### `sources/virtualization-containers/qemu/docs/system/security.rst`
- **Purpose:** Security support policy and deployment principles for virtualization vs non-virtualization use cases.
- **Important symbols/config:** supported secure machine-type list by architecture, least-privilege and isolation mechanism guidance, monitor security posture.
- **Dependencies:** Proper accelerator use (e.g., KVM/HVF), host confinement stack (SELinux/AppArmor/cgroups/namespaces/seccomp).
- **Integration role:** Normative security baseline for risk classification and production hardening.
- **Risks:** TCG/non-listed machine types are explicitly outside security guarantees; monitor exposure equals high privilege.

### `sources/virtualization-containers/qemu/docs/system/sriov.rst`
- **Purpose:** Documents composable SR-IOV for `virtio-net-pci` PF/VF function composition.
- **Important symbols/config:** `sriov-pf=<pfid>`, PF added after VFs, ARI-capable function numbering constraints.
- **Dependencies:** PCIe topology correctness and guest-side SR-IOV activation.
- **Integration role:** Advanced virtual NIC configuration for reducing software I/O overhead.
- **Risks:** Misordered/misnumbered PF/VF functions lead to invalid composition; user bears correctness responsibility.

### `sources/virtualization-containers/qemu/docs/system/target-arm.rst`
- **Purpose:** Arm system emulation overview, board-selection guidance, and toctree entry points.
- **Important symbols/config:** mandatory `-M`, recommendation of `virt` for generic Linux use.
- **Dependencies:** Machine-specific firmware/kernel compatibility.
- **Integration role:** Gateway for broad Arm board and feature docs.
- **Risks:** Reusing hardware-specific images on mismatched boards usually fails; no default machine can surprise newcomers.

### `sources/virtualization-containers/qemu/docs/system/target-avr.rst`
- **Purpose:** AVR emulator scope, supported cores/boards, and example invocations.
- **Important symbols/config:** `qemu-system-avr`, `-machine mega2560`, `-bios demo.elf`, `-s -S` for GDB.
- **Dependencies:** Limited peripheral model (USART/timer focus) and compatible firmware.
- **Integration role:** Educational/testing target documentation.
- **Risks:** Peripheral coverage is intentionally limited; broader AVR workloads may not run.

### `sources/virtualization-containers/qemu/docs/system/target-i386-desc.rst.inc`
- **Purpose:** Legacy-style summary of emulated PC peripherals and machine-specific options.
- **Important symbols/config:** device list, `x-south-bridge=PIIX3|piix4-isa`, `-device gus` IRQ notes.
- **Dependencies:** PC machine model and bundled firmware (SeaBIOS/VGA BIOS).
- **Integration role:** Included in manpage description section.
- **Risks:** Legacy hardware emphasis may mislead users toward non-modern defaults.

### `sources/virtualization-containers/qemu/docs/system/target-i386.rst`
- **Purpose:** x86 system-emulator index into board/feature/security-encryption docs.
- **Important symbols/config:** toctree for `pc`, `microvm`, `nitro-enclave`, `cpu`, `hyperv`, `sgx`, `sev`, `tdx`.
- **Dependencies:** Host kernel version note for default KVM feature set.
- **Integration role:** Navigation hub for x86-specific operational details.
- **Risks:** Host kernel too old can silently limit expected CPU feature availability.

### `sources/virtualization-containers/qemu/docs/system/target-loongarch.rst`
- **Purpose:** LoongArch64 scope summary (`virt` machine only) and CPU model behavior under KVM/TCG.
- **Important symbols/config:** `qemu-system-loongarch64`, `la464`.
- **Dependencies:** Accelerator-specific CPU feature emulation depth.
- **Integration role:** Entry point to LoongArch board docs.
- **Risks:** Single machine type constrains migration from hardware-specific assumptions.

### `sources/virtualization-containers/qemu/docs/system/target-m68k.rst`
- **Purpose:** ColdFire emulator summary with M5208EVB/AN5206 device coverage.
- **Important symbols/config:** `qemu-system-m68k`, listed UART/FEC/peripheral support.
- **Dependencies:** uClinux/board expectations.
- **Integration role:** Minimal target capability reference.
- **Risks:** Sparse feature scope; typo-like phrasing (“Three Two on-chip UARTs”) hints doc quality issues.

### `sources/virtualization-containers/qemu/docs/system/target-mips.rst`
- **Purpose:** MIPS/nanoMIPS system emulator overview across executables and machine types.
- **Important symbols/config:** `qemu-system-mips*` variants, machine list, included CPU model matrix, nanoMIPS boot example.
- **Dependencies:** Endianness/executable choice, board-specific firmware/kernel compatibility.
- **Integration role:** Main MIPS target guide plus CPU-model include linkage.
- **Risks:** Some machine list text appears inconsistent (“Five different machine types” vs list), so verify with `-machine help`.

### `sources/virtualization-containers/qemu/docs/system/target-or1k.rst`
- **Purpose:** OpenRISC overview, board-selection guidance, and CPU/features toctree links.
- **Important symbols/config:** default machine `or1k-sim`, optional `virt`, CPU `or1200`.
- **Dependencies:** Device tree-based kernel configuration for portable booting.
- **Integration role:** Architecture-specific onboarding page.
- **Risks:** Hardware-image portability remains limited despite DT flexibility.

### `sources/virtualization-containers/qemu/docs/system/target-ppc.rst`
- **Purpose:** PowerPC target index with board toctree.
- **Important symbols/config:** recommendation to inspect `qemu-system-ppc64 --machine help`.
- **Dependencies:** Sub-doc availability per board family.
- **Integration role:** Lightweight navigation hub.
- **Risks:** Minimal explanatory content; users must rely on subpages/CLI introspection.

### `sources/virtualization-containers/qemu/docs/system/target-riscv.rst`
- **Purpose:** RISC-V overview, board-selection guidance, firmware boot modes.
- **Important symbols/config:** `-M` required, `-bios default|none|<file>`, `virt` recommendation.
- **Dependencies:** Machine-specific firmware/kernel compatibility; OpenSBI defaults.
- **Integration role:** Primary RISC-V system usage orientation.
- **Risks:** Many boards undocumented; compatibility assumptions should be validated experimentally.

### `sources/virtualization-containers/qemu/docs/system/target-rx.rst`
- **Purpose:** RX target (GDB simulator) device coverage and usage examples.
- **Important symbols/config:** `qemu-system-rx -M gdbsim-r5f562n8`, `-bios`, kernel+dtb boot example.
- **Dependencies:** Specific downloadable boot artifacts.
- **Integration role:** Niche MCU emulation reference.
- **Risks:** External download links may age; peripheral set is narrow.

### `sources/virtualization-containers/qemu/docs/system/target-s390x.rst`
- **Purpose:** s390x scope (`s390-ccw-virtio` only), KVM/TCG CPU behavior, and feature toctree.
- **Important symbols/config:** virtio-centric device model, vfio passthrough options.
- **Dependencies:** Host accelerator capability and s390 ecosystem.
- **Integration role:** Entry page for s390x-specific subsystems (boot/protvirt/topology/etc.).
- **Risks:** Traditional device expectations from LPAR/zVM won’t map directly; virtio is primary path.

### `sources/virtualization-containers/qemu/docs/system/target-sparc.rst`
- **Purpose:** sun4m (Sparc32) machine and peripheral support summary.
- **Important symbols/config:** machine list, `-cpu help`, feature toggles via `+feature/-feature`.
- **Dependencies:** OpenBIOS compatibility with guest OS releases.
- **Integration role:** Legacy platform capability reference.
- **Risks:** OS compatibility caveats (older Solaris) and CPU usability limits can surprise testers.

### `sources/virtualization-containers/qemu/docs/system/target-sparc64.rst`
- **Purpose:** sun4u/sun4v/niagara Sparc64 coverage and example boot path.
- **Important symbols/config:** `-M niagara`, firmware path via `-L`, pflash boot example.
- **Dependencies:** External OpenSPARC S10image artifacts for Niagara flow.
- **Integration role:** Sparc64 target quick-reference.
- **Risks:** sun4v marked WIP; dependency on specific external firmware artifacts.

### `sources/virtualization-containers/qemu/docs/system/target-xtensa.rst`
- **Purpose:** Xtensa endian variants and board capabilities (`sim`, Avnet LX*).
- **Important symbols/config:** `qemu-system-xtensa`, `qemu-system-xtensaeb`, default CPU `DC232B`.
- **Dependencies:** SoC/board-specific firmware assumptions, semihosting behavior on `sim`.
- **Integration role:** Target coverage summary for Xtensa workflows.
- **Risks:** Limited board set may not match real hardware variants.

### `sources/virtualization-containers/qemu/docs/system/targets.rst`
- **Purpose:** Master toctree for system emulator target architecture pages.
- **Important symbols/config:** ordered list of `target-*` docs.
- **Dependencies:** Each architecture subpage.
- **Integration role:** Navigation index for per-arch documentation.
- **Risks:** Structural; stale entries hurt discoverability.

### `sources/virtualization-containers/qemu/docs/system/tls.rst`
- **Purpose:** End-to-end TLS setup for QEMU network services, including CA/server/client cert issuance and PSK mode.
- **Important symbols/config:** `tls-creds-x509`, `endpoint=server|client`, `verify`, multi-cert indexed filenames (`-0..-3`), optional `priority`, `tls-creds-psk`.
- **Dependencies:** GnuTLS/certtool/psktool, PKI ops, service backends (VNC/NBD/migration/chardev).
- **Integration role:** Security baseline for encrypted/authenticated QEMU network channels.
- **Risks:** Certificate hostname/SAN mismatch breaks clients; disabling verify weakens security; PQC hybrid ordering can affect algorithm selection/downgrade exposure.

### `sources/virtualization-containers/qemu/docs/system/virtio-net-failover.rst`
- **Purpose:** Documents standby virtio-net + primary VFIO networking pair for migration-friendly high-performance networking.
- **Important symbols/config:** `virtio-net-pci,failover=on`, `vfio-pci,failover_pair_id=...`, migration `wait-unplug` state.
- **Dependencies:** Guest `net_failover` module and matching MAC addresses.
- **Integration role:** Seamless datapath fallback during live migration.
- **Risks:** PCI slot pairing mistakes and unsupported primary-device classes can break failover; unplug timing affects migration progression.

### `sources/virtualization-containers/qemu/docs/system/vm-templating.rst`
- **Purpose:** VM templating model using file-backed RAM and COW clones for fast startup/memory reuse.
- **Important symbols/config:** template VM `memory-backend-file,share=on`; cloned VM `readonly=on,rom=off,share=off`; warning against `-mem-path`.
- **Dependencies:** Backing filesystem COW behavior and external handling of non-memory VM state.
- **Integration role:** Performance/scalability technique for rapid VM replication.
- **Risks:** Explicit uniqueness/security hazards (UUID/MAC/keys duplication); incompatible with vhost-user/multi-process and certain memory-management features.

### `sources/virtualization-containers/qemu/docs/system/vnc-security.rst`
- **Purpose:** Security posture and deployment patterns for QEMU VNC server auth/encryption combinations.
- **Important symbols/config:** unix-socket binding, `password=on`, `tls-creds`, `verify-peer`, `sasl=on`, SASL config examples (`gssapi`, `scram-sha-256`).
- **Dependencies:** TLS cert provisioning, SASL stack config (`/etc/sasl2/qemu.conf`), optional Kerberos.
- **Integration role:** Practical hardening guidance for remote console access.
- **Risks:** VNC password auth is weak/8-char limited; non-TLS SASL mechanisms can expose credentials unless SSF-capable.

### `sources/virtualization-containers/qemu/docs/system/whpx.rst`
- **Purpose:** WHPX accelerator usage on Windows for x86_64 and arm64 hosts.
- **Important symbols/config:** `-accel whpx`, prerequisites (`HypervisorPlatform`), arm64 minimum OS release notes, options like `ssd=off`, debug traces.
- **Dependencies:** Windows feature enablement and supported API versions.
- **Integration role:** Platform-specific accelerator guide analogous to KVM/HVF docs.
- **Risks:** Documented known issues (MMIO decode limitations, legacy VGA performance, Windows 10 PIC/HLT behavior) can materially affect guest stability/performance.

