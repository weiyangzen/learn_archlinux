# Research: sources/virtualization-containers/crun/src/libcrun/cgroup-resources.h

Source group: `group-029460-1e48b5d88d87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-cgroupfs.c`
- **Purpose:** Implements the `cgroupfs` manager lifecycle: precreate, enter, and destroy cgroups without systemd.
- **Important symbols/config:** `make_cgroup_path`, `libcrun_precreate_cgroup_cgroupfs`, `libcrun_cgroup_enter_cgroupfs`, `libcrun_destroy_cgroup_cgroupfs`, exported `cgroup_manager_cgroupfs`.
- **Dependencies:** Uses `CGROUP_ROOT`, `enable_controllers`, `enter_cgroup`, `cgroup_killall_path`, `destroy_cgroup_path`, `libcrun_get_cgroup_mode`, and path helpers from `utils`.
- **Integration role:** Plugged into generic manager dispatch from `cgroup.c`; handles plain cgroupfs setups including cgroup v2 controller activation.
- **Risks:** Silent fallback in precreate (`ensure_directory` failure clears error and returns success) can hide setup problems; sibling fallback path logic only triggers in specific unified cases.
- **Study notes:** `args->joined` is an optimization path for `CLONE_INTO_CGROUP`; controller enabling is retried via sibling cgroup derivation when default path fails.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-cgroupfs.h`
- **Purpose:** Header exposing the cgroupfs manager.
- **Important symbols/config:** `extern struct libcrun_cgroup_manager cgroup_manager_cgroupfs`.
- **Dependencies:** Includes `container.h`, `cgroup.h`.
- **Integration role:** Enables manager selection in `cgroup.c`.
- **Risks:** Minimal; just interface surface.
- **Study notes:** No additional APIs beyond manager export.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-internal.h`
- **Purpose:** Internal cgroup abstractions and shared helpers across managers and resource writers.
- **Important symbols/config:** controller bitmask enum (`CGROUP_MEMORY`, `CGROUP_CPU`, etc.), `libcrun_cgroup_status`, `libcrun_cgroup_manager` vtable, `convert_shares_to_weight`, `is_rootless`.
- **Dependencies:** Requires runtime-spec generated types and libcrun error/util headers.
- **Integration role:** Core contract between lifecycle code (`cgroup.c`), manager backends (`cgroupfs/systemd`), setup, and resource update modules.
- **Risks:** ABI-like internal coupling is high; function-pointer contract mismatches would break manager dispatch.
- **Study notes:** `convert_shares_to_weight` uses a fitted nonlinear mapping for v1 shares -> v2 weight compatibility semantics.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-resources.c`
- **Purpose:** Applies OCI Linux resource limits to cgroup v1/v2 files, including devices, memory, cpu, blkio/io, pids, hugetlb, unified map.
- **Important symbols/config:** `update_cgroup_resources`, `update_cgroup_v1_resources`, `update_cgroup_v2_resources`, `write_*_resources` family, `create_dev_bpf`, `default_devices`.
- **Dependencies:** Heavy reliance on cgroup helpers (`libcrun_get_cgroup_mode`, controller checks), eBPF loader (`libcrun_ebpf_load`), runtime-spec structs.
- **Integration role:** Called during initial cgroup enter and later updates; central policy translation layer from OCI config to kernel interfaces.
- **Risks:** Many kernel/version-specific branches; partial fallbacks can mask unsupported options (especially rootless/device paths); ordering-sensitive writes (memory/cpu) can fail if kernel constraints differ.
- **Study notes:** cgroup v2 controller-aware error wrapper improves diagnostics (`controller not available`); `unified` keys are applied last and intentionally override earlier structured settings.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-resources.h`
- **Purpose:** Public/internal declarations for resource application helpers.
- **Important symbols/config:** `default_dev_s`, `get_default_devices`, `update_cgroup_resources`, `create_dev_bpf`.
- **Dependencies:** runtime-spec resource types and cgroup status APIs.
- **Integration role:** Shared between systemd backend (property synthesis/device handling) and direct cgroupfs updates.
- **Risks:** Interface is thin; correctness depends on `.c` implementation complexity.
- **Study notes:** `need_devices`/`need_bpf_dev` flag in updater is key to avoid duplicating device filtering when systemd already set BPF rules.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-setup.c`
- **Purpose:** Process-to-cgroup movement and subsystem initialization (cpuset/memory), including v1/v2 enter semantics.
- **Important symbols/config:** `enter_cgroup`, `enter_cgroup_v1_subsystem`, `enter_cgroup_v1`, `enter_cgroup_v2`, `initialize_cpuset_subsystem*`, `initialize_memory_subsystem`.
- **Dependencies:** Uses path helpers, `move_process_to_cgroup`, controller/threaded support (`maybe_make_cgroup_threaded`), ownership helpers.
- **Integration role:** Shared low-level join path used by both cgroupfs and systemd finalize flows.
- **Risks:** Recursive cpuset init and fallback error suppression can hide ancestor misconfiguration; v2 EBUSY fallback loop depends on dynamic init pid state.
- **Study notes:** v2 fallback creates/uses `crun-exec` subcgroup when joining initial cgroup is blocked by existing subdirectories; this is a key execution-path behavior for exec-like operations.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-setup.h`
- **Purpose:** Declaration for generic cgroup enter primitive.
- **Important symbols/config:** `enter_cgroup(...)`.
- **Dependencies:** `container.h`, `utils.h`.
- **Integration role:** Called by manager implementations and migration helpers.
- **Risks:** None in header itself.
- **Study notes:** Single API abstracts mode-specific internals from callers.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-systemd.c`
- **Purpose:** Systemd-backed cgroup manager: transient scope creation, property translation, resource updates, teardown, and optional BPF device policy integration.
- **Important symbols/config:** `libcrun_cgroup_enter_systemd`, `libcrun_update_resources_systemd`, `libcrun_destroy_cgroup_systemd`, `append_resources`, `append_devices`, `add_bpf_program`, `SYSTEMD_PROPERTY_PREFIX`, missing-property cache.
- **Dependencies:** `sd-bus` APIs (guarded by `HAVE_SYSTEMD`), cgroup resource helpers, eBPF utilities, annotations map, state-dir helpers.
- **Integration role:** Alternate backend selected by manager type; translates OCI settings into systemd unit properties and then reconciles actual cgroup path.
- **Risks:** Complex compatibility matrix across systemd versions/features; property-missing retry cache can create environment-dependent behavior; device deny rules unsupported with systemd path.
- **Study notes:** Handles both explicit OCI resources and `resources->unified` overrides; includes verification that systemd actually attached requested eBPF filters.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-systemd.h`
- **Purpose:** Systemd backend interface declarations.
- **Important symbols/config:** `parse_sd_array`, `get_cgroup_scope_path` under `HAVE_SYSTEMD`, always-exported `cgroup_manager_systemd`.
- **Dependencies:** `container.h`, manager struct definition via includes.
- **Integration role:** Exposes systemd manager object to generic dispatcher.
- **Risks:** Conditional declarations must match compile-time `HAVE_SYSTEMD` usage.
- **Study notes:** Most API is intentionally hidden unless systemd support is compiled in.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-utils.c`
- **Purpose:** Shared cgroup utilities: mode detection, controller enabling, process moves, pid enumeration, pause/resume, kill-all, ownership changes, recursive destroy, migration.
- **Important symbols/config:** `libcrun_get_cgroup_mode`, `enable_controllers`, `destroy_cgroup_path`, `cgroup_killall_path`, `libcrun_get_cgroup_process`, `libcrun_migrate_all_pids_to_cgroup`, `maybe_make_cgroup_threaded`.
- **Dependencies:** filesystem/proc parsing, low-level IO helpers, cgroup constants, setup entry API.
- **Integration role:** Foundational utility layer used by managers, setup, and top-level cgroup lifecycle functions.
- **Risks:** Retry-heavy destructive paths (`destroy_cgroup_path`) can still race with process churn; behavior differs significantly between v1/v2 and depends on kernel files (`cgroup.kill`, freezer, subtree_control).
- **Study notes:** `enable_controllers` incrementally writes subtree controls and retries on `EBUSY`; kill path prefers `cgroup.kill` then freezes + enumerates pids as fallback.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup-utils.h`
- **Purpose:** Declarations for shared cgroup utility functions.
- **Important symbols/config:** mode/process/dirfd helpers, migration/destroy helpers, controller/threaded helpers.
- **Dependencies:** `container.h`, `cgroup.h`.
- **Integration role:** Utility API consumed across cgroup subsystem files.
- **Risks:** None in header; correctness is implementation-driven.
- **Study notes:** Exposes both high-level (`libcrun_move_process_to_cgroup`) and very low-level (`get_cgroup_dirfd_path`) operations.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup.c`
- **Purpose:** Top-level cgroup orchestration and manager dispatch across `cgroupfs`, `systemd`, or disabled mode.
- **Important symbols/config:** `libcrun_cgroup_preenter`, `libcrun_cgroup_enter`, `libcrun_cgroup_enter_finalize`, `libcrun_cgroup_destroy`, `libcrun_update_cgroup_resources`, manager resolver `get_cgroup_manager`.
- **Dependencies:** All backend managers, utils/setup/resources modules, annotation lookups.
- **Integration role:** Main control plane used by container lifecycle code; coordinates creation, optional chown, resource setup, and later updates/destruction.
- **Risks:** Rootless error-ignore policy may intentionally degrade cgroup guarantees; hybrid mode explicitly rejected if v2 controllers active.
- **Study notes:** Update flow may apply manager-specific update first, then direct file-based update (`need_bpf_dev` gating avoids duplicate device programming).

## FILE: `sources/virtualization-containers/crun/src/libcrun/cgroup.h`
- **Purpose:** Public cgroup API/types for libcrun internals/consumers.
- **Important symbols/config:** `CGROUP_ROOT`, mode/manager enums, `libcrun_cgroup_args`, lifecycle and operation prototypes, status cleanup helper.
- **Dependencies:** container/resource types and annotations (`string_map`).
- **Integration role:** Defines boundary contract for cgroup management across runtime components.
- **Risks:** Struct field semantics (e.g., `joined`, `state_root`, `container`) are critical for correct behavior but not self-validating.
- **Study notes:** `libcrun_cgroup_args` is the key data carrier through preenter/enter/finalize phases.

## FILE: `sources/virtualization-containers/crun/src/libcrun/chroot_realpath.c`
- **Purpose:** Resolves paths as-if inside a chroot, with symlink expansion and partial-resolution behavior on missing components.
- **Important symbols/config:** `chroot_realpath`, `MAX_READLINKS`, ENOENT partial-return logic.
- **Dependencies:** POSIX path/stat/readlink APIs.
- **Integration role:** Utility for path canonicalization where container-root-relative resolution is needed.
- **Risks:** Fixed-size `PATH_MAX` buffers and manual string operations require careful bounds logic; behavior intentionally differs from strict `realpath` on ENOENT.
- **Study notes:** Supports returning “resolved prefix + unresolved suffix” when final components don’t exist, which is useful for create-path workflows.

## FILE: `sources/virtualization-containers/crun/src/libcrun/cloned_binary.c`
- **Purpose:** Ensures crun re-execs from a safe cloned binary (prefer sealed memfd or safe temporary file/bindfd) to reduce tampering risk.
- **Important symbols/config:** `ensure_cloned_binary`, `is_self_cloned`, `clone_binary`, `make_execfd`, `seal_execfd`, `CLONED_BINARY_ENV`, memfd seal constants.
- **Dependencies:** Linux-specific syscalls/features (`memfd_create`, seals, `sendfile`, bind mount APIs, `fexecve`), helper `get_bind_mount`.
- **Integration role:** Security-hardening/bootstrap path before continuing execution in potentially unsafe mount contexts.
- **Risks:** Highly kernel/feature dependent fallbacks; some checks are heuristic (read-only fs, link count, env marker); failure returns generic execution errors.
- **Study notes:** Tries mount-API bindfd first, then older bind mount trick, then copy+seal fallback; seal verification via `F_GET_SEALS` is central to trust model.

