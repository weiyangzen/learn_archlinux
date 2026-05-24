# Research: sources/graphics/mesa/src/imagination/common/device_info/axe-1-16m.h

Source group: `group-021428-b7325383397f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/common/device_info/axe-1-16m.h`
- **Purpose:** Declares one static `pvr_device_info` profile for AXE-1-16M (`33.15.11.3`) in A-Series/Rogue architecture.
- **Important symbols/config:** `PVR_DEVICE_IDENT_33_V_11_3`; `pvr_device_features_33_V_11_3`; enhancement set (`ern35421/38748/42307/45493`); quirks (`brn70165/74056`). Small-core style limits: `num_clusters=1`, `num_raster_pipes=1`, `tile=16x16`, `max_usc_tasks=24`.
- **Dependencies:** `<stdbool.h>` and `pvr_device_info.h` struct/field contracts.
- **Integration role:** Likely compiled into a device table consumed by probe/match logic via `device_id` + BVNC fields, then used for capability and workaround gating.
- **Risks:** Feature flags and numeric capacities must stay internally consistent; wrong quirk bits would misapply workarounds.
- **Study notes:** Good baseline for low-end A-Series XE profile; compare with BXE/BXM headers to see scaling pattern.

### `sources/graphics/mesa/src/imagination/common/device_info/bxe-2-32.h`
- **Purpose:** Defines BXE-2-32 (`36.29.52.182`) capability/workaround profile.
- **Important symbols/config:** `PVR_DEVICE_IDENT_36_V_52_182`; strong B-Series feature set (`astc`, `compute_overlap`, `paired_tiles`, `pds_ddmadt`, `xpu_max_slaves`). Key limits: `common_store=832*16`, `max_partitions=8`, `max_usc_tasks=72`, `usc_slots=32`.
- **Dependencies:** Same shared device-info schema.
- **Integration role:** Mid-tier B-Series entry enabling newer pipeline capabilities and corresponding BRN/ERN handling.
- **Risks:** Commented-out `has_gs_rta_support` suggests intentionally unsupported/disabled path; accidental enable could break unsupported code paths.
- **Study notes:** Useful reference point between AXE and larger BXE/BXM parts.

### `sources/graphics/mesa/src/imagination/common/device_info/bxe-4-32.h`
- **Purpose:** Defines BXE-4-32 (`36.50.54.182`) profile with higher throughput than BXE-2-32.
- **Important symbols/config:** Adds `has_tpu_dm_global_registers`; scales to `common_store=1024*16`, `isp_max_tiles_in_flight=4`, `max_partitions=10`, `max_usc_tasks=104`, `usc_slots=64`.
- **Dependencies:** `pvr_device_info.h`.
- **Integration role:** Higher-bin BXE configuration for same architectural family/workaround framework.
- **Risks:** `uvs_pba_entries`/`uvs_vtx_entries` drop to `160/144` while other capacities rise; table consumers must not assume monotonic relationships.
- **Study notes:** Shows non-linear resource tuning across SKU bins.

### `sources/graphics/mesa/src/imagination/common/device_info/bxm-4-64.h`
- **Purpose:** Contains two BXM-4-64 variants (`36.52.104.182` and `36.56.104.183`) with separate feature/enhancement/quirk structs.
- **Important symbols/config:** `PVR_DEVICE_IDENT_36_V_104_182` (with `.arch`), plus `PVR_DEVICE_IDENT_36_V_104_183` (no explicit `.arch` in macro). Both expose large limits: `max_partitions=12`, `max_usc_tasks=156`, `usc_slots=64`, `xpu_max_slaves=3`.
- **Dependencies:** Shared struct definitions in `pvr_device_info.h`.
- **Integration role:** Represents BVNC stepping differences under same product name/device family.
- **Risks:** Duplicate near-identical blocks increase drift risk; missing `.arch` in second IDENT macro depends on struct init defaults/other fields and deserves validation.
- **Study notes:** Good file to inspect for how this codebase handles per-stepping deltas with mostly identical capabilities.

### `sources/graphics/mesa/src/imagination/common/device_info/bxs-4-64.h`
- **Purpose:** Defines BXS-4-64 (`36.53.104.796`) profile.
- **Important symbols/config:** Similar to BXM high-end set, with notable `isp_samples_per_pixel=4`, `max_partitions=16`, and `has_vdm_degenerate_culling`.
- **Dependencies:** `pvr_device_info.h`, `stdbool.h`.
- **Integration role:** Specialized B-Series entry with distinct device ID and BVNC; likely selected for specific silicon line.
- **Risks:** High partition/sample settings are easy to mismatch with scheduler/memory assumptions if copied elsewhere.
- **Study notes:** Compare against BXM-4-64 to isolate what BXS tuning changes in raster/ISP behavior.

