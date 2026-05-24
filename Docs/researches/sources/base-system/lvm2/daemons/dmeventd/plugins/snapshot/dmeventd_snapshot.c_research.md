# Research: sources/base-system/lvm2/daemons/dmeventd/plugins/snapshot/dmeventd_snapshot.c

Source group: `group-003785-5a9900cefe14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/snapshot/.exported_symbols`
- **Purpose**: Declares the plugin’s exported entry points for `dmeventd` dynamic loading.
- **Important symbols**:
  - `process_event`: per-event handler.
  - `register_device`: setup when monitoring starts.
  - `unregister_device`: teardown when monitoring stops.
- **Integration role**: Acts as the ABI surface between `dmeventd` and this snapshot plugin; only listed symbols are visible/used.
- **Risks**: ABI drift risk if function signatures change in code but symbol list is not kept in sync.
- **Study notes**: This file is a quick map of required lifecycle hooks for other dmeventd plugins.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/snapshot/Makefile.in`
- **Purpose**: Builds and installs the snapshot event plugin shared object.
- **Important configuration**:
  - `SOURCES = dmeventd_snapshot.c`
  - `LIB_SHARED = libdevmapper-event-lvm2snapshot.$(LIB_SUFFIX)`
  - `LIB_VERSION = $(LIB_VERSION_LVM)`
  - Links with `-ldevmapper-event-lvm2` and adds plugin lvm2 path via `CLDFLAGS`.
  - `install_lvm2: install_dm_plugin`, and `install: install_lvm2`.
- **Dependencies**: Build-time dependency on core LVM2 `make.tmpl` and dmeventd lvm2 plugin support library.
- **Integration role**: Produces the loadable module consumed by `dmeventd`.
- **Risks**: Tight coupling to top-level build variables/paths; incorrect `LIB_VERSION_LVM` or plugin link path would break load/install.
- **Study notes**: Minimal, conventional plugin make fragment; useful for understanding naming/installation conventions across sibling plugins.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/snapshot/dmeventd_snapshot.c`
- **Purpose**: Implements snapshot space monitoring and automated response (warn, extend, and invalid-snapshot handling).
- **Important symbols/configuration**:
  - Threshold macros:
    - `WARNING_THRESH` = 80%
    - `CHECK_STEP` = 5%
    - `CHECK_MINIMUM` = 50%
  - `struct dso_state`: per-device state (`mem` pool, next check threshold, known size, prepared `lvextend` command).
  - `process_event(...)`: core logic for status parse, fullness checks, warnings, auto-extend, and stop-monitoring conditions.
  - `register_device(...)`: initializes pool/state and prepares `lvextend --use-policies <device>`.
  - `unregister_device(...)`: frees state/pool.
  - Helpers:
    - `_extend`: runs extension via `dmeventd_lvm2_run_with_lock`.
    - `_umount`: scans `/proc/mounts` and force-lazy unmounts invalid snapshot mounts with `/bin/umount -fl`.
    - `_run`: fork/exec/wait wrapper.
    - `_remove` (guarded by `SNAPSHOT_REMOVE`): experimental DM device removal path.
- **Dependencies**:
  - LVM/dmeventd libs: `dmeventd_lvm.h`, `libdevmapper-event.h`, memory-pool and logging helpers.
  - Kernel/userspace interfaces: dm target status parsing (`dm_get_status_snapshot`), `/proc/mounts`, `stat`, `fork/exec/wait`, pthread signals.
- **Integration role**:
  - Loaded by dmeventd plugin framework, keeps per-snapshot state via `user` pointer.
  - Reacts to dm snapshot target status updates and delegates growth policy to LVM command (`lvextend --use-policies`).
- **Risks**:
  - Executes external command paths (`lvextend`, `/bin/umount`): operational/security hardening depends on surrounding environment and path assumptions.
  - Uses forced lazy unmount (`-fl`) on invalid snapshots; can be disruptive if mount tracking is unexpected.
  - Signal-based self-notification (`pthread_kill(..., SIGALRM)`) introduces behavior coupling to daemon signal handling.
  - Monitoring stop logic (`percent_check = 0` / full-provisioned detection) may hide later recoverable states.
- **Study notes**:
  - Key behavioral flow is: parse status -> detect invalid/full/progress -> warning/extend -> adjust next threshold.
  - Extension policy is intentionally delegated (`--use-policies`) rather than hardcoded sizing in plugin.
  - Good file to compare with other dmeventd plugins for shared lifecycle pattern (`register/process/unregister`).

