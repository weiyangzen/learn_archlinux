# Research: sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_balloon.h

Source group: `group-036459-bd88b3c95519`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/pci_regs.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/pci_regs.h)
- **Purpose:** Canonical PCI/PCIe register offsets, bitfields, capability IDs, and extended-capability layouts used by emulation and guest-facing device models.
- **Key symbols/config:** `PCI_*` core config-space offsets; BAR masks/types; capability IDs (`PCI_CAP_ID_*`, `PCI_EXT_CAP_ID_*`); large blocks for AER, SR-IOV, ATS/PRI/PASID, ACS, DPC, DOE, IDE, NPEM, etc.
- **Dependencies:** Pure macro header; assumes integer types/macros (including `__GENMASK`) are available from broader build headers.
- **Integration role:** Shared ABI constants for PCI config parsing/serialization in QEMU and related components; prevents magic numbers across subsystems.
- **Risks:** Very high drift risk vs upstream kernel/spec revisions; incorrect bit use causes silent misconfiguration; mixed legacy/new definitions increase confusion.
- **Study notes:** Read in layers: base header → capabilities → PCIe capability block → extended capabilities; trace only features actually enabled by your device model.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/qemu_fw_cfg.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/qemu_fw_cfg.h)
- **Purpose:** ABI for QEMU `fw_cfg` firmware configuration channel.
- **Key symbols/config:** Entry selectors (`FW_CFG_*`), selector flags (`WRITE_CHANNEL`, `ARCH_LOCAL`), DMA control bits, `fw_cfg_file`, `fw_cfg_dma_access`, vmcoreinfo structures.
- **Dependencies:** `standard-headers/linux/types.h`.
- **Integration role:** Used by firmware/guest loaders to fetch boot params, kernel/initrd metadata, file directory, and optional DMA-based transfer.
- **Risks:** Endianness/packing mismatches and selector misuse can break boot-time config discovery.
- **Study notes:** Focus on `FW_CFG_FILE_DIR` + `fw_cfg_file` flow and DMA path (`FW_CFG_VERSION_DMA`).

