# Research: sources/base-system/lvm2/libdm/ioctl/libdm-targets.h

Source group: `group-003845-9fdd6f5e7d3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/libdm/ioctl/libdm-iface.c`

**Purpose**
- Core userspace ioctl engine for libdevmapper: builds `struct dm_ioctl` payloads from `dm_task`, opens/maintains `/dev/mapper/control`, executes kernel DM ioctls, unmarshals responses, and performs post-ioctl node/udev handling.
- Central compatibility layer across kernel DM protocol versions and distro backports.

**Important symbols / configuration**
- Global protocol/runtime state: `_dm_version*`, `_version_checked/_version_ok`, `_dm_bitset` vs `_dm_device_major`, `_control_fd`, `_ioctl_buffer_double_factor`.
- Command map: `_cmd_data_v4[]` maps task type -> ioctl command -> minimum ioctl ABI version.
- Control-path helpers: `_open_control`, `_create_control`, `_control_device_number`, `_create_dm_bitset`, `dm_is_dm_major`.
- Task serialization/exec pipeline: `_flatten` -> `_dm_task_build_dmi` -> `dm_ioctl_exec` / `_dm_ioctl_exec_retry` -> `_dm_ioctl_post` -> `_dm_task_node_ops`.
- Public orchestration entrypoint: `dm_task_run` (with special flows for create+load, mknodes-all, identical reload suppression, suspend safety validation).
- Security-sensitive cleanup: `_dm_zfree_string`, `_dm_zfree_dmi`, `dm_task_secure_data`.
- ABI/versioning symbols: `DM_EXPORT_NEW_SYMBOL(...)`, compatibility shims for `dm_task_get_info`.

**Dependencies**
- Internal libdm modules: logging, allocators, bitsets, string mangling, udev sync, node management, timestamps, SELinux context setup, suspended-counter tracking.
- Kernel/user ABI headers: `dm-ioctl.h`, ioctl constants/flags, `struct dm_ioctl` and related payload structs.
- OS facilities: `/proc/devices`, `/proc/misc`, `uname`, `stat/mknod/open/ioctl`, directory iteration under DM device dir.

**Integration role**
- This file is the bridge between high-level libdevmapper API calls and kernel DM driver behavior.
- Enforces feature gating by kernel DM version (e.g., secure data, inactive table, event numbers, IMA measurement).
- Coordinates with udev-cookie workflow to avoid event races and ensures fallback node operations when cookie/sync usage is incomplete.

**Risks / edge cases**
- Heavy global mutable state is not obviously thread-safe (`_control_fd`, version flags, buffer-doubling factor, suppression counters).
- Buffer growth is global and monotonic until process exit; repeated `DM_BUFFER_FULL_FLAG` can inflate ioctl buffers process-wide.
- Logic depends on kernel-version parsing and `/proc` formats; unusual environments may degrade behavior.
- Mixed compatibility paths (old kernels, backports, mangling/unmangling, deferred remove, cookie flags) increase regression surface.
- Manual pointer arithmetic/alignment in marshal/unmarshal paths is correctness-critical.

**Study notes**
- Trace one end-to-end operation via `dm_task_run` for `DM_DEVICE_RELOAD` and `DM_DEVICE_REMOVE`.
- Focus on `_flatten` layout rules and incompatibility checks (`targets` vs `message/newname/geometry`).
- Review udev interactions: `_dmt_has_uevent`, cookie flag packing, `_udev_complete`, `_check_uevent_generated`.
- Inspect retry behavior for remove (`EBUSY`) and buffer-full retry limits (`DM_IOCTL_BUFFER_MAX_DOUBLINGS`).

---

## `sources/base-system/lvm2/libdm/ioctl/libdm-targets.h`

**Purpose**
- Internal ioctl-layer header defining core in-memory task/target structures and ioctl-related interfaces shared by `libdm-iface.c` and peers.

**Important symbols / configuration**
- `struct target`: linked-list representation of DM table targets (`start`, `length`, `type`, `params`).
- `struct dm_task`: full mutable request/response context for one DM operation, including identity (`dev_name/uuid`), flags, ownership/mode metadata, read-ahead policy, secure/IMA/deferred-remove behavior, expected/actual errno, and embedded ioctl buffer union `dmi`.
- `struct cmd_data`: static mapping metadata (`name`, ioctl `cmd`, minimum protocol `version`).
- Retry constants for remove-on-EBUSY: `DM_IOCTL_RETRIES` and `DM_RETRY_USLEEP_DELAY`.
- Exposed functions: `dm_ioctl_exec`, `dm_check_version`, `dm_task_get_existing_table_size`.

**Dependencies**
- Public libdevmapper types (`dm_add_node_t`, API-facing structs) via `libdevmapper.h`.
- System types (`uid_t`, `gid_t`, `mode_t`, fixed-width ints).
- Forward declaration of `struct dm_ioctl` to keep coupling minimal at header level.

**Integration role**
- Defines the contract that the ioctl engine uses to transform API-level task setup into kernel ABI payloads and back.
- Encodes feature switches as task fields, letting callers configure behavior before `dm_task_run`.

**Risks / edge cases**
- Large mutable struct with many interdependent flags makes invalid combinations possible unless guarded in implementation.
- ABI-sensitive fields (`ioctl_errno`, `expected_errno`, `record_timestamp`, deferred-remove flags) require careful compatibility handling across symbol versions.

**Study notes**
- Map each `dm_task` field to where it is consumed in `libdm-iface.c` (`_flatten`, `_dm_task_node_ops`, `_dm_ioctl_post`, special task paths).
- Keep an explicit checklist of mutually exclusive options enforced during flattening (targets/message/newname/geometry/sector).

