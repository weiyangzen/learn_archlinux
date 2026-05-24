# Research: sources/base-system/iproute2/include/uapi/linux/can/netlink.h

Source group: `group-003328-b0db8be6ea6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/linux/can/netlink.h`

**Purpose**
Defines the CAN userspace ABI for netlink/rtnetlink configuration and reporting. This is the shared contract between kernel CAN drivers/subsystem and userspace tools (notably `iproute2`) for link setup, capabilities, and runtime state.

**Important symbols and configuration surface**
- `struct can_bittiming`, `struct can_bittiming_const`, `struct can_clock`: timing model, hardware timing limits, and controller clock.
- `enum can_state`: operational/error states (`ERROR_ACTIVE` through `SLEEPING`).
- `struct can_berr_counter`: TX/RX error counters.
- `struct can_ctrlmode` + `CAN_CTRLMODE_*` bitflags: core mode toggles, including Classic CAN, CAN FD, and CAN XL-related controls.
- `struct can_device_stats`: aggregate controller/bus error statistics.
- `IFLA_CAN_*` enum: top-level netlink attributes for CAN link config/state, including FD/XL timing, TDC, PWM, termination, bitrate limits, and extended ctrlmode nesting.
- Nested attribute enums:
  - `IFLA_CAN_TDC_*` for FD/XL transmitter delay compensation fields.
  - `IFLA_CAN_CTRLMODE_*` for extended ctrlmode metadata (e.g., supported flags).
  - `IFLA_CAN_PWM_*` for FD/XL PWM tuning fields.
- `CAN_TERMINATION_DISABLED` and comment-defined termination range semantics (`1..65535` ohms, `0` disabled).

**Dependencies**
- Direct: `<linux/types.h>` for fixed-width UAPI types.
- Semantic coupling (documented in comments): kernel CAN bittiming definitions in `include/linux/can/bittiming.h`.
- Protocol coupling: rtnetlink attribute parsing/serialization on both kernel and userspace sides.

**Integration role**
Acts as ABI glue for CAN link management via netlink (`RTM_NEWLINK`/`RTM_GETLINK` with CAN-specific attributes). iproute2 uses this header to encode/decode exactly what kernel CAN drivers expose and accept.

**Risks / gotchas**
- ABI stability risk if enum ordering/value compatibility is broken; additions must remain append-only.
- Unit mistakes are easy: e.g., `sample_point` is in 0.1%, `tq` in ns, segments in TQ counts.
- `can_ctrlmode.mask` vs `flags` misuse can cause unintended mode writes.
- Feature flags for FD/XL/TDC/PWM may be accepted syntactically but unsupported by specific hardware/driver.
- Termination semantics: `0` is a special disable value, not an ohmic value.

**Study notes**
- Trace how each `IFLA_CAN_*` attribute maps to payload types and nesting in kernel CAN netlink handlers.
- Cross-check driver capability reporting vs `IFLA_CAN_CTRLMODE_SUPPORTED` and ctrlmode bitmask behavior.
- Validate FD/XL-specific fields together with driver/hardware support paths, not in isolation.

---

## `sources/base-system/iproute2/include/uapi/linux/can/vxcan.h`

**Purpose**
Defines the minimal UAPI attribute namespace for `vxcan` netlink link info exchange.

**Important symbols and configuration surface**
- `VXCAN_INFO_UNSPEC`
- `VXCAN_INFO_PEER`
- `VXCAN_INFO_MAX` (`__VXCAN_INFO_MAX - 1` pattern)

**Dependencies**
- No explicit includes; relies on generic enum constants and netlink attribute handling conventions.

**Integration role**
Used inside link-kind-specific netlink data (`vxcan`) to describe peer linkage when creating/configuring virtual CAN pair interfaces (conceptually similar to virtual paired link devices).

**Risks / gotchas**
- Very small surface area means behavior depends heavily on surrounding generic link message structure.
- Enum value compatibility must remain stable; future extensions should append before `__VXCAN_INFO_MAX`.
- Peer attribute nesting/format must match kernel/userspace expectations exactly.

**Study notes**
- Follow usage in kernel `vxcan` implementation and iproute2 `vxcan` link parser to confirm message nesting and peer creation flow.
- Verify how `VXCAN_INFO_PEER` is embedded within broader `IFLA_LINKINFO/IFLA_INFO_DATA` handling.

