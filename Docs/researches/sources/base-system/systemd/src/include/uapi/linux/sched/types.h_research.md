# Research: sources/base-system/systemd/src/include/uapi/linux/sched/types.h

Source group: `group-008677-e830785c9806`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/include/uapi/linux/sched/types.h`

**Purpose**
- Defines the UAPI `struct sched_attr` used by userspace/kernel scheduling syscalls to pass extended scheduling parameters beyond legacy `struct sched_param`.
- Preserves ABI compatibility via a `size` field and versioned size macros.

**Important Symbols / Configuration**
- `SCHED_ATTR_SIZE_VER0` = `48`: first published struct size.
- `SCHED_ATTR_SIZE_VER1` = `56`: adds utilization hints (`sched_util_min`, `sched_util_max`).
- `struct sched_attr` fields:
- `size`: forward/backward compatibility handshake.
- `sched_policy`, `sched_flags`: policy and behavior flags.
- `sched_nice`: for `SCHED_NORMAL`/`SCHED_BATCH`.
- `sched_priority`: for `SCHED_FIFO`/`SCHED_RR`.
- `sched_runtime`, `sched_deadline`, `sched_period`: deadline scheduling parameters (`SCHED_DEADLINE`).
- `sched_util_min`, `sched_util_max`: utilization clamping hints (resettable with `-1`, per comments).

**Dependencies**
- Includes `<linux/types.h>` for fixed-width kernel UAPI integer types (`__u32`, `__u64`, `__s32`).
- Implicitly coupled to scheduler policy constants/flags defined elsewhere in Linux UAPI headers.

**Integration Role**
- Acts as a kernel-userspace contract for advanced scheduling control, including realtime/deadline and utilization-aware scheduling hints.
- Consumed by system components (e.g., service managers/runtime tooling) that set task scheduling attributes through Linux scheduling syscalls.

**Risks / Gotchas**
- ABI sensitivity: incorrect `size` handling can break compatibility across kernel versions.
- Field semantics are policy-dependent; invalid combinations (e.g., setting deadline fields under non-deadline policy) can be rejected by kernel.
- Utilization bounds are hints, not strict guarantees; behavior depends on scheduler implementation and platform capacity model.
- Comments mention value range tied to `SCHED_CAPACITY_SCALE`; consumers must avoid hardcoding assumptions without matching kernel definitions.

**Study Notes**
- This header is documentation-rich and effectively describes the scheduling model (POSIX class params, sporadic/deadline model, utilization clamps).
- For full behavior, pair this with syscall-level docs/implementation (`sched_setattr`/`sched_getattr`) and scheduler class code (`SCHED_DEADLINE`, utilization-aware placement/frequency logic).