## [sources/virtualization-containers/qemu/include/standard-headers/linux/sysinfo.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/sysinfo.h)
- **Purpose:** Userspace-visible `struct sysinfo` layout.
- **Key symbols/config:** `SI_LOAD_SHIFT`; uptime/load/memory/swap/process fields; compatibility padding.
- **Dependencies:** `types.h`.
- **Integration role:** Preserves kernel/userspace ABI for system-stat reporting.
- **Risks:** Architecture-size assumptions (`unsigned long`) and padding are ABI-sensitive.
- **Study notes:** Treat as fixed wire layout, not an internal model struct.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/types.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/types.h)
- **Purpose:** Stub marker that Linux scalar types are provided externally in QEMU (`osdep.h` path).
- **Key symbols/config:** No declarations; comment-only.
- **Dependencies:** External build environment.
- **Integration role:** Keeps imported Linux headers compiling without redefining base types.
- **Risks:** Hidden dependency; breaks if include ordering changes.
- **Study notes:** Important as policy, not content.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/udmabuf.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/udmabuf.h)
- **Purpose:** UAPI for creating dma-buf objects from memfd-backed ranges.
- **Key symbols/config:** `udmabuf_create`, list variants, `UDMABUF_CREATE*` ioctls, `UDMABUF_FLAGS_CLOEXEC`.
- **Dependencies:** `types.h`, ioctl macros from surrounding headers/toolchain.
- **Integration role:** Enables zero-copy sharing between guest/host graphics/media paths.
- **Risks:** Variable-length list ABI and offset/size validation are critical.
- **Study notes:** Compare single-range vs multi-item creation paths.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/vhost_types.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/vhost_types.h)
- **Purpose:** Common vhost userspace/kernel ABI structs and feature bits.
- **Key symbols/config:** vring control structs, IOTLB messaging (`vhost_msg`, `_v2`), memory region tables, backend feature flags, vhost-scsi/vdpa helper structs.
- **Dependencies:** `types.h`, `virtio_config.h`, `virtio_ring.h`.
- **Integration role:** Core contract for vhost acceleration setup from userspace hypervisors.
- **Risks:** Address/permission mistakes in IOTLB or vring addresses can corrupt memory.
- **Study notes:** Trace lifecycle: set memory → set vring addr/state → backend feature negotiation.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_9p.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_9p.h)
- **Purpose:** Virtio-9p device config ABI.
- **Key symbols/config:** `VIRTIO_9P_MOUNT_TAG`, `virtio_9p_config` with variable-length tag.
- **Dependencies:** `virtio_types.h`, `virtio_ids.h`, `virtio_config.h`.
- **Integration role:** Communicates mount tag from host to guest filesystem client.
- **Risks:** Tag length handling and packed layout assumptions.
- **Study notes:** Minimal header; behavior lives in protocol implementation.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_balloon.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_balloon.h)
- **Purpose:** Virtio balloon feature/config/stat ABI.
- **Key symbols/config:** feature bits (`STATS_VQ`, `FREE_PAGE_HINT`, `REPORTING`), `virtio_balloon_config`, stat tags `VIRTIO_BALLOON_S_*`, packed `virtio_balloon_stat`.
- **Dependencies:** `types.h`, virtio core headers.
- **Integration role:** Guest-host memory pressure coordination and telemetry.
- **Risks:** Packed stat struct and legacy field aliasing can cause compatibility bugs.
- **Study notes:** Separate config-plane (`num_pages/actual`) from stats/reporting queues.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_blk.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_blk.h)
- **Purpose:** Virtio block device ABI including modern discard/zeroes/secure-erase/zoned extensions.
- **Key symbols/config:** `VIRTIO_BLK_F_*`; `virtio_blk_config`; request opcodes (`_T_*`); request/response headers; zoned types/states.
- **Dependencies:** `types.h`, `virtio_ids.h`, `virtio_config.h`, `virtio_types.h`.
- **Integration role:** Defines config and virtqueue payloads for blk front/backends.
- **Risks:** Feature-gated fields must match negotiated bits; zoned commands add state-machine complexity.
- **Study notes:** Map each opcode to required payload + expected status byte.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_bt.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_bt.h)
- **Purpose:** Virtio Bluetooth config ABI.
- **Key symbols/config:** feature bits (`VND_HCI`, `MSFT_EXT`, `CONFIG_V2`), config enums, `virtio_bt_config` and `virtio_bt_config_v2`.
- **Dependencies:** `virtio_types.h`.
- **Integration role:** Negotiates vendor extensions and config layout for virtual BT controller.
- **Risks:** v1 vs v2 config struct mismatch.
- **Study notes:** Check feature `VIRTIO_BT_F_CONFIG_V2` before interpreting config bytes.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_config.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_config.h)
- **Purpose:** Cross-device virtio status and transport feature definitions.
- **Key symbols/config:** device status bits (`ACKNOWLEDGE`…`FAILED`), transport feature range, core features (`VERSION_1`, `ACCESS_PLATFORM`, `RING_PACKED`, `ADMIN_VQ`, etc.).
- **Dependencies:** `types.h`.
- **Integration role:** Baseline negotiation state machine for all virtio devices.
- **Risks:** Misordered status transitions or wrong feature polarity (`ACCESS_PLATFORM`) causes subtle failures.
- **Study notes:** Keep a strict feature-negotiation checklist per transport.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_console.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_console.h)
- **Purpose:** Virtio console/multiport control ABI.
- **Key symbols/config:** features (`SIZE`, `MULTIPORT`, `EMERG_WRITE`), `virtio_console_config`, control message struct/events.
- **Dependencies:** base + virtio core headers.
- **Integration role:** Serial/console channels and hotplug-like port control between host and guest.
- **Risks:** Event sequencing (`DEVICE_READY`, `PORT_READY`) matters for stable enumeration.
- **Study notes:** Understand control-vq event protocol, not just data queues.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_crypto.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_crypto.h)
- **Purpose:** Full virtio-crypto control/data path ABI.
- **Key symbols/config:** service/opcode composition, session create/destroy structs per algorithm class, data request headers, config capability masks/status codes.
- **Dependencies:** `types.h`, `virtio_types.h`, `virtio_ids.h`, `virtio_config.h`.
- **Integration role:** Defines offload protocol for cipher/hash/MAC/AEAD/AKCIPHER operations via control and data virtqueues.
- **Risks:** Very high complexity; many unions/padding fields and per-algorithm parameter contracts.
- **Study notes:** Model two phases explicitly: session management then per-request execution.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_fs.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_fs.h)
- **Purpose:** Virtio-fs config ABI.
- **Key symbols/config:** `virtio_fs_config` (`tag`, `num_request_queues`), shared-memory cap ID `VIRTIO_FS_SHMCAP_ID_CACHE`.
- **Dependencies:** base virtio headers.
- **Integration role:** Advertises fs tag and queue count for FUSE-over-virtio.
- **Risks:** Non-NUL tag semantics and queue scaling assumptions.
- **Study notes:** Pair with virtio PCI/MMIO shared memory capability handling.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_gpio.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_gpio.h)
- **Purpose:** Virtio GPIO protocol definitions.
- **Key symbols/config:** request types (`GET/SET_*`, `IRQ_TYPE`), direction/IRQ enums, config and request/response structs.
- **Dependencies:** `types.h`.
- **Integration role:** Remote GPIO control/events over virtqueues.
- **Risks:** Status model is minimal (`OK/ERR`), so backend-specific error detail is opaque.
- **Study notes:** Treat name retrieval (`GET_NAMES`) and IRQ queue as separate subprotocols.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_gpu.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_gpu.h)
- **Purpose:** Virtio GPU command/response/config ABI (2D, 3D, cursor, blob resources, capsets).
- **Key symbols/config:** feature bits (`VIRGL`, `EDID`, `RESOURCE_BLOB`, `CONTEXT_INIT`), ctrl opcodes, shared structs (`virtio_gpu_ctrl_hdr`, resource/scanout/capset structs), SHM IDs.
- **Dependencies:** `types.h`.
- **Integration role:** Wire format for guest GPU driver and host renderer/emulation.
- **Risks:** Fence/ring index semantics and blob memory modes are easy to misuse.
- **Study notes:** Start from opcode families and required payload struct per opcode.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_i2c.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_i2c.h)
- **Purpose:** Virtio I2C adapter request/response ABI.
- **Key symbols/config:** feature `ZERO_LENGTH_REQUEST`; out/in headers; flags (`FAIL_NEXT`, `M_RD`); status codes.
- **Dependencies:** `const.h`, `types.h`.
- **Integration role:** Encodes I2C message batches over virtio transport.
- **Risks:** Flag semantics affect transaction grouping and read/write interpretation.
- **Study notes:** Validate multi-message behavior around `FAIL_NEXT`.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_ids.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_ids.h)
- **Purpose:** Device ID registry for virtio and transitional PCI IDs.
- **Key symbols/config:** `VIRTIO_ID_*`, `VIRTIO_TRANS_ID_*`.
- **Dependencies:** none.
- **Integration role:** Central numeric mapping used across transports, discovery, and config parsing.
- **Risks:** ID drift breaks device binding.
- **Study notes:** Track newly added IDs (e.g., BT/GPIO/SPI) for feature coverage audits.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_input.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_input.h)
- **Purpose:** Virtio input config/event ABI.
- **Key symbols/config:** config selectors/subselectors, `virtio_input_config` union payload, `virtio_input_event`.
- **Dependencies:** `types.h`.
- **Integration role:** Exposes evdev-like capabilities and events to guests.
- **Risks:** Variable interpretation by `select/subsel` can be mishandled.
- **Study notes:** Treat config as a typed query interface, not fixed struct fields.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_iommu.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_iommu.h)
- **Purpose:** Virtio-IOMMU config/request/fault ABI.
- **Key symbols/config:** feature bits (`MAP_UNMAP`, `BYPASS`, `MMIO`), request types (attach/detach/map/unmap/probe), status/error codes, probe property formats, fault report struct.
- **Dependencies:** `types.h`.
- **Integration role:** Userspace/kernel guest drivers coordinate IOVA mappings and endpoint attachment.
- **Risks:** Domain/range/flag mistakes can map wrong memory or break isolation.
- **Study notes:** Follow exact request head/tail framing and property alignment guarantees.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_mem.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_mem.h)
- **Purpose:** Virtio-mem hotplug/unplug ABI and device model contract.
- **Key symbols/config:** features (`ACPI_PXM`, `UNPLUGGED_INACCESSIBLE`, `PERSISTENT_SUSPEND`), request/response types and states, `virtio_mem_config`.
- **Dependencies:** `types.h`, `virtio_types.h`, `virtio_ids.h`, `virtio_config.h`.
- **Integration role:** Dynamic memory capacity control per-device region/NUMA context.
- **Risks:** Busy/retry semantics and usable-region vs requested-size rules are easy to violate.
- **Study notes:** Internalize three sizes: `region_size`, `usable_region_size`, `requested_size`.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_mmio.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_mmio.h)
- **Purpose:** Register map for virtio over MMIO transport.
- **Key symbols/config:** register offsets for feature negotiation, queue setup, interrupts, shared memory regions, config generation.
- **Dependencies:** none.
- **Integration role:** Hardware-facing contract for ARM/SoC-style virtio devices.
- **Risks:** Legacy vs modern register expectations (`*_NO_LEGACY`) and 64-bit split register handling.
- **Study notes:** Build a strict init sequence from register order.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_net.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_net.h)
- **Purpose:** Comprehensive virtio-net ABI: feature bits, config, packet headers, control-vq commands, stats.
- **Key symbols/config:** many `VIRTIO_NET_F_*`; `virtio_net_config`; `virtio_net_hdr_v1` (+ hash/tunnel variants); control classes for RX/MAC/VLAN/MQ/offloads/coalescing/stats.
- **Dependencies:** types + virtio core + `if_ether.h`.
- **Integration role:** Main interop contract for guest NIC drivers and host vnet backends.
- **Risks:** Feature explosion; header layout changes depend on negotiated bits; control-vq payload sizing is error-prone.
- **Study notes:** Partition study: data plane header semantics first, then control-vq command families.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_pci.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_pci.h)
- **Purpose:** Virtio over PCI transport ABI, including legacy I/O layout, modern capabilities, and admin command framework.
- **Key symbols/config:** legacy offsets (`VIRTIO_PCI_*`), modern cap IDs/structs (`virtio_pci_cap`, `virtio_pci_common_cfg`), admin opcodes/status and device-parts/resource-object structs.
- **Dependencies:** `types.h`, `const.h`.
- **Integration role:** Core for PCI discovery, queue config, MSI-X routing, vendor/shared-memory config access, advanced admin operations.
- **Risks:** Mixing legacy/modern paths and capability parsing bugs can break device bring-up.
- **Study notes:** Separate three planes: legacy registers, modern caps/common cfg, admin queue protocol.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_pcidev.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_pcidev.h)
- **Purpose:** Message-based virtual PCI device operation ABI.
- **Key symbols/config:** `enum virtio_pcidev_ops`; variable-length `virtio_pcidev_msg`.
- **Dependencies:** `types.h`.
- **Integration role:** Encodes config/MMIO/interrupt actions as messages.
- **Risks:** Endianness and `size`/`data[]` interpretation differ by op type.
- **Study notes:** Validate op-specific constraints (CFG read/write sizes, MMIO memset semantics).

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_pmem.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_pmem.h)
- **Purpose:** Virtio-pmem config and flush request/response ABI.
- **Key symbols/config:** `VIRTIO_PMEM_F_SHMEM_REGION`, region config (`start/size`), flush req/resp.
- **Dependencies:** `types.h`, virtio core headers.
- **Integration role:** Provides persistent-memory region exposure + explicit flush command path.
- **Risks:** Flush completion handling critical for durability guarantees.
- **Study notes:** Tie `SHMEM_REGION_ID` to transport shared-memory capability enumeration.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_ring.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_ring.h)
- **Purpose:** Fundamental virtqueue ring data structures and helper logic.
- **Key symbols/config:** descriptor flags, event flags, `vring_desc/avail/used`, packed ring structs, legacy `vring_init/vring_size`, `vring_need_event`.
- **Dependencies:** `<stdint.h>`, `types.h`, `virtio_types.h`.
- **Integration role:** Shared low-level queue layout for virtually all virtio devices.
- **Risks:** Alignment, event suppression logic, and packed vs split ring handling are correctness-critical.
- **Study notes:** Master this header first for any virtio data-path debugging.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_rng.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_rng.h)
- **Purpose:** Minimal virtio-rng interface marker.
- **Key symbols/config:** includes only (no device-specific structs/features here).
- **Dependencies:** `virtio_ids.h`, `virtio_config.h`.
- **Integration role:** Signals that rng relies almost entirely on generic virtio queue semantics.
- **Risks:** Easy to assume missing per-device config when none exists.
- **Study notes:** Implementation details live outside this header.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_scmi.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_scmi.h)
- **Purpose:** Virtio SCMI feature and queue index definitions.
- **Key symbols/config:** features `P2A_CHANNELS`, `SHARED_MEMORY`; queue IDs `TX/RX`.
- **Dependencies:** `virtio_types.h`.
- **Integration role:** Lightweight contract for SCMI transport channel capabilities.
- **Risks:** Sparse ABI here means semantics are external/protocol-driven.
- **Study notes:** Map these queue IDs to SCMI command/event flows.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_scsi.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_scsi.h)
- **Purpose:** Virtio-SCSI request/response/event/config ABI.
- **Key symbols/config:** command req/resp structs (including PI variant), TMF and async notification control messages, config limits, feature bits, status/event enums.
- **Dependencies:** `virtio_types.h`.
- **Integration role:** SCSI transport over virtqueues for disks/tapes/etc.
- **Risks:** CDB/sense sizing and packed structs are ABI-sensitive; event handling complexity.
- **Study notes:** Distinguish commandq vs controlq vs eventq payload types.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_snd.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_snd.h)
- **Purpose:** Virtio sound device ABI (jacks, PCM, chmap, controls).
- **Key symbols/config:** config counts; virtqueue indices; rich request/event/status code space; PCM formats/rates; control-element metadata and value unions.
- **Dependencies:** `virtio_types.h`.
- **Integration role:** End-to-end control/data plane contract for virtual audio devices.
- **Risks:** Large enum spaces and union-heavy payloads increase parser/compatibility risk.
- **Study notes:** Study by domain: jack → PCM control/I/O → channel maps → controls.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_spi.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_spi.h)
- **Purpose:** Virtio SPI adapter capability/config and transfer descriptor ABI.
- **Key symbols/config:** SPI mode bits, `virtio_spi_config` capability masks/limits, `spi_transfer_head`, `spi_transfer_result`.
- **Dependencies:** `types.h`, `virtio_config.h`, `virtio_ids.h`, `virtio_types.h`.
- **Integration role:** Defines how guest describes per-transfer SPI parameters to host controller backend.
- **Risks:** Many timing/width/mode fields are capability-gated; invalid combinations likely.
- **Study notes:** Validate transfer headers against `mode_func_supported` and nbits masks.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_types.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_types.h)
- **Purpose:** Defines `__virtio16/32/64` abstraction types.
- **Key symbols/config:** typedefs plus note about legacy-native vs modern-little-endian interpretation.
- **Dependencies:** `types.h`.
- **Integration role:** Shared type language across all virtio ABI structs.
- **Risks:** Misunderstanding endian semantics causes on-wire incompatibility.
- **Study notes:** Types alone are not enough; interpretation depends on negotiated virtio version.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_vsock.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/virtio_vsock.h)
- **Purpose:** Virtio vsock config, event, and packet header ABI.
- **Key symbols/config:** feature `SEQPACKET`; `virtio_vsock_config`; packet header fields; type/op enums; shutdown/RW flags.
- **Dependencies:** `types.h`, `virtio_ids.h`, `virtio_config.h`.
- **Integration role:** Host-guest socket transport over virtqueues.
- **Risks:** Credit-based flow-control fields (`buf_alloc`, `fwd_cnt`) are easy to mishandle.
- **Study notes:** Follow connection state transitions (`REQUEST/RESPONSE/RST/SHUTDOWN`) carefully.

## [sources/virtualization-containers/qemu/include/standard-headers/linux/vmclock-abi.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/standard-headers/linux/vmclock-abi.h)
- **Purpose:** Shared-memory VM clock ABI intended to remain valid across live migration disruptions.
- **Key symbols/config:** `vmclock_abi` with magic/version, seqcount protection, disruption marker, status/flags, counter-period/time/error fields, leap metadata.
- **Dependencies:** `types.h`.
- **Integration role:** Exposes host-calibrated counter↔time mapping and disruption signaling to guest kernel/userspace.
- **Risks:** Reader must obey seqcount protocol; misuse can return inconsistent timestamps.
- **Study notes:** Understand minimal mode (disruption detection) vs advanced mode (precise calibration + error bounds).

