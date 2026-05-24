# Research: sources/base-system/systemd/src/include/uapi/linux/can/netlink.h

Source group: `group-008673-b3081b4c02b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/include/uapi/linux/can/netlink.h`

**Purpose**
Defines Linux UAPI types, flags, and netlink attribute IDs for configuring and introspecting CAN/CAN FD/CAN XL interfaces via rtnetlink (`IFLA_CAN_*` namespace). This is ABI-facing header material shared between kernel and userspace.

**Important symbols / configuration surface**
- Data structs: `can_bittiming`, `can_bittiming_const`, `can_clock`, `can_berr_counter`, `can_ctrlmode`, `can_device_stats`.
- State model: `enum can_state` (`ERROR_ACTIVE` through `SLEEPING`).
- Controller mode bit flags: `CAN_CTRLMODE_*` including classic options (loopback/listen-only), FD options, and newer XL/TDC/TMS-related flags.
- Netlink attribute enums:
  - Main CAN link attrs: `IFLA_CAN_*` (timing, restart, error counters, FD/XL timing, bitrate consts, TDC, PWM, extended ctrlmode).
  - Nested attr sets: `IFLA_CAN_TDC_*`, `IFLA_CAN_CTRLMODE_*`, `IFLA_CAN_PWM_*`.
- Termination constant: `CAN_TERMINATION_DISABLED` with documented u16 ohm range.

**Dependencies**
- Includes only `<linux/types.h>` for fixed-width UAPI integer types.
- Comments reference additional semantic definitions in `include/linux/can/bittiming.h` for TDC/PWM details, implying coordination with kernel-internal CAN timing logic.

**Integration role**
- Consumed by userspace networking tools/libraries (e.g., rtnetlink clients) and kernel CAN drivers/subsystems to keep attribute IDs and struct layouts synchronized.
- Acts as the contract for CAN device setup/reporting through `RTM_{GET,SET}LINK` CAN attributes.

**Risks / compatibility concerns**
- ABI stability is critical: enum value/order and struct field layout changes can break userspace.
- Feature growth (FD/XL/TDC/PWM) increases risk of partial support mismatches between tools, kernels, and drivers.
- `can_ctrlmode.mask`/`flags` semantics require careful use; setting unknown bits can cause rejected config or silent incompatibility.

**Study notes**
- Track “add new constants above here” markers: they encode extensibility rules while preserving max-sentinel patterns.
- Read alongside kernel CAN netlink handling and `bittiming.h` to understand validation rules and which attrs are mutable vs report-only.
- Distinguish capability attrs (`*_CONST`, supported bits) from operational attrs (actual timing/state values).

---

## FILE: `sources/base-system/systemd/src/include/uapi/linux/can/vxcan.h`

**Purpose**
Minimal UAPI enum for `vxcan` netlink link-info attributes, primarily defining peer-link metadata keying.

**Important symbols / configuration surface**
- `VXCAN_INFO_UNSPEC`
- `VXCAN_INFO_PEER`
- Sentinel/max pattern: `__VXCAN_INFO_MAX`, `VXCAN_INFO_MAX`.

**Dependencies**
- No includes; standalone enum-only UAPI fragment.

**Integration role**
- Used in rtnetlink link creation/config messaging for virtual CAN tunnel/pair interfaces (`vxcan`), analogous to other virtual link types that carry peer parameters.

**Risks / compatibility concerns**
- Small surface but still ABI-sensitive: enum IDs must remain stable across kernel/userspace.
- Limited documented attrs here means behavior understanding depends on corresponding vxcan netlink implementation.

**Study notes**
- Review with vxcan driver/link-kind netlink parser to map `VXCAN_INFO_PEER` payload shape.
- Compare pattern to `veth`/other peer-style virtual interfaces for expected netlink nesting conventions.

