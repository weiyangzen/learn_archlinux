# Research: sources/base-system/lvm2/daemons/lvmlockd/lvmlockd-internal.h

Source group: `group-003790-eeb9bb5e4577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `lvmlockd-dlm.c`

**Purpose**
- Implements lvmlockd’s DLM backend: lockspace lifecycle, resource lifecycle, lock/convert/unlock paths, orphan adoption, host/member discovery, and optional `dlm_controld`-run LV refresh helpers.

**Important symbols / configuration**
- `struct lm_dlm`, `struct rd_dlm`: per-lockspace/per-resource DLM state (`dlm_lshandle_t`, `dlm_lksb`, optional LVB cache).
- VG args format/version: `VG_LOCK_ARGS_MAJOR/MINOR/PATCH`, `check_args_version()`, `cluster_name_from_args()`.
- Sysfs inputs: `DLM_CLUSTER_NAME_PATH`, `DLM_COMMS_PATH`, `DLM_LOCKSPACES_PATH`.
- LVB workaround flag: `dlm_has_lvb_bug` for kernel `6.0.1` (`NL->PR->EX` path before EX).
- `LOCKDDLM_CONTROL_SUPPORT` gates async refresh via `dlmc_run_start/check`.

**Dependencies**
- `libdlm` / `libdlmcontrol` APIs (`dlm_new_lockspace`, `dlm_ls_lock_wait`, `dlm_ls_lockx`, `dlm_ls_unlock_wait`, etc.).
- Internal lvmlockd types/errors from `lvmlockd-internal.h`.
- Linux sysfs/configfs DLM topology and cluster metadata.

**Integration role**
- Called by lvmlockd core through LM abstraction (`lm_*_dlm` entrypoints declared in header).
- Encodes cluster identity into VG lock args at init and validates it during start to prevent cross-cluster misuse.
- Maintains persistent/orphan lock behavior so locks survive lvmlockd restart and can be adopted.

**Risks / edge cases**
- Heavy dependency on sysfs layout/availability; failures map to `-EMANAGER`, `-ECONNREFUSED`, `-EARGS`.
- `adopt_ok` path in `lm_lock_dlm()` explicitly unsupported (returns `-1`) while `adopt_only` works.
- Known LVB semantics bug workaround is version-specific and brittle.
- Host counting assumes one node entry is local host (`count - 1` heuristic).

**Study notes**
- Follow `lm_lock_dlm()` and `lm_adopt_dlm()` together to understand normal convert flow vs orphan adoption.
- Track endian handling of `val_blk`: stored LE in DLM LVB, converted on read/write boundaries.
- Compare DLM error translation (`errno`-driven) with sanlock/IDM mappings for core behavior consistency.

---

## `lvmlockd-helper.c`

**Purpose**
- Runs a helper subprocess loop for executing external commands requested by lvmlockd and returning per-command completion status asynchronously.

**Important symbols / configuration**
- Global command tracking list: `commands` (`helper_msg_list` entries).
- IPC record type: `struct helper_msg` (`HELPER_COMMAND`, `HELPER_COMMAND_RESULT`).
- Timeouts: `IDLE_TIMEOUT_MS` (30s), `ACTIVE_TIMEOUT_MS` (500ms).
- Main loop: `helper_main(in_fd, out_fd, log_stderr)` with `poll()` + `waitid()`.

**Dependencies**
- Internal protocol/layout from `lvmlockd-internal.h`.
- POSIX process primitives: `fork`, `execvp`, `waitid`, pipes/fds, signal-safe polling.

**Integration role**
- Decouples potentially blocking command execution from lvmlockd control flow.
- Persists command metadata by child PID, then sends result message back on output fd.

**Risks / edge cases**
- `exec_command()` tokenizer is restrictive and custom (escape handling is narrow; no quoting semantics).
- Uses `strdup` for argv tokens but no cleanup if `execvp` fails (child exits quickly, so process-level leak only).
- Parent does not validate fork failure path (`pid < 0`) explicitly before storing.
- Exits on poll error/hangup; robustness depends on external supervisor behavior.

**Study notes**
- Inspect `helper_msg` fields in header to understand correlation (`msg_id`, `pid`, `ls_name`).
- Verify how caller side interprets `result` (`si_status`) for signal vs exit code distinctions.

---

## `lvmlockd-idm.c`

**Purpose**
- Implements Seagate IDM backend using drive firmware-backed locking, with lock IDs derived from VG/LV UUIDs and drive sets derived from PV lists or detected “propeller” devices.

**Important symbols / configuration**
- `struct lm_idm` (socket connection), `struct rd_idm` (ID/op/timestamp/VB cache).
- Timeout constant: `IDM_TIMEOUT` (60s).
- Global lock drive discovery state: `static struct idm_lock_op glb_lock_op`.
- UUID normalization helper: `uuid_read_format()` strips dashes into 32-char hex.
- Timestamp-based VB invalidation: `vb_timestamp` + `ilm_read_lvb/ilm_write_lvb`.

**Dependencies**
- External IDM library (`ilm.h`: `ilm_connect`, `ilm_lock`, `ilm_convert`, `ilm_unlock`, etc.).
- `libblkid` + sysfs SCSI scan (`/sys/bus/scsi/devices`) to find eligible drives/partitions.
- lvmlockd core structures (`lockspace`, `resource`, `pvs`, `val_blk`).

**Integration role**
- Provides LM implementation parallel to DLM/sanlock, including global/VG/LV lock handling and host counting.
- Uses PV topology to define quorum/drive targets for each lock type.

**Risks / edge cases**
- Uses regex compile per scandir filter call (`lm_idm_scsi_directory_select`), potentially expensive.
- Global `glb_lock_op` mutable state is process-wide; implicit assumptions about lifecycle/threading.
- LVB logic stores only timestamp externally, while `val_blk` content is local cache; invalidation relies on timestamp coherence.
- `lm_get_lockspaces_idm()` unimplemented (`return -1`): adoption/rejoin gap.

**Study notes**
- Trace lock path with three resource types (`LD_RT_GL`, `LD_RT_VG`, `LD_RT_LV`) to see how drive lists differ.
- Focus on failure translation: many IDM failures become `-ELOCKIO`/`-ELMERR`, affecting upper retry logic.

---

## `lvmlockd-internal.h`

**Purpose**
- Central internal contract for lvmlockd: common constants, enums, core structs, list helpers, global state, and lock-manager backend interfaces (DLM/sanlock/IDM).

**Important symbols / configuration**
- Core enums: LM type (`LD_LM_*`), operations (`LD_OP_*`), resource type (`LD_RT_*`), lock mode (`LD_LK_*`).
- Key structs: `action`, `resource`, `lockspace`, `lock`, `owner`, `helper_msg`, `pvs`.
- Flags:
- Action flags `LD_AF_*` (adoption, waits, repair, timeout, etc.).
- Unlock flags `LMUF_FREE_VG`.
- Value block format: `struct val_blk`, `VAL_BLK_VERSION`, `VBF_REMOVED`.
- Compile-time backend gating: `LOCKDDLM_SUPPORT`, `LOCKDSANLOCK_SUPPORT`, `LOCKDIDM_SUPPORT` with stubs.

**Dependencies**
- LVM utility headers (`container_of`, misc util), pthreads, stdint.
- Backend C files include this header to satisfy shared ABI between core and LM plugins.

**Integration role**
- Defines stable intra-daemon ABI and behavior fallback when a backend is not compiled in.
- Provides global policy/state knobs (`gl_use_*`, `daemon_test`, host-id config, etc.) used across backends.

**Risks / edge cases**
- Many fixed-size buffers (`MAX_NAME`, `MAX_ARGS`) require disciplined truncation handling.
- Flexible array `resource.lm_data[]` requires correct per-backend `lm_data_size_*` allocation in core.
- Stubbed-out backend functions may mask missing feature support if caller paths don’t check capability carefully.

**Study notes**
- Start here before backend files; it maps almost every field touched in backend lock/unlock paths.
- Review conditional prototypes/stubs to understand feature matrix by build configuration.

---

## `lvmlockd-sanlock.c`

**Purpose**
- Implements sanlock backend with full VG/LV lease provisioning, lockspace membership, acquire/convert/release, global-lock enable/disable, host status, and lockspace repair/setlockargs support.

**Important symbols / configuration**
- `struct lm_sanlock`, `struct rd_sanlock`; on-disk lease offsets:
- `GL_LOCK_BEGIN=65`, `VG_LOCK_BEGIN=66`, `LV_LOCK_BEGIN=67`.
- VG/LV args versioning/parsing (`VG_LOCK_ARGS_V1/V2`, `LV_LOCK_ARGS_V1`).
- Info file persistence: `/var/lib/lvm/lvmlockd_info_<vg>`.
- Compatibility shims/macros for sanlock feature levels (`LOCKDSANLOCK_SUPPORT`).
- CAW and timeout flags (`LOCKARGS_CAW/NOCAW/NOTIMEOUT/PERSIST`, sanlock write/init flags).

**Dependencies**
- sanlock libs (`sanlock.h`, admin/resource APIs).
- Device-mapper naming/path helpers (`dm_build_dm_name`, `dm_dir`), sysfs block geometry reads.
- lvmlockd global state and action/resource structures.

**Integration role**
- Primary persistent-on-storage lock manager path for clustered LVM VGs.
- Handles both metadata initialization (`lm_init_vg_sanlock`, `lm_init_lv_sanlock`) and runtime locking.
- Coordinates sanlock failure handling via killpath (`lvmlockctl --kill <vg>`), plus optional lease repair and host-dead marking.

**Risks / edge cases**
- Complex error mapping and retries; behavior depends heavily on sanlock return codes and compile-time version.
- Uses sleeps/race mitigations around device readiness (`sleep(1)`), indicating timing sensitivity.
- Lease-space scanning and `#unused` conventions are layout-dependent; corruption paths return `-ELOCKREPAIR`.
- Global lock duplication handling (`sanlock_gl_dup`, enabled/disabled rename semantics) can create operational ambiguity if misconfigured.

**Study notes**
- Read in order: init/provision (`lm_init_vg_sanlock`, `lm_init_lv_sanlock`) then runtime lock path (`lm_lock_sanlock`).
- Track how `vg_args/lv_args` encode lease location and policy; this drives later lock resolution.
- Compare `lm_unlock_sanlock` semantics with DLM: sanlock release errors are often suppressed to avoid stale in-core lock retention.

