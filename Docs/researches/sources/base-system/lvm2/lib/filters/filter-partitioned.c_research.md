# Research: sources/base-system/lvm2/lib/filters/filter-partitioned.c

Source group: `group-003808-4115c24c0bee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/lib/filters/filter-composite.c`
- **Purpose:** Implements a composite device filter that ANDs multiple filters and optionally targets one by `use_filter_name`.
- **Important symbols/config:**
  - `_and_p(...)`: runs child filters; short-circuits on first reject.
  - `dev_ext_enable()/dev_ext_disable()`: wraps evaluation with external device info source.
  - `_wipe(...)`: forwards cache/state wipe to children that implement `wipe`.
  - `composite_filter_create(n, filters)`: copies filter pointer array, NULL-terminates, sets `name="composite"`.
- **Dependencies:** `struct dev_filter` contract (`passes_filter`, `destroy`, `wipe`), device external info APIs, allocation/log helpers.
- **Integration role:** Top-level filter combiner; lets LVM chain type/regex/md/etc. into one decision path.
- **Risks:** Ownership is transferred; destroy cascades into all child filters. Misordered or duplicated child filters can change behavior/perf.
- **Study notes:** `use_filter_name` is respected both in composite and children, enabling selective invocation of one named filter.

### `sources/base-system/lvm2/lib/filters/filter-deviceid.c`
- **Purpose:** Excludes devices not matched by devices-file/devices-list ID policy.
- **Important symbols/config:**
  - Checks `cmd->enable_devices_file`, `cmd->enable_devices_list`, `cmd->filter_deviceid_skip`.
  - Accepts devices with `DEV_MATCHED_USE_ID`.
  - Sets reason bits `DEV_FILTERED_DEVICES_FILE` or `DEV_FILTERED_DEVICES_LIST`.
- **Dependencies:** `cmd_context` policy flags; `device.flags`/`filtered_flags`.
- **Integration role:** Policy gate for explicit device allowlisting workflows.
- **Risks:** Behavior depends heavily on command-mode flags; incorrect flag setup may over-filter.
- **Study notes:** Clears both flags at entry, then sets exactly one reason based on active mode.

### `sources/base-system/lvm2/lib/filters/filter-fwraid.c`
- **Purpose:** Filters firmware RAID component devices (Linux path), preferably via udev metadata.
- **Important symbols/config:**
  - `_udev_dev_is_fwraid`: BLKID type check for RAID suffix excluding software RAID token.
  - `_native_dev_is_fwraid`: currently unsupported, logs verbose and returns not-fwraid.
  - Gate flags: `cmd->filter_nodata_only`, `fwraid_filtering()`.
  - Sets `DEV_FILTERED_FWRAID` on reject.
- **Dependencies:** Linux build, optional `UDEV_SYNC_SUPPORT`, external device source (`dev->ext`).
- **Integration role:** Prevents component devices from being treated as standalone PV candidates.
- **Risks:** Without udev support, detection effectively disabled. Unknown external source logs internal error.
- **Study notes:** On non-Linux, creator returns `NULL` (filter omitted).

### `sources/base-system/lvm2/lib/filters/filter-md.c`
- **Purpose:** Filters md RAID component devices to prefer md virtual device over member devices.
- **Important symbols/config:**
  - `_passes_md_filter`: core decision; uses `md_filtering()`.
  - `dev_is_md_component(cmd, dev, NULL, cmd->use_full_md_check)`:
    - `1` => component (reject),
    - `0` => not component (accept),
    - `<0` => detection error (reject conservatively).
  - Sets `DEV_FILTERED_MD_COMPONENT`.
- **Dependencies:** Linux md detection helpers; `cmd->use_full_md_check` strategy.
- **Integration role:** Avoids duplicate PV detection and misleading PV listings from md members.
- **Risks:** “Full check” may increase I/O; error path excludes device (safer but can hide usable disks if detection is faulty).
- **Study notes:** File comments document three md detection modes and tradeoffs in detail.

