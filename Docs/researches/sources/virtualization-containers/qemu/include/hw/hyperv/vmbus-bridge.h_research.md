# Research: sources/virtualization-containers/qemu/include/hw/hyperv/vmbus-bridge.h

Source group: `group-036385-3213c71bde79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/hyperv/dynmem-proto.h`
- **Purpose:** Wire-format contract for Hyper-V Dynamic Memory (ballooning, hot-add, hot-remove) messages between guest and host in QEMU.
- **Important symbols/config:** Version macros (`DYNMEM_MAKE_VERSION`, `DYNMEM_PROTOCOL_VERSION_*`), message IDs (`enum dm_message_type`), core header (`struct dm_header`), capability bits (`union dm_caps`), PFN range encoding (`union dm_mem_page_range`), and all transaction structs (`dm_version_*`, `dm_capabilities*`, `dm_status`, `dm_balloon*`, `dm_unballoon*`, `dm_hot_add*`, `dm_hot_remove*`, `dm_info_*`).
- **Dependencies:** Uses QEMU packing annotations (`QEMU_PACKED`) and fixed-width integer types; assumes surrounding Hyper-V transport layer handles delivery/order.
- **Integration role:** Shared ABI surface used by Hyper-V balloon device/driver code to parse/build exact binary messages and negotiate protocol capabilities by guest OS generation.
- **Risks:** Bitfields and packed structs are ABI-sensitive (compiler/endianness/layout assumptions); flexible arrays require strict bounds checking; `size`/`range_count` mismatches can cause parsing bugs; reserved fields must be zeroed for compatibility.
- **Study notes:** Track protocol evolution gates (0.3/1.0/2.0), especially where hot-remove and info messages appear; verify every sender path sets `hdr.size` consistently with flexible payloads.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hv-balloon.h`
- **Purpose:** Declares the QOM type for QEMU’s Hyper-V dynamic memory device object.
- **Important symbols/config:** `TYPE_HV_BALLOON`, `OBJECT_DECLARE_SIMPLE_TYPE(HvBalloon, HV_BALLOON)`.
- **Dependencies:** QOM object system (`qom/object.h`).
- **Integration role:** Minimal public type declaration that allows other modules to reference/create/check the Hyper-V balloon device class.
- **Risks:** Very thin header; most behavior is elsewhere, so type-name mismatches can break object lookup/registration silently at runtime.
- **Study notes:** Pair with implementation/registration site to map lifecycle hooks and how this type consumes `dynmem-proto.h`.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hvgdk.h`
- **Purpose:** Small top-level definitions for Microsoft Hyper-V guest interface flavor used by mshv path.
- **Important symbols/config:** `HVGDK_H_VERSION`, `enum hv_unimplemented_msr_action`.
- **Dependencies:** None beyond standard C enum usage.
- **Integration role:** Supplies policy enum used when configuring behavior for unknown/unimplemented MSR accesses.
- **Risks:** Semantic mismatch with kernel/userspace expectations if enum values drift.
- **Study notes:** Cross-check where `hv_unimplemented_msr_action` is consumed in partition property setup.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hvgdk_mini.h`
- **Purpose:** Large userspace ABI subset for `/dev/mshv*` guest-side interactions: register IDs, intercept/message structs, ioctl constants, and x86 MSR/constants.
- **Important symbols/config:** `hv_register_name` enum, intercept enums/types, register value unions, VP register get/set input structs, SynIC MSR constants, `hv_message_type` and message headers, IO/MMIO intercept payload structs, hypercall IDs (`HVCALL_*`), ioctl definitions (`MSHV_*`), translation flags, page-size macros.
- **Dependencies:** Kernel ioctl macros/types (`_IOW`, `_IOWR`), QEMU macros (`QEMU_PACKED`, `BIT`), and forward-declared mshv ioctl payload structs from adjacent headers.
- **Integration role:** Core bridge header allowing QEMU to speak mshv ioctl/hypercall ABI and decode intercept traffic in a stable binary layout.
- **Risks:** ABI fragility from packed/bitfield layout; duplicated architectural constants can diverge from kernel; many variable-length tails (`[]`, `[0]`) demand strict size validation.
- **Study notes:** Build a map from `HV_X64_REGISTER_*` to migration/state paths; confirm intercept struct sizes against kernel headers in CI or compile-time assertions.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hvhdk.h`
- **Purpose:** Host-side mshv type definitions for partition properties, GVA translation results, and intercept-result registration payloads.
- **Important symbols/config:** `struct hv_input_set_partition_property`, `union hv_partition_synthetic_processor_features`, `enum/union hv_translate_gva_result*`, `hv_input/output_translate_virtual_address`, intercept result parameter structs/unions.
- **Dependencies:** Depends on enums defined in mini headers (`hv_partition_property_code`, `hv_intercept_type`, `hv_unimplemented_msr_action`).
- **Integration role:** Encodes host-management hypercall inputs/outputs that configure partition capabilities and exception handling policy.
- **Risks:** Dense feature bitfield can be mis-set, exposing unsupported features; typo in comments (`hva`/`gva`) hints potential maintenance confusion; packed structs require exact field widths.
- **Study notes:** Trace which feature bits QEMU actually sets versus defaults; verify translate-GVA result handling covers all failure codes.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hvhdk_mini.h`
- **Purpose:** Minimal host-interface constants/enums for partition properties and GPA mapping flags.
- **Important symbols/config:** `HVHVK_MINI_VERSION`, `enum hv_partition_property_code`, GPA permission/cache/large-page flags, generic set helpers (`HV_GENERIC_SET_*`), `HV_PFN_RNG_PAGEBITS`.
- **Dependencies:** Consumed by host-facing control paths (`hvhdk.h` and ioctl/hypercall setup logic).
- **Integration role:** Canonical numeric IDs/flags for property programming and memory mapping semantics in mshv host integration.
- **Risks:** Wrong property codes/flag composition can produce subtle hypervisor misconfiguration; potential typo-like naming (`HVHVK_MINI_VERSION`) may indicate churn.
- **Study notes:** Audit call sites for bitmask hygiene (`*_MASK`), and whether unsupported property codes are gated per host version.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hyperv-proto.h`
- **Purpose:** Generic Hyper-V guest/hypervisor protocol constants and base structs for hypercalls, SynIC messages/events, and synthetic debugger control.
- **Important symbols/config:** Hypercall status codes, hypercall numbers (`HV_POST_MESSAGE`, `HV_SIGNAL_EVENT`, debug hypercalls), message type constants, `hyperv_post_message_input`, `hyperv_signal_event_input`, SynIC page structs, event bitmap structs, debug session/send/receive structs and option flags.
- **Dependencies:** `qemu/bitmap.h` for `DECLARE_BITMAP`, `BIT()` macro usage.
- **Integration role:** Shared protocol vocabulary used by Hyper-V core services in QEMU (`hyperv.h` APIs and implementations).
- **Risks:** Inconsistent packed attributes (`__attribute__((__packed__))` vs normal structs) require careful ABI review; constants overlap with newer mshv-specific headers and could drift.
- **Study notes:** Compare message-type namespace with `hvgdk_mini.h` to understand overlap vs specialization.

