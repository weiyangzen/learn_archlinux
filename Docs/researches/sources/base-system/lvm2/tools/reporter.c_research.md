# Research: sources/base-system/lvm2/tools/reporter.c

Source group: `group-003877-998093338d47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/tools/pvscan.c`
**Purpose**
- Implements `pvscan` command paths: human-readable PV listing (`pvscan_display_cmd`) and event-driven cache/autoactivation workflow (`pvscan_cache_cmd`).
- Handles incremental PV online tracking under runtime directories, VG completeness checks, and conditional VG autoactivation.

**Important symbols / configuration**
- State structs: `pvscan_params`, `pvscan_aa_params`, `pvscan_arg`.
- Global optimization state: `static struct volume_group *saved_vg` for quick single-VG activation path.
- Main entrypoints: `pvscan_display_cmd`, `pvscan_cache_cmd`, `pvscan` (stub/error fallback).
- Key internals:
  - Display: `_pvscan_display_pv`, `_pvscan_display_single`.
  - Online file lifecycle: `_online_pvid_file_remove_devno`, `_online_files_remove`.
  - VG completeness tracking: `_write_lookup_file`, `_count_pvid_files`, `_count_pvid_files_from_lookup_file`.
  - Autoactivation: `_pvscan_aa`, `_pvscan_aa_quick`, `_pvscan_aa_single`.
  - Device argument/filter pipeline: `_get_args`, `_get_args_devs`, `_pvscan_cache_args`, `_pvscan_cache_all`.
- Option/config gates: `--cache`, `-aay/--activate`, `--checkcomplete`, `--udevoutput`, `--allpvs`, `--major/--minor`, `global_event_activation_CFG`, devices-file and filter flags.

**Dependencies**
- LVM internals: `lvmcache`, metadata/VG read paths, labels/hints, online-file helpers, device cache, locking (`lock_vol`/`unlock_vg`), activation (`vgchange_activate`).
- POSIX FS/dir APIs (`opendir/readdir/unlink/open/fopen`), major/minor handling, runtime dirs (`PVS_ONLINE_DIR`, `PVS_LOOKUP_DIR`, `VGS_ONLINE_DIR`).

**Integration role**
- Core bridge between udev-triggered PV events and LVM activation decisions.
- Produces machine-readable output (`LVM_VG_NAME_COMPLETE`, etc.) for udev rules.
- Coordinates with hints/cache rebuild and device filtering policy.

**Risks**
- Intentional race windows around lookup/online file creation are mitigated but still complex; correctness depends on retry/recheck logic.
- Major:minor-based offline cleanup can be wrong if device numbers are reused quickly.
- `saved_vg` optimization is process-local/global static; safe for normal single-command process model, but brittle if execution model changes.
- Relaxed device-id filtering path may inspect devices outside strict devices-file scope.

**Study notes**
- Read in this order: `pvscan_cache_cmd` → `_pvscan_cache_args/_pvscan_cache_all` → `_online_devs` → `_pvscan_aa`.
- Focus on the two-phase model: “mark PV online” first, “activate complete VG” second.
- The quick path is an optimization of scan/lock ordering, not a different activation policy.

---

## `sources/base-system/lvm2/tools/reporter.c`
**Purpose**
- Shared reporting engine backing `lvs`, `vgs`, `pvs`, `fullreport`, `devtypes`, and command log reporting.
- Normalizes report configuration, selection/sort/options overrides, and object traversal.

**Important symbols / configuration**
- Core structs: `report_args`, `single_report_args`; index enum `report_idx_t` for single/full/log report slots.
- Main control functions: `_report`, `_do_report`, `_config_report`, `_get_final_report_type`.
- Selection integration: `report_for_selection` (prevents recursive select/report loops via `internal_report_for_select=0`).
- Report format init/teardown: `report_format_init`, `report_format_destroy`, `lastlog`.
- Config/CLI interaction:
  - Config keys: `report_*_cols*`, `report_*_sort*`, `report_compact_output*`, `report_output_format_CFG`, log report config.
  - CLI modifiers: `-o`, `-O`, `--select`, `--configreport`, `--separator`, `--rows`, `--nameprefixes`, `--headings`, etc.