### `sources/base-system/lvm2/lib/filters/filter-mpath.c`
- **Purpose:** Filters multipath component paths so only multipath device is used.
- **Important symbols/config:**
  - `dev_is_mpath_component(cmd, dev, &mpath_devno)` determines component status.
  - Sets `DEV_FILTERED_MPATH_COMPONENT`.
  - Warns when devices file includes component but misses parent mpath device (`DEV_MATCHED_USE_ID`, `get_du_for_devno`).
  - One-time guidance message via static `_lvmdevices_update_msg`.
- **Dependencies:** Linux, sysfs presence (`dm_sysfs_dir()`), device-id/devices-file helpers.
- **Integration role:** Keeps scan focused on canonical multipath device; flags allowlist misconfiguration.
- **Risks:** Requires sysfs; if absent filter is skipped entirely. Warning path depends on command name and metadata availability.
- **Study notes:** Filter creation returns `NULL` when no sysfs, signaling caller to continue without mpath filtering.

### `sources/base-system/lvm2/lib/filters/filter-partitioned.c`
- **Purpose:** Rejects devices that look partitioned (have partition table signature).
- **Important symbols/config:**
  - `dev_is_partitioned(cmd, dev)` detection.
  - `cmd->filter_nodata_only` bypass.
  - Sets `DEV_FILTERED_PARTITIONED`.
- **Dependencies:** Partition signature detection helper; external-device logging context.
- **Integration role:** Prevents accidental PV operations directly on partitioned whole-disk devices.
- **Risks:** Detection false positives/negatives propagate directly to inclusion/exclusion.
- **Study notes:** Simple stateless filter; no private data used.

### `sources/base-system/lvm2/lib/filters/filter-persistent.c`
- **Purpose:** Caching wrapper filter storing pass/fail outcomes per device alias to avoid repeated downstream filter evaluation.
- **Important symbols/config:**
  - `struct pfilter { radix_tree *devices; dev_filter *real; ... }`.
  - Cache markers: `PF_GOOD_DEVICE`, `PF_BAD_DEVICE`.
  - `_lookup_p`: lookup by `dev_name(dev)`, populate all aliases on miss.
  - `_persistent_filter_wipe`: clear all cache or remove entries for one device aliases.
- **Dependencies:** `radix_tree`, alias list (`dev->aliases`), wrapped “real” filter.
- **Integration role:** Performance layer above “real” filter stack.
- **Risks:** Alias-based cache coherence; stale entries if alias lifecycle changes and wipe is not called. Invalid pass values are ignored and not cached.
- **Study notes:** If alias list is empty, it logs and returns reject (`0`) to avoid unsafe caching/usage.

### `sources/base-system/lvm2/lib/filters/filter-regex.c`
- **Purpose:** Applies `filter` / `global_filter` regex accept/reject policy over device aliases.
- **Important symbols/config:**
  - Pattern format `[ra]<sep><regex><sep>` parsed by `_extract_pattern`.
  - `_build_matcher`: builds `dm_regex` and accept bitset in reverse order for precedence.
  - `_accept_p`: iterates aliases, accepts on first matching accept rule, rejects if any matching reject and no accept.
  - Devices-file interaction:
    - `cmd->enable_devices_list` => bypass regex.
    - `enable_devices_file && !filter_regex_with_devices_file` => bypass + one-time warnings.
  - Optional preferred-name update via `dev_set_preferred_name`.
  - Sets `DEV_FILTERED_REGEX` on reject.
- **Dependencies:** `dm_pool`, `dm_regex`, `dm_bitset`, config value linked-list.
- **Integration role:** User-configurable inclusion/exclusion policy layer.
- **Risks:** Misordered rules can invert intent; separator syntax errors invalidate pattern set. With devices file enabled, config regex may be silently ignored except warnings.
- **Study notes:** Non-matching devices are accepted by design (“default allow unless explicitly rejected”).

### `sources/base-system/lvm2/lib/filters/filter-signature.c`
- **Purpose:** Rejects devices carrying incompatible signatures (LVM1, gfs-pool) and rejects on read errors.
- **Important symbols/config:**
  - Reads first 4096 bytes (`BUFSIZE`) via `dev_read_bytes`.
  - Checks `dev_is_lvm1`, `dev_is_pool`.
  - `cmd->filter_nodata_only` bypass.
  - Sets `DEV_FILTERED_SIGNATURE` on reject/error.