### `sources/virtualization-containers/qemu/include/hw/hyperv/hyperv.h`
- **Purpose:** Public API for QEMU Hyper-V core services: SynIC routing, message/event delivery, hypercall handlers, synthetic debugger hooks, and feature toggles.
- **Important symbols/config:** `HvSintRoute` lifecycle APIs, message/event handler registration (`hyperv_set_msg_handler`, `hyperv_set_event_flag_handler`), hypercall entry points (`hyperv_hcall_*`), SynIC management (`hyperv_synic_*`), synthetic debug message model (`HvSynDbgMsg`, `HvSynDbgHandler`).
- **Dependencies:** CPU/core types, hwaddr, event notifier, and protocol structs from `hyperv-proto.h`.
- **Integration role:** Central integration surface linking vCPU hypercall execution with subsystems such as VMBus and synthetic debugger transport.
- **Risks:** Callback and async route semantics can cause reentrancy/order issues; connection-ID handler registration must avoid collisions; typo in API name (`retreive`) is compatibility debt.
- **Study notes:** Follow call graph from `hyperv_hcall_post_message/signal_event` into VMBus connection IDs to understand end-to-end guest-host signaling.

### `sources/virtualization-containers/qemu/include/hw/hyperv/vmbus-bridge.h`
- **Purpose:** Declares sysbus root bridge device for Hyper-V VMBus in QEMU.
- **Important symbols/config:** `TYPE_VMBUS_BRIDGE`, `struct VMBusBridge` (`irq`, `bus`), QOM declaration, `vmbus_bridge_find()` helper.
- **Dependencies:** SysBus/QOM and `vmbus.h`.
- **Integration role:** Anchors VMBus into machine topology and provides lookup path for components needing the singleton bridge.
- **Risks:** `object_resolve_path_type("", ...)` singleton lookup depends on object graph assumptions; multiple instances or naming changes can break discovery.
- **Study notes:** Inspect realize path to see when `irq` and `bus` are initialized and how it wires into Hyper-V SynIC interrupts.

### `sources/virtualization-containers/qemu/include/hw/hyperv/vmbus-proto.h`
- **Purpose:** Wire protocol definition for Hyper-V VMBus control messages, ring buffers, packets, and GPADL descriptors.
- **Important symbols/config:** VMBus versions and connection IDs, message IDs (`VMBUS_MSG_*`), packet types (`VMBUS_PACKET_*`), feature/channel flags, and payload structs (`initiate_contact`, `offer_channel`, `gpadl_*`, `open/close`, ring buffer and packet headers).
- **Dependencies:** QEMU packing macro on select structs; consumed by `vmbus.h` and implementation files.
- **Integration role:** Defines exact guest/host binary protocol for channel lifecycle and data-plane packet framing.
- **Risks:** Mixed packed/non-packed structs with flexible arrays can break ABI if compiler padding differs; version negotiation handling must match guest expectations; ring index math mistakes can corrupt channels.
- **Study notes:** Map each `VMBUS_MSG_*` to handler implementation and verify status/error paths for channel offer/open/GPADL teardown.

### `sources/virtualization-containers/qemu/include/hw/hyperv/vmbus.h`
- **Purpose:** Main object model and API for QEMU VMBus devices/channels/GPADLs and ring-buffer data movement.
- **Important symbols/config:** QOM types (`VMBus`, `VMBusDevice`), `VMBusDeviceClass` callbacks (`open_channel`, `close_channel`, `chan_notify_cb`, etc.), request abstraction (`VMBusChanReq`), send/recv primitives, GPADL ref/lifetime APIs, scatter-gather map/unmap helpers.
- **Dependencies:** QEMU device, DMA, VMState, UUID, and protocol headers.
- **Integration role:** Core host-side framework for implementing synthetic devices over Hyper-V VMBus, including migration-visible device state and DMA-backed packet I/O.
- **Risks:** Complex ownership/lifetime (channels, GPADLs, requests) can leak or UAF; ring-buffer reserve/send/recv sequencing is error-prone; DMA map/unmap misuse can cause data corruption/security bugs.
- **Study notes:** Focus on invariants across `reserve -> send` and `recv_start -> peek/pop -> done`; verify device subclasses honor callback contracts and completion semantics.