**Dependencies**
- `lib/report/report.h` and dm_report grouping/output APIs.
- Process iterators: `process_each_vg/lv/pv/segment/label`.
- LV status/info helpers (`lv_info*`, seg status), RAID/thin/snapshot state helpers.
- Locale APIs for `json_std` numeric radix handling (`nl_langinfo`, `setlocale`).

**Integration role**
- Central adapter between command-layer object iteration and presentation-layer output (basic, JSON, JSON_STD).
- Also hosts command-log report channel used across tooling via report group/log hooks.

**Risks**
- Report-type coercion logic is subtle; mixed PV/LV field sets can silently shift report type or error in subreports.
- Multi-source option merging (`+`, `-`, `#`, replace) is order-sensitive across grouped args.
- Locale override for `json_std` must be reliably restored (`report_format_destroy`) to avoid side effects.

**Study notes**
- Track lifecycle: `report_format_init` (group/log setup) → command `_report` → `_do_report` → `dm_report_output` → `report_format_destroy`.
- The “FULL” report is orchestrated as multiple typed subreports per VG (`_full_report_single`), not one monolithic traversal.

---

## `sources/base-system/lvm2/tools/segtypes.c`
**Purpose**
- Implements `segtypes` command as a thin wrapper.

**Important symbols / configuration**
- Single function: `segtypes(...)` calling `display_segtypes(cmd)` and returning `ECMD_PROCESSED`.

**Dependencies**
- `tools.h` and underlying `display_segtypes` implementation elsewhere.

**Integration role**
- CLI entrypoint exposing registered segment-type capabilities to users/scripts.

**Risks**
- Minimal local risk; behavior entirely delegated.

**Study notes**
- Useful as command-dispatch reference pattern for simple informational commands.

---

## `sources/base-system/lvm2/tools/stub.h`
**Purpose**
- Provides stub implementations for removed/nonexistent legacy commands.

**Important symbols / configuration**
- Stub handlers: `lvmsadc`, `lvmsar`, `pvdata`, `lvmchange`, `vgconvert`.
- Each logs explicit migration guidance and returns `ECMD_FAILED`.

**Dependencies**
- Logging (`lvm-logging.h`) and error codes (`tools/errors.h`).

**Integration role**
- Preserves command-name compatibility at dispatch layer while steering users to supported replacements.

**Risks**
- Being a header with function definitions implies multiple inclusion/ODR concerns are managed by build usage conventions; worth verifying include pattern in command table compilation units.

**Study notes**
- Good map of deprecated surface area and expected replacement workflows (`dmstats`, `dmsetup`, `lvs/pvs/vgs`, older lvm for lvm1 conversion).

---

## `sources/base-system/lvm2/tools/tags.c`
**Purpose**
- Implements `tags` command as a thin wrapper.

**Important symbols / configuration**
- Single function: `tags(...)` calling `display_tags(cmd)`.

**Dependencies**
- `tools.h` and `display_tags` backend.

**Integration role**
- Exposes metadata tag listing through command dispatcher.

**Risks**
- Minimal; passthrough behavior only.

**Study notes**
- Similar shape to `segtypes.c`; likely intentionally lightweight command front-end.

---

## `sources/base-system/lvm2/tools/tool.h`
**Purpose**
- Common umbrella header for tool-side source files.

**Important symbols / configuration**
- Include guard `LVM_TOOL_H`.
- Pulls in allocator/util/device-mapper foundational headers:
  - `base/memory/zalloc.h`
  - `libdm/libdevmapper.h`
  - `lib/misc/util.h`
  - plus `<unistd.h>`.

**Dependencies**
- Serves as dependency concentrator; upstream headers define most tool-layer primitives.

**Integration role**
- Standardizes baseline includes across command implementations; reduces per-file include churn.

**Risks**
- Broad include umbrella can hide transitive dependency coupling and increase rebuild surface.

**Study notes**
- Start here when tracing what “tool-layer common types/macros” are globally available.