- **Dependencies:** Linux-only implementation, signature detection helpers.
- **Integration role:** Safety filter to avoid treating legacy/foreign formatted devices as candidates.
- **Risks:** Read failures become hard reject; conservative but may hide transiently inaccessible devices.
- **Study notes:** Stateless and straightforward; returns `NULL` filter on non-Linux.

### `sources/base-system/lvm2/lib/filters/filter-sysfs.c`
- **Purpose:** Accepts only block devices present in sysfs (`/sys/dev/block/major:minor`) unless device ID already came from sysfs-derived idtype.
- **Important symbols/config:**
  - `_check_sys_dev_block(sysfs_dir)` gate at create-time.
  - `_accept_p`: constructs path, `lstat` check; sets `DEV_FILTERED_SYSFS` on miss.
  - Fast-pass if `dev->id->idtype != DEV_ID_TYPE_DEVNAME`.
- **Dependencies:** Linux sysfs, `dev->id` semantics, path/stat helpers.
- **Integration role:** Ensures discovered devices are represented in kernel sysfs namespace.
- **Risks:** Older kernels lacking `/sys/dev/block` disable this filter entirely. Path formatting failures currently fall back to accept.
- **Study notes:** Stores `sysfs_dir` inline after `struct dev_filter` allocation (`f + 1`).

### `sources/base-system/lvm2/lib/filters/filter-type.c`
- **Purpose:** Rejects devices with unrecognized major device type for LVM.
- **Important symbols/config:**
  - Uses `dt->dev_type_array[MAJOR(dev->dev)].max_partitions` as recognition criterion.
  - Sets `DEV_FILTERED_DEVTYPE` on reject.
- **Dependencies:** `dev_types` table initialization correctness.
- **Integration role:** Early sanity gate for supported block device classes.
- **Risks:** If dev_type table incomplete/outdated, valid devices may be dropped.
- **Study notes:** Minimal filter; private pointer is `dev_types`.

### `sources/base-system/lvm2/lib/filters/filter-usable.c`
- **Purpose:** Rejects devices that are unusable DM nodes or too small for PV metadata.
- **Important symbols/config:**
  - `_check_pv_min_size`: uses `dev_get_size` and `pv_min_size()`, sets min-size decision.
  - For DM majors, `dm_device_is_usable(cmd, dev, params, &is_lv)` with params:
    - `check_empty`, `check_blocked`, `check_error_target`, `check_reserved`,
    - `check_suspended = ignore_suspended_devices()`,
    - `check_lv = !devices_scan_lvs`.
  - Filter flags set: `DEV_FILTERED_MINSIZE`, `DEV_FILTERED_UNUSABLE`, `DEV_FILTERED_IS_LV`.
- **Dependencies:** DM activation layer, config tree (`devices_scan_lvs_CFG`), device size API.
- **Integration role:** Final practical-eligibility screen before PV scanning/usage.
- **Risks:** Config-dependent LV scanning behavior can surprise users; DM usability checks may reject temporarily unhealthy devices.
- **Study notes:** Allocates and owns `dev_usable_check_params` in `f->private`.

### `sources/base-system/lvm2/lib/filters/filter.h`
- **Purpose:** Public interface for all filter creators and shared filtered-reason bit flags.
- **Important symbols/config:**
  - Factory declarations: `*_filter_create(...)`, `composite_filter_create(...)`, `persistent_filter_create(...)`, etc.
  - Bitmask flags from `DEV_FILTERED_FWRAID` through `DEV_FILTERED_IS_LV` encode skip reasons.
  - Regex pattern format documentation embedded in header.
- **Dependencies:** Includes device cache/type headers exposing `struct dev_filter`, `struct dev_types`, `struct device`.
- **Integration role:** Contract boundary between filter implementations and callers constructing scan pipelines.
- **Risks:** Flag-space collisions or inconsistent flag clearing/setting across filters can confuse diagnostics.
- **Study notes:** The header reveals expected filter ecosystem order/composition points but not runtime assembly policy (defined elsewhere).