### `sources/graphics/mesa/src/imagination/common/device_info/g6110.h`
- **Purpose:** Rogue GX6110 (`5.9.1.46`) definition with older-generation feature envelope.
- **Important symbols/config:** Smaller feature set than B-Series; `tile=32x32`, `fbcdc_algorithm=2`, `max_usc_tasks=96`, plus `has_requires_fb_cdc_zls_setup`.
- **Dependencies:** Shared device-info types.
- **Integration role:** Legacy Rogue profile with a large quirk list (multiple BRNs), likely driving many workaround gates.
- **Risks:** Extensive BRN list means regression risk if quirk handling changes globally.
- **Study notes:** Useful contrast with GE/GX headers for evolution from classic Rogue to newer XE/S8XE variants.

### `sources/graphics/mesa/src/imagination/common/device_info/ge7800.h`
- **Purpose:** Defines GE7800 (`15.5.1.64`) Rogue profile.
- **Important symbols/config:** Similar generation to G6110 but with `astc`, `usc_f16sop_u8`, larger UVS/VDM (`uvs_pba=320`, `vdm_cam_size=128`), and `isp_max_tiles_in_flight=2`.
- **Dependencies:** `pvr_device_info.h`.
- **Integration role:** Mid-generation Rogue capability entry with moderate quirk set.
- **Risks:** File indentation is inconsistent (extra leading spaces) but semantically harmless; copy/edit operations may hide subtle diffs.
- **Study notes:** Indicates incremental scaling over older Rogue while retaining `fbcdc_algorithm=2` and ZLS setup requirement.

### `sources/graphics/mesa/src/imagination/common/device_info/ge8300.h`
- **Purpose:** Defines multiple GE8300 BVNC variants: `22.67.54.30`, `22.68.54.30`, and `22.102.54.38`.
- **Important symbols/config:** Uses simple parameter format v1 (`has_simple_internal_parameter_format_v1`, `simple_parameter_format_version=1`), `tile=16x16`, `max_usc_tasks=104`; later variant duplicates many fields with separate structs.
- **Dependencies:** `pvr_device_info.h`.
- **Integration role:** Multi-stepping mapping for same marketing name, allowing per-BVNC quirk/enhancement selection.
- **Risks:** Repetition across variants can cause silent divergence; second IDENT macro (`...54_38`) omits explicit `.arch` like in some other files.
- **Study notes:** Good case for potential data deduplication/refactor (shared base + delta) to reduce maintenance overhead.

### `sources/graphics/mesa/src/imagination/common/device_info/gx6250.h`
- **Purpose:** Defines two GX6250 variants (`4.40.2.51` and `4.45.2.58`) with differing resource sizes and workaround sets.
- **Important symbols/config:** Rich older Rogue feature set (`cluster_grouping`, `compute_morton_capable`, `slc_mcu_cache_controls`, `xt_top_infrastructure`, `zls_subtile`); variant-2 increases `common_store` (1280→1536*16) and adds `ern45493`.
- **Dependencies:** Shared schema.
- **Integration role:** Important legacy multi-cluster (`num_clusters=2`) profile with substantial BRN coverage.
- **Risks:** Same device ID reused across variants; correct BVNC matching is critical to avoid wrong quirks/features.
- **Study notes:** Shows why BVNC (not just PCI/device ID) matters in this driver’s capability selection.

### `sources/graphics/mesa/src/imagination/common/device_info/gx6650.h`
- **Purpose:** Defines GX6650 (`4.46.6.62`) profile.
- **Important symbols/config:** Similar family to GX6250 but scaled up (`num_clusters=6`, `num_raster_pipes=2`, `isp_max_tiles_in_flight=8`) with same broad legacy feature flags and workaround patterns.
- **Dependencies:** `pvr_device_info.h`.
- **Integration role:** High-parallelism Rogue entry for older architecture path.
- **Risks:** Higher parallel hardware limits can expose scheduler/buffering assumptions if shared code was tuned for smaller GX parts.
- **Study notes:** Useful stress-profile reference for old Rogue path due to larger cluster/raster counts.

