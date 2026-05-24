# Research: sources/virtualization-containers/qemu/docs/specs/acpi_hw_reduced_hotplug.rst

Source group: `group-036172-ee13c71b7f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `acpi_cpu_hotplug.rst`
- **Purpose:** Specifies the modern QEMU↔ACPI BIOS CPU hotplug register protocol and event handling flow.
- **Key symbols/config:** Register block at `0x0cd8` (ICH9-LPC) or `0xaf00` (PIIX-PM), length `12`; selector semantics are strict; command field values (`0/1/2/3`) multiplex status/event/OST/APIC-ID access.
- **Dependencies/integration:** ACPI GPE.2 notifies OSPM; OSPM reads status bits, clears insert/remove flags, and reports OST back (triggers `ACPI_DEVICE_OST` QMP event).
- **Risks/study notes:** Invalid CPU selector causes reads as `0` and ignores writes to other regs; reserved bits/register behavior must be honored exactly; firmware-vs-OS eject ownership (bit4/bit3) is subtle.

## `acpi_erst.rst`
- **Purpose:** Documents QEMU’s ACPI ERST PCI device for persistent error record storage (non-NVRAM mode).
- **Key symbols/config:** Requires `memory-backend-file` (`size`, `mem-path`, `share=on`) plus `-device acpi-erst,memdev=...`; BAR0 ACTION/VALUE programming model; BAR1 8KiB exchange buffer.
- **Dependencies/integration:** Ties to ACPI APEI/ERST and CPER formats; Linux pstore uses this path for panic logs; Windows can consume ERST too.
- **Risks/study notes:** Backend slot/header format must stay consistent (magic, version, record_id map); record_size constraints (power-of-two ≥ 4096) and header growth across large backends are key edge cases.

## `acpi_hest_ghes.rst`
- **Purpose:** Describes QEMU generation and wiring of HEST/GHES plus CPER injection path.
- **Key symbols/config:** fw_cfg blobs `etc/acpi/tables`, `etc/hardware_errors`, and write-back address blob (`etc/hardware_errors_addr` older, `etc/acpi_table_hest_addr` newer); `ACPI_GHES_MAX_RAW_DATA_LENGTH` governs per-source block size.
- **Dependencies/integration:** Firmware linker/loader allocates/copies blobs, then ADD_POINTER/WRITE_POINTER patching links HEST fields to runtime blocks.
- **Risks/study notes:** Version transition of fw_cfg address blob is compatibility-sensitive; address patch ordering and pointer correctness are critical; SIGBUS→CPER→platform interrupt flow is architecture-coupled (SEA on arm/virt).

## `acpi_hw_reduced_hotplug.rst`
- **Purpose:** Defines GED (`ACPI0013`) event signaling for HW-reduced ACPI platforms.
- **Key symbols/config:** Single 32-bit event selector MMIO register (`ESEL`); bits: memory hotplug(0), powerdown(1), NVDIMM hotplug(2), CPU hotplug(3).
- **Dependencies/integration:** ACPI namespace `_SB.GED`, `_CRS` interrupt, `_EVT` AML handler dispatches by bitmask.
- **Risks/study notes:** Guest must treat write path as no-op; multi-event coalescing in one bitfield means handler idempotency/order matters.

## `acpi_mem_hotplug.rst`
- **Purpose:** Specifies QEMU↔ACPI BIOS memory hotplug interface and remove lifecycle.
- **Key symbols/config:** IO port window `0xa00-0xa17`; selector/status/control/OST fields; status bits include enabled/insert/remove.
- **Dependencies/integration:** GPE.3 signals events; OSPM scans slots, emits device check/eject, calls `_EJ0`, writes OST codes; QEMU emits corresponding QMP notifications.
- **Risks/study notes:** Historical bit0 bug pre-2.4 keeps control bit0 permanently reserved; out-of-range selector behavior is non-intuitive (ignored writes / `0xFF...` reads for undocumented regs).

## `acpi_nvdimm.rst`
- **Purpose:** Defines ACPI/NFIT/_DSM based NVDIMM support and QEMU transport interface.
- **Key symbols/config:** IO port `0x0a18-0x0a1b` hands off a BIOS-allocated page (“MEMA”); page layout carries _DSM input/output; reserved handles (`0`, `0x10000`) and root/device handle scheme.
- **Dependencies/integration:** ACPI root `ACPI0012`, child `_ADR` by NFIT handle, `_FIT` retrieval via internal _DSM paging.
- **Risks/study notes:** Ownership handoff of shared page (ACPI vs QEMU) is critical; FIT read status `0x100` mandates restart-from-offset-0 logic.

## `acpi_pci_hotplug.rst`
- **Purpose:** Legacy ACPI PCI bus-0 hotplug/eject interface.
- **Key symbols/config:** GPE.1 via `0xafe0-0xafe3`; per-slot up/down/eject/removability registers at `0xae00/04/08/0c`.
- **Dependencies/integration:** BIOS `_EJ0` writes eject register; `_RMV` reads removability bitmask.
- **Risks/study notes:** `0xae08` dual use (write eject, read feature bitmap) can be misread; interface scoped to PCI bus 0.

## `aspeed-intc.rst`
- **Purpose:** Summarizes AST2700 interrupt controller topology and current QEMU support slice.
- **Key symbols/config:** Two-level INTC + INTCIO; 480 sources overall; currently modeled GIC 192–201 path.
- **Dependencies/integration:** INTCIO outputs feed INTC, which maps output bits to GIC lines; detailed OR-gate chain shown for GICINT196.
- **Risks/study notes:** Coverage is intentionally partial; docs imply hardware mapping breadth exceeds current emulation scope.

## `edu.rst`
- **Purpose:** Educational PCI device for driver training (MMIO, IRQ, DMA, simple compute).
- **Key symbols/config:** PCI ID `1234:11e8`, BAR0 1MB; notable regs: ID(0x00), liveness(0x04), factorial(0x08/0x20), IRQ status/raise/ack (`0x24/0x60/0x64`), DMA regs (`0x80..0x98`).
- **Dependencies/integration:** Supports INTx and MSI; DMA uses internal 4KiB buffer at `0x40000`.
- **Risks/study notes:** IRQ must be acked even with MSI-only use; access width restrictions (<`0x80` only 4-byte) are easy test pitfalls.

## `fsi.rst`
- **Purpose:** Describes QEMU model of IBM FSI stack (ASPEED integration to CFAM engines).
- **Key symbols/config:** Models CFAM/LBUS hierarchy and FSI master/slave relationships; protocol symbols not bit-accurate, uses mapped address-space behavior.
- **Dependencies/integration:** Tight coupling with AST2600 APB↔OPB bridge and rainier-bmc machine topology (`info qtree` example).
- **Risks/study notes:** Model intentionally abstracts wire protocol and multi-link CFAM flexibility; assumptions (single slave per CFAM) matter for feature expectations.

## `fw_cfg.rst`
- **Purpose:** Authoritative guest firmware config channel spec (selector/data + DMA).
- **Key symbols/config:** Selector semantics (bit14 write mode, bit15 arch-specific), standard keys (`FW_CFG_SIGNATURE`, `FW_CFG_ID`, `FW_CFG_FILE_DIR`), DMA `FWCfgDmaAccess` control bits (Error/Read/Skip/Select/Write).
- **Dependencies/integration:** Platform-specific register locations; used heavily by ACPI/SMBIOS/boot artifacts and writable workflows (DMA-only in modern QEMU).
- **Risks/study notes:** Endianness differs by placement (IO vs MMIO); item-boundary writes are strictly bounded and truncation drops writes; external item naming policy (`opt/RFQDN/...`) is important for compatibility.

## `index.rst`
- **Purpose:** Toctree index for QEMU system-emulation guest hardware specs.
- **Key symbols/config:** Lists spec documents and ordering for the manual section.
- **Dependencies/integration:** Acts as doc integration point; inclusion here implies published interface contract visibility.
- **Risks/study notes:** Not normative by itself, but useful map for tracing related specs and cross-links.

## `iommu-testdev.rst`
- **Purpose:** Test-only PCI device for deterministic bare-metal IOMMU translation validation.
- **Key symbols/config:** BAR0 register interface (`DMA_*` regs), explicit arm/trigger flow via `DMA_DBELL` + `DMA_TRIGGERING`, result codes (`idle/busy/success/error`), attrs mapping to `MemTxAttrs`.
- **Dependencies/integration:** Translation tables are built in qtest/libqos (not device); used by SMMUv3 test suite.
- **Risks/study notes:** Not a realistic endpoint (no MSI/MSI-X/ATS/PRI); secure/space mismatch returns specific error and is a common test vector.

## `ivshmem-spec.rst`
- **Purpose:** PCI shared-memory device spec for inter-VM/host shared regions with optional peer interrupts.
- **Key symbols/config:** BAR0 regs, BAR1 MSI-X table/PBA (doorbell mode), BAR2 shared memory; `IVPosition`, Doorbell encoding (`peer_id` high16, vector low16).
- **Dependencies/integration:** Optional ivshmem server distributes shared memory FD + eventfds via UNIX socket protocol.
- **Risks/study notes:** Revision 0/1 behavior differences (BAR2 readiness, INTx semantics); protocol has known historical incompatibility and limited introspection for setup state.

## `pci-ids.rst`
- **Purpose:** Registry of QEMU-assigned PCI vendor/device IDs.
- **Key symbols/config:** Vendor IDs `1af4` and `1b36`; virtio modern range offset logic; reserved/experimental ranges; key assignments (e.g., ivshmem `1af4:1110`, acpi-erst `1b36:0012`).
- **Dependencies/integration:** Cross-references other spec docs for individual devices.
- **Risks/study notes:** `10f0-10ff` marked experimental only; production/upstream devices should obtain formal assignment.

## `pci-serial.rst`
- **Purpose:** Spec for PCI wrappers over 16550 UART(s).
- **Key symbols/config:** `pci-serial` (`1b36:0002`), `pci-serial-2x` (`0003`), `pci-serial-4x` (`0004`); BAR0 IO layout increments per UART by 8 bytes.
- **Dependencies/integration:** Linux out-of-box support; Windows INF provided (`docs/qemupciserial.inf`).
- **Risks/study notes:** Simple device, but guests must map IO BAR correctly for multiport offsets.

## `pci-testdev.rst`
- **Purpose:** Low-level BAR/access behavior test device.
- **Key symbols/config:** Up to BAR0/1/2; BAR0/1 include `PCITestDevHdr` with per-test width/offset/data/count/name; BAR2 optional 64-bit large mem BAR via `membar=`.
- **Dependencies/integration:** Used by guest and qtest-style validation of BAR typing/sizing/access widths.
- **Risks/study notes:** BAR0/1 may be IO or MMIO; tests are append-only by index, so probe logic should stop on unsupported width.

## `ppc-spapr-hcalls.rst`
- **Purpose:** Documents private pseries hypercalls implemented by QEMU (`0xf000+`).
- **Key symbols/config:** `H_RTAS (0xf000)` forwards RTAS calls; `H_LOGICAL_MEMOP (0xf001)` supports copy/xor on GPA with element-size encoding.
- **Dependencies/integration:** Used by firmware/real-mode guest paths where direct IO is constrained.
- **Risks/study notes:** Performance motivation for `H_LOGICAL_MEMOP` is explicit (framebuffer operations); argument validation returns `H_PARAMETER`.

## `ppc-spapr-hotplug.rst`
- **Purpose:** sPAPR dynamic reconfiguration model for CPU/mem/PCI/PHB/VIO hotplug.
- **Key symbols/config:** DRC metadata properties (`ibm,drc-*` arrays), RTAS calls (`set-indicator`, `get-sensor-state`, `ibm-configure-connector`), hotplug event payload formats (legacy vs modern).
- **Dependencies/integration:** Guest-host protocol uses RTAS + EPOW/check-exception eventing; capability negotiated via `ibm,client-architecture-support`.
- **Risks/study notes:** Multiple identifier forms in events (index/count/name/count-indexed) require precise decoding; memory DR nodes (`ibm,dynamic-memory*`) are versioned and guest-capability-dependent.

## `ppc-spapr-numa.rst`
- **Purpose:** Explains pseries NUMA associativity/reference-point mechanics and QEMU translation of user distances.
- **Key symbols/config:** `ibm,associativity`, `ibm,associativity-reference-points`; kernel distance ladder `10/20/40/80/160`; QEMU 5.2+ mapping ranges.
- **Dependencies/integration:** Behavior depends on guest kernel interpretation, not SLIT-style explicit matrix.
- **Risks/study notes:** Translation is approximate; asymmetric and non-transitive user topologies are unsupported or lossy.

## `ppc-spapr-uv-hcalls.rst`
- **Purpose:** Summarizes ultravisor-related hcalls for PPC Protected Execution/SVM.
- **Key symbols/config:** Reserved range `0xEF00-0xEF80`; documented `H_TPM_COMM (0xef10)` operations (`EXECUTE`, `CLOSE_SESSION`) with strict buffer size/addr rules.
- **Dependencies/integration:** UV uses hypervisor mediation to reach host TPM/TPM RM with session-key-protected payload semantics.
- **Risks/study notes:** Access can be administratively denied (`H_FUNCTION`); max request size (4KB in, out buffer at least 4KB) is easy to violate.

## `ppc-spapr-xive.rst`
- **Purpose:** pseries-level XIVE mode negotiation and runtime mode matrix (XICS vs native XIVE).
- **Key symbols/config:** Machine `ic-mode` (`xics|xive|dual`), CAS byte-23 negotiation, `kernel_irqchip` interactions, IRQ number space map (`0x0000..0x1FFF` partitions).
- **Dependencies/integration:** Depends on CPU type (POWER9+) and KVM host capabilities; fallback to emulated XIVE where needed.
- **Risks/study notes:** Many failure modes are configuration-dependent (documented QEMU errors/warnings); nested KVM constraints can force emulation or incompatibility.

## `ppc-xive.rst`
- **Purpose:** Architectural model of POWER9 XIVE internals and QEMU component mapping.
- **Key symbols/config:** IVSE/IVRE/IVPE engines; key tables ESB/EAS/END/NVT/TCTX; TIMA ring views and core registers (PIPR/IPB/CPPR/NSR).
- **Dependencies/integration:** QEMU model classes (`XiveSource`, `XiveRouter`, `XiveTCTX`, etc.) map architectural functions into emulation.
- **Risks/study notes:** Understanding PQ state machine and END/EQ routing is essential for interrupt-debugging correctness.

## `pvpanic.rst`
- **Purpose:** Guest panic/shutdown signaling device to QEMU/QMP.
- **Key symbols/config:** ISA default port `0x505` or PCI MMIO BAR0 byte; bits: panic(0), guest-handled panic(1), regular shutdown(2); ACPI `QEMU0001` methods `RDPT/WRPT`.
- **Dependencies/integration:** Management stack consumes `GUEST_PANICKED` events or runstate polling.
- **Risks/study notes:** Software must only set mutually recognized bits; host-policy distinction between panic handled-by-host vs handled-by-guest is encoded in bit choice.

## `rapl-msr.rst`
- **Purpose:** QEMU userspace emulation path for selected Intel RAPL MSRs via KVM MSR filtering.
- **Key symbols/config:** MSRs `0x606/0x610/0x611/0x614`; helper process `qemu-vmsr-helper`; enable with `-accel kvm,rapl=true,rapl-helper-socket=...`.
- **Dependencies/integration:** Periodic QEMU thread samples host thread scheduling stats and host package energy counters, then apportions to virtual packages.
- **Risks/study notes:** Intel-only; package plane only currently; startup fails if host RAPL sysfs unavailable; approximation quality depends on scheduler-tick accounting.

## `riscv-aia.rst`
- **Purpose:** Defines RISC-V AIA support modes on `virt` for TCG/KVM.
- **Key symbols/config:** Modes `aia=aplic` and `aia=aplic-imsic`; KVM property `riscv-aia` (`auto|hwaccel|emul`) affects in-kernel IMSIC provisioning.
- **Dependencies/integration:** Emulation split depends on accelerator and `kernel-irqchip` mode, especially for s-mode controllers.
- **Risks/study notes:** Same user-visible behavior, different emulation ownership; developers must track which layer (QEMU vs KVM) owns each controller in each mode.

## `riscv-iommu.rst`
- **Purpose:** RISC-V IOMMU 1.0 emulation docs for PCI (`riscv-iommu-pci`) and platform (`riscv-iommu-sys`) forms.
- **Key symbols/config:** Default PCI ID `1b36:0014`; options include `ioatc-limit`, `intremap`, `ats`, `off`, `s-stage`, `g-stage`, `hpm-counters`.
- **Dependencies/integration:** Linux support baseline noted (v6.13+), VFIO passthrough still not mainline as of cited state; `virt` supports both device models.
- **Risks/study notes:** `iommu-sys` on `virt` has fixed capability set (no CLI tuning); behavior of group creation is kernel-driver policy, not command-order dependent.

## `rocker.rst`
- **Purpose:** Full programming guide for Rocker virtual switch device (registers, DMA rings, ports, OF-DPA flows/groups).
- **Key symbols/config:** PCI `1b36:0006`, BAR0/BAR1 layout, descriptor ring regs and TLV payload format, MSI-X vector assignments, extensive flow/group TLV schemas.
- **Dependencies/integration:** Requires driver-level ring/credit/interrupt handling and OF-DPA control-plane integration.
- **Risks/study notes:** High complexity and strict alignment/endianness rules; credit-based interrupt semantics and TLV compatibility rules are key correctness hotspots.

## `sev-guest-firmware.rst`
- **Purpose:** QEMU parsing interface for OVMF GUIDed table entries used by AMD SEV/SEV-ES launch logic.
- **Key symbols/config:** Footer GUID `96b582de-...` near top of firmware image; entry GUIDs for hashes, secrets, and SEV-ES reset block.
- **Dependencies/integration:** QEMU parses firmware image (`pc_sysfw_ovmf.c`), then uses entries for launch-secret injection, hash table placement, AP reset state setup.
- **Risks/study notes:** Backward scanning from footer and fixed GPA layout assumptions are brittle if firmware format diverges.

## `spdm.rst`
- **Purpose:** QEMU support for attaching external SPDM responder services to devices (example: NVMe).
- **Key symbols/config:** Device args `spdm_port` and `spdm_trans` (`doe` or `nvme` for NVMe); setup examples with SPDM-Utils/spdm-emu.
- **Dependencies/integration:** Requires external responder process and certificate chain compliance (PCIe r6.1 constraints mentioned).
- **Risks/study notes:** Operational success depends on external toolchain/certs; transport choice affects protocol path in guest/device interactions.

## `standard-vga.rst`
- **Purpose:** Spec for QEMU standard VGA variants (ISA/PCI/legacy-free secondary).
- **Key symbols/config:** PCI ID `1234:1111`; BAR0 framebuffer (default 16MB), BAR2 MMIO; legacy IO ports `0x3c0-0x3df` + bochs VBE ports; extended regs at MMIO `0x600`.
- **Dependencies/integration:** Variant selection via `-vga std` / `-device VGA` / `-device isa-vga` / `-device secondary-vga`.
- **Risks/study notes:** Legacy-free variant lacks ROM/VGA class behavior; MMIO register presence tied to PCI revision (>=2 for extended registers).

## `tpm.rst`
- **Purpose:** End-to-end TPM frontend/backend interfaces in QEMU (TIS/CRB/SPAPR/I2C + passthrough/emulator).
- **Key symbols/config:** ACPI ID `PNP0C31`; fw_cfg `"etc/tpm/config"` layout; PPI shared-memory table layout and firmware capability bitmap; backend options (`-tpmdev passthrough|emulator`).
- **Dependencies/integration:** Requires firmware ACPI support, optional swtpm control channel, and backend-specific constraints (migration disabled for passthrough).
- **Risks/study notes:** Interface/firmware/backend coupling is heavy; TPM state migration requires strict source/destination symmetry in QEMU+swtpm configuration.

## `virt-ctlr.rst`
- **Purpose:** Minimal MMIO virtual system controller for pure-virtual machine host commands.
- **Key symbols/config:** 256-byte MMIO; `features` reg at `0x00` (currently power-control bit `0x01`), `command` reg at `0x04` (`noop/reset/halt/panic`).
- **Dependencies/integration:** Guest kernel writes command register to request host action.
- **Risks/study notes:** Spec is intentionally evolvable; consumers should feature-detect instead of assuming fixed command set.

## `vmcoreinfo.rst`
- **Purpose:** Defines `fw_cfg` channel (`etc/vmcoreinfo`) for guest-provided dump metadata.
- **Key symbols/config:** 16-byte structure with host/guest format, size, physical address; supports `VMCOREINFO_FORMAT_ELF`.
- **Dependencies/integration:** QEMU appends provided ELF note to dumps; special handling for Linux `VMCOREINFO` note and `NUMBER(phys_base)`.
- **Risks/study notes:** Only full 16-byte writes are valid; size and target-bitness constraints apply (<1MB note, matching target class).

## `vmgenid.rst`
- **Purpose:** VM Generation ID device for guest detection of clone/snapshot/config changes.
- **Key symbols/config:** ACPI `QEMUVGID` SSDT device + GPE notify (`_E05`), fw_cfg blobs `/etc/vmgenid_guid` and `/etc/vmgenid_addr`, command-line `guid=` (`auto` supported).
- **Dependencies/integration:** Firmware allocates/addresses GUID blob and writes back address to QEMU via fw_cfg DMA; QEMU updates GUID and notifies guest.
- **Risks/study notes:** Endianness representation differs between internal storage and user-facing GUID strings; address persistence via VMState is necessary for runtime updates.

## `vmw_pvscsi-spec.rst`
- **Purpose:** VMware PVSCSI shared-memory/ring interface reference derived from Linux driver behavior.
- **Key symbols/config:** 1-page register area + rings area (request/completion/message + ring state); interrupt mask/status registers and legacy/MSI/MSI-X modes.
- **Dependencies/integration:** Driver startup/shutdown/send/abort/completion sequences are explicit and command-order dependent.
- **Risks/study notes:** Optional message ring and interrupt masking semantics require careful fallback handling; ring setup ordering is important for interoperability.

