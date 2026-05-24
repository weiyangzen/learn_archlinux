# Research: sources/base-system/lvm2/daemons/dmeventd/plugins/mirror/dmeventd_mirror.c

Source group: `group-003783-d4d8ea6327e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/mirror/.exported_symbols`
- **Purpose**: Declares the plugin ABI surface exported to `dmeventd`.
- **Important symbols**:
  - `process_event`: event callback for device-mapper mirror events.
  - `register_device`: per-device setup hook.
  - `unregister_device`: per-device teardown hook.
- **Dependencies / integration role**: Must match function names implemented in `dmeventd_mirror.c`; loader relies on these exact exports.
- **Risks**: Symbol drift (rename/signature mismatch) breaks runtime plugin loading.
- **Study notes**: Treat this as a contract file; verify exports whenever refactoring function names or visibility.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/mirror/Makefile.in`
- **Purpose**: Build/install recipe for the mirror event plugin shared object.
- **Important configuration**:
  - Links against local plugin support library: `CLDFLAGS += -L.../plugins/lvm2`, `LIBS += -ldevmapper-event-lvm2`.
  - Source: `SOURCES = dmeventd_mirror.c`.
  - Output lib name/version: `libdevmapper-event-lvm2mirror.$(LIB_SUFFIX)`, `LIB_VERSION_LVM`.
  - Install target delegates to `install_dm_plugin`.
- **Dependencies**: `make.tmpl` build framework and `libdevmapper-event-lvm2` at link time.
- **Integration role**: Produces the loadable `dmeventd` mirror plugin and hooks it into LVM2 install flow.
- **Risks**: Link-path/library-name changes in sibling plugin dir can cause unresolved symbols or build breakage.
- **Study notes**: Compare with other `dmeventd/plugins/*/Makefile.in` files for consistent linker and install conventions.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/mirror/dmeventd_mirror.c`
- **Purpose**: `dmeventd` plugin that monitors DM mirror target health and triggers `lvconvert --repair --use-policies` on failures.
- **Important symbols / logic**:
  - `struct dso_state`: per-device state (`dm_pool *mem`, prebuilt `cmd_lvconvert` command string).
  - `_process_status_code(...)`: maps mirror health codes to log output and failure classification.
  - `_get_mirror_event(...)`: parses mirror status (`dm_get_status_mirror`), checks mirror/log devices, ignores non-insync states unless hard failure.
  - `_remove_failed_devices(...)`: runs repair command via `dmeventd_lvm2_run_with_lock`.
  - Exported hooks:
    - `register_device(...)`: initializes state/pool and composes repair command.
    - `process_event(...)`: iterates targets in mapping, handles only `TARGET_NAME_MIRROR`, decides action (`ME_INSYNC`/`ME_FAILURE`/`ME_IGNORE`).
    - `unregister_device(...)`: frees state resources.
- **Dependencies**:
  - LVM/dmeventd support: `dmeventd_lvm.h`, `libdevmapper-event.h`.
  - Activation layer: `activate.h`.
  - DM status parser: `dm_get_status_mirror`.
  - Logging macros via `DM_EVENT_LOG_FN("mirr")`.
- **Integration role**: Acts as policy executor between kernel DM mirror health reports and user-space LVM repair operations.
- **Risks**:
  - Event granularity: comments note “in-sync” may apply only to part of the device.
  - Some status paths log but do not set failure (`SYNC_FAILED`, `READ_FAILED`) unless additional conditions occur.
  - Heavy reliance on command execution success; repeated failures may churn logs without remediation.
  - Multiple `FIXME` comments indicate known technical debt (formatting, return-code handling, warning quality).
- **Study notes**:
  - Track exact semantics of `dm_status_mirror_health_t` codes and which should be escalated to repair.
  - Verify locking/serialization guarantees of `dmeventd_lvm2_run_with_lock` under concurrent events.
  - Check modern relevance: DM “mirror” target has historical overlap/replacement by RAID targets in newer stacks.

