# Research: sources/base-system/lvm2/daemons/dmeventd/plugins/raid/dmeventd_raid.c

Source group: `group-003784-7d80c9b2bb0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/raid/.exported_symbols`
- **Purpose**: Declares the plugin’s public entry points expected by the dmeventd plugin loader.
- **Important symbols**: `process_event`, `register_device`, `unregister_device`.
- **Dependencies**: Implicit ABI dependency on `libdevmapper-event`/dmeventd plugin interface (symbol names and signatures must match loader expectations).
- **Integration role**: This file is the contract boundary between the shared object and the daemon; missing/renamed symbols would make the plugin unloadable/nonfunctional.
- **Risks**: Silent runtime failure if symbol list drifts from actual implementation or expected API version.
- **Study notes**: Verify these names against the core plugin API when upgrading LVM2/device-mapper.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/raid/Makefile.in`
- **Purpose**: Builds and installs the RAID dmeventd plugin shared library.
- **Important configuration**:
  - `SOURCES = dmeventd_raid.c`
  - `LIB_NAME = libdevmapper-event-lvm2raid`
  - `CLDFLAGS += -L.../plugins/lvm2`
  - `LIBS += -ldevmapper-event-lvm2`
  - `LIB_VERSION = $(LIB_VERSION_LVM)`
  - `install_lvm2: install_dm_plugin`
- **Dependencies**: Links against `libdevmapper-event-lvm2`; relies on top-level `make.tmpl` infrastructure and build tree paths.
- **Integration role**: Produces the plugin artifact consumed by dmeventd and installs via the standard dm plugin target.
- **Risks**:
  - Tight coupling to in-tree path/layout (`top_builddir` link path).
  - Plugin/version ABI mismatch risk if `LIB_VERSION_LVM` or linked helper lib changes.
- **Study notes**: Check generated linker flags and install destination in configured build output to confirm runtime discovery path.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/raid/dmeventd_raid.c`
- **Purpose**: Implements RAID event monitoring/repair logic for dmeventd; detects failed RAID legs and triggers `lvconvert --repair --use-policies`.
- **Important symbols/configuration**:
  - `struct dso_state`: per-device plugin state (`dm_pool`, prebuilt repair command, failed-device bitmap, flags).
  - `RAID_DEVS_ELEMS` derives bitmap size from `DEFAULT_RAID_MAX_IMAGES`.
  - `_process_raid_event(...)`: parses RAID status, tracks failures, logs warnings, triggers repair with lock.
  - `process_event(...)`: iterates DM targets and processes only `raid` segments.
  - `register_device(...)`: allocates state and builds repair command.
  - `unregister_device(...)`: frees state.
- **Dependencies**:
  - `dm_get_status_raid`, `dm_get_next_target`, `dm_task_get_name` (device-mapper APIs).
  - `dmeventd_lvm2_*` helpers from LVM2 plugin support layer (pool lifecycle, command construction, locked execution).
  - Logging macros from LVM/lib infrastructure.
- **Integration role**: Acts as the runtime bridge between kernel RAID health events and policy-driven LVM repair actions, with duplicate-event suppression via state flags.
- **Risks**:
  - Bitmap bounds are compile-time sized; if runtime RAID image count exceeds `DEFAULT_RAID_MAX_IMAGES`, indexing safety depends on `dm_get_status_raid` guarantees.
  - Repair command stored in fixed 512-byte buffer (depends on helper truncation/validation behavior).
  - Logic intentionally triggers repair once per failure window (`failed`/`warned`), so edge-case event ordering could delay repeated attempts until state reset.
  - Special-case kernel behavior during conversion (`sync_action == idle` with unsynced regions) is handled heuristically.
- **Study notes**:
  - Confirm helper macro/function behind `goto_bad` style flow and initialization semantics.
  - Review `dmeventd_lvm2_run_with_lock` behavior to understand locking scope/retry policy.
  - Useful for tracing: follow logs around `dev_health`, `insync_regions`, and `sync_action` transitions.

