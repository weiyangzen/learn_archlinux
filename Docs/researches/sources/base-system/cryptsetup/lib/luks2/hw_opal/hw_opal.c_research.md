# Research: sources/base-system/cryptsetup/lib/luks2/hw_opal/hw_opal.c

Source group: `group-001260-3cb2d5f3b8b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/lib/luks2/hw_opal/hw_opal.c`

**Purpose**
Implements cryptsetup’s OPAL2 hardware-encryption control path: provisioning locking ranges, SUM (Single User Mode) handling, lock/unlock operations, PSID factory reset, segment reset, geometry/status queries, and cross-process exclusive locking.

**Important symbols / configuration**
- Compile-time gate: `#if HAVE_HW_OPAL`; otherwise all public APIs return `-ENOTSUP`.
- Requirement versions:
  - `LUKS2_OPAL_BASE_REQ_VERSION = 1`
  - `LUKS2_OPAL_SUM_REQ_VERSION = 2` (SUM configured)
- Status decoding:
  - `OpalStatus` enum + `opal_status_to_string()`
  - `OPAL_STATUS_FAIL (0x3f)` special-cased for Reactivate failures
- Kernel ABI compatibility fallback:
  - Local definitions for `IOC_OPAL_REACTIVATE_LSP`, `IOC_OPAL_LR_SET_START_LEN`, `IOC_OPAL_ENABLE_DISABLE_LR`, `IOC_OPAL_GET_SUM_STATUS` and SUM structs if headers are old.
- Debug helpers:
  - `opal_ioctl_to_string()`, `opal_ioctl_debug()`, wrapper `opal_ioctl()`.

**Key flows**
- Device capability/query:
  - `opal_supported()`, `opal_enabled()`, `opal_sum_supported()`, `opal_geometry()`.
- Provisioning:
  - `opal_setup_ranges()` orchestrates activation/reuse, user setup, password set, LR setup, immediate lock, and post-check.
  - SUM path includes `opal_sum_setup()` and verification/fallback:
    1. try SUM + `range_policy=1`
    2. retry with `range_policy=0`
    3. disable SUM if device behaves non-compliantly
- Runtime lock state:
  - `opal_lock()`, `opal_unlock()` via `opal_lock_unlock()`.
  - Uses `IOC_OPAL_SAVE` to cache/clear kernel resume unlock behavior.
- Destructive ops:
  - `opal_factory_reset()` (PSID revert whole device)
  - `opal_reset_segment()` (per-locking-range erase/reset)
- Serialization:
  - `opal_exclusive_lock()` / `opal_exclusive_unlock()` create lock key `OPAL_<major>:<minor>`.

**Dependencies**
- Linux kernel ioctls/structs from `<linux/sed-opal.h>` and block ioctl `BLKSSZGET`.
- cryptsetup internals:
  - `device_open`, `crypt_safe_alloc/free/memcpy/memzero`
  - `crypt_volume_key_*`
  - logging (`log_dbg`, `log_err`, `log_std`)
  - metadata lock helpers (`crypt_write_lock`, `crypt_unlock_internal`, `crypt_metadata_locking_enabled`).

**Integration role**
Bridges LUKS2 metadata semantics with OPAL drive state transitions. It ensures configured ranges and lock states match cryptsetup expectations, and records whether SUM is truly active so metadata can encode correct OPAL requirement version.

**Risks / edge cases**
- Kernel/header mismatch: SUM ioctls may compile but not be recognized at runtime; handled by probing but still fragile.
- Static cache in `kernel_opal_sum_supported()` is process-global and not per-device.
- Many OPAL status failures are normalized to `-EINVAL`, reducing error specificity.
- Device firmware non-compliance is explicitly expected; code uses fallback/degrade behavior.
- Warning-only mismatch for OPAL logical block size vs device block size could mask deeper alignment issues.
- Correct lock ordering is critical (`opal` lock before metadata lock) to avoid deadlock.

**Study notes**
- Read `opal_setup_ranges()` first; it is the central orchestration path.
- Then trace SUM-specific helpers (`opal_sum_*`) to understand compliance workarounds.
- Finally review `opal_lock_unlock()` for suspend/resume behavior (`IOC_OPAL_SAVE`) since it affects real-world reliability.

---

## `sources/base-system/cryptsetup/lib/luks2/hw_opal/hw_opal.h`

**Purpose**
Public internal header exposing OPAL utility APIs used by other cryptsetup components.

**Important symbols / configuration**
- Declares all OPAL lifecycle operations:
  - setup/provision: `opal_setup_ranges`
  - runtime control: `opal_lock`, `opal_unlock`
  - capability/query: `opal_supported`, `opal_geometry`, `opal_range_check_attributes_and_get_lock_state`
  - destructive maintenance: `opal_factory_reset`, `opal_reset_segment`
  - synchronization: `opal_exclusive_lock`, `opal_exclusive_unlock`
- Forward declares `struct crypt_lock_handle`.

**Dependencies**
- Includes `internal.h` for `struct crypt_device`, `struct device`, `struct volume_key`, and integer types.
- Paired implementation in `hw_opal.c` (with `HAVE_HW_OPAL`-conditional behavior).

**Integration role**
Acts as the contract between LUKS2 OPAL management logic and the rest of cryptsetup; callers depend on these functions for consistent error handling and locking semantics.

**Risks / study notes**
- Header itself is straightforward; main risk is caller misuse (e.g., missing OPAL exclusive lock around mutating operations, wrong `segment_number`, oversized keys).
- Cross-check call sites for required preconditions documented in `hw_opal.c` comments (`requires opal lock`, destructive behavior).

