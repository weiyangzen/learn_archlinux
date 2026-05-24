# Research: sources/graphics/mesa/src/intel/dev/xe/intel_device_info.h

Source group: `group-021523-727cecd7880d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/dev/xe/intel_device_info.c`

**Purpose**
- Populates `struct intel_device_info` from Xe DRM UAPI queries (`CONFIG`, `MEM_REGIONS`, `GT_LIST`, `HWCONFIG`, `GT_TOPOLOGY`).
- Translates raw kernel query payloads into Mesa-facing capability flags, memory layout, clocks, revision/IP version, and GPU topology masks.

**Important symbols / configuration**
- `has_gmd_ip_version(devinfo)`: gates newer IP-version path (`verx10 >= 200`).
- `xe_query_alloc_fetch(fd, query_id, len)`: shared 2-step query helper (size probe + payload fetch).
- `xe_query_config(...)`: sets flags like `has_local_mem`, low-latency/no-compression hints, state-cache perf fix, purgeable madvise, VA bits (`gtt_size`), alignment, and (older path) revision extraction.
- `intel_device_info_xe_query_regions(...)`: fills system/VRAM class-instance memory descriptors and free sizes; supports `update` mode with structural asserts.
- `xe_query_gts(...)`: reads `timestamp_frequency`; on newer path sets `gfx_ip_ver` and `revision` from GT entry.
- `xe_query_process_hwconfig(...)`: runs `intel_hwconfig_process_table(...)` on HWCONFIG blob.
- `xe_compute_topology(...)`: builds slice/subslice/EU masks and derived counts/strides; updates pixel pipes and L3 bank handling.
- `xe_query_topology(...)`: parses variable-length topology records (geometry DSS, L3 bank mask, EU-per-DSS mask) for `gt_id == 0`.
- `intel_device_info_xe_get_info_from_fd(...)`: orchestrates query order; sets Xe-specific UAPI capability booleans.

**Dependencies**
- Internal headers: `xe/intel_device_info.h`, `dev/intel_device_info.h`, `dev/intel_hwconfig.h`, `common/intel_gem.h`, `util/log.h`.
- Kernel UAPI: `drm-uapi/xe_drm.h`.
- External helpers/macros: `intel_ioctl`, `DIV_ROUND_UP`, `util_bitcount`, `GFX_IP_VER`, topology update helpers, assertions.

**Integration role**
- This is the Xe backend entry point for device discovery in Mesa’s Intel stack.
- Downstream compiler/runtime decisions depend on fields initialized here (memory classes, topology counts/masks, feature flags, clocks, IP/revision).

**Risks / edge cases**
- Many paths fail hard (`return false`) on missing query data; initialization is all-or-nothing.
- Topology parser assumes well-formed variable-length records; malformed lengths could break traversal.
- `update` mode relies on `assert` consistency checks (debug-only enforcement).
- Free-memory computation trusts kernel-reported `used`/`cpu_visible_used`; comment notes privileged vs unprivileged behavior differences.

**Study notes**
- Query sequencing is intentional: HWCONFIG must precede topology computation.
- Revision source differs by generation path (`CONFIG` vs GT IP version fields).
- `gt_id == 0` filtering in topology parsing is important for multi-GT interpretation.
- Final UAPI flags near function end encode Xe behavioral assumptions distinct from i915 paths.

---

## `sources/graphics/mesa/src/intel/dev/xe/intel_device_info.h`

**Purpose**
- Public Xe-specific interface for Intel device-info initialization/query helpers.

**Important symbols**
- `intel_device_info_xe_get_info_from_fd(int fd, struct intel_device_info *devinfo)`: main full-population API.
- `intel_device_info_xe_query_regions(int fd, struct intel_device_info *devinfo, bool update)`: memory region query/update API.
- `intel_device_info_xe_query_hwconfig(int fd, int32_t *len)`: raw HWCONFIG fetch API.

**Dependencies**
- Forward declaration of `struct intel_device_info`.
- Standard types via `<stdbool.h>` and `<stdint.h>`.

**Integration role**
- Boundary between generic Intel device-info code and Xe-specific implementation.
- Allows other Mesa components to invoke Xe initialization without needing implementation details.

**Risks / study notes**
- Header is intentionally minimal; correctness depends on callers respecting lifecycle/order expectations implemented in `.c`.
- `query_hwconfig` returns allocated raw data (`void *`), so ownership/freeing expectations matter at call sites.

