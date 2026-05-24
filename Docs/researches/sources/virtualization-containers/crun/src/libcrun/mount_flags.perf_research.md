# Research: sources/virtualization-containers/crun/src/libcrun/mount_flags.perf

Source group: `group-029462-042e03aa81be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/src/libcrun/error.h`
- **Purpose:** Central error/logging interface for `libcrun`, plus compatibility fallback for GNU `error()` and safe process-exit helpers.
- **Important symbols/config:** `libcrun_error_t` (`status` + `msg`), `crun_make_error` alias, verbosity enum (`ERROR/WARNING/DEBUG`), output handler API, `_safe_exit()` and `OOM()` macros, `HAVE_ERROR_H`, `HAVE_COVERAGE`.
- **Dependencies:** `config.h`, stdio/stdlib, syslog, unistd; ABI exports via `LIBCRUN_PUBLIC`.
- **Integration role:** Shared by nearly every libcrun subsystem for consistent error propagation (`int` return + `libcrun_error_t*` out-param) and logging backend selection.
- **Risks:** Macro-based `error(...)` fallback can behave differently from libc implementation; `_safe_exit()` intentionally skips normal cleanup paths; coverage hook changes exit behavior in test builds.
- **Study notes:** Treat this as the contract for all negative-path handling in the codebase.

## FILE: `sources/virtualization-containers/crun/src/libcrun/intelrdt.c`
- **Purpose:** Implements Intel RDT (`resctrl`) lifecycle: create/update/destroy CLOS groups, monitoring groups, and task assignment.
- **Important symbols/config:** `INTEL_RDT_MOUNT_POINT`, `SCHEMATA_FILE`, `TASKS_FILE`, `RDTGROUP_SUPER_MAGIC`; key APIs `resctl_create`, `resctl_update`, `resctl_move_task_to`, `resctl_destroy(_monitoring_group)`, `compare_rdt_configurations`.
- **Dependencies:** `linux.h`, `utils.h`, `intelrdt.h`, Linux FS/syscalls (`statfs`, `open`, `write`, `rmdir`).
- **Integration role:** Called by higher-level container flow (`libcrun_apply_intelrdt` in `linux.c`) to apply OCI `linux.intelRdt`.
- **Risks:** Uses single `write()` for schemata (no partial-write retry); strict schema comparison may reject semantically equivalent but differently formatted input; behavior depends on mounted/available kernel `resctrl`.
- **Study notes:** `compare_rdt_configurations()` normalizes order of `id=value` pairs, so ordering differences alone should not fail validation.

## FILE: `sources/virtualization-containers/crun/src/libcrun/intelrdt.h`
- **Purpose:** Public/internal interface for Intel RDT operations.
- **Important symbols/config:** Declarations for create/move/update/destroy functions and monitoring-group helpers.
- **Dependencies:** `error.h` for shared error model; `config.h`, stdbool/stdio.
- **Integration role:** Thin boundary consumed from `linux.c`.
- **Risks:** Minimal; correctness is in `.c` implementation.
- **Study notes:** Naming uses `resctl_*` while filesystem is `resctrl`; keep in mind when grepping.

## FILE: `sources/virtualization-containers/crun/src/libcrun/io_priority.c`
- **Purpose:** Applies process I/O priority from OCI process config.
- **Important symbols/config:** `libcrun_set_io_priority`, optional `syscall_ioprio_set`, class map for `IOPRIO_CLASS_RT/BE/IDLE`, build gate `HAVE_LINUX_IOPRIO_H`.
- **Dependencies:** `linux/ioprio.h` (optional), `linux.h`, `utils.h`, `io_priority.h`, raw syscall numbers.
- **Integration role:** Invoked during exec/join flows (`linux.c`) after process creation/cgroup placement.
- **Risks:** Exact-string class matching (`"IOPRIO_CLASS_*"`) is strict; unsupported builds return explicit runtime error when config requests I/O priority.
- **Study notes:** Silent no-op only when `process` or `process->io_priority` is absent.

## FILE: `sources/virtualization-containers/crun/src/libcrun/io_priority.h`
- **Purpose:** Header exposing I/O priority setter.
- **Important symbols/config:** `libcrun_set_io_priority(pid_t, process*, err*)`.
- **Dependencies:** `error.h`, `container.h`, `status.h`.
- **Integration role:** Included by Linux runtime orchestration code.
- **Risks:** None beyond implementation behavior.
- **Study notes:** Keeps API surface minimal and OCI-schema-typed.

## FILE: `sources/virtualization-containers/crun/src/libcrun/linux.c`
- **Purpose:** Core Linux runtime engine for container lifecycle: namespaces, mounts, userns mappings, devices, cgroups integration, security labels/caps, sysctls, networking, process launch/join/kill, Intel RDT, runtime mounts.
- **Important symbols/config:**  
  - Namespace/mount orchestration: `struct private_data_s`, `init_status_s`, `libcrun_run_linux_container`, `init_container`, `libcrun_set_mounts`, `do_mount*`, `finalize_mounts`.  
  - Userns/idmap: `libcrun_set_usernamespace`, `maybe_get_idmapped_mount`, `parse_idmapped_mount_option`.  
  - Security/process setup: caps/rlimits/selinux/apparmor/sysctl/oom/hostname/domainname.  
  - Runtime ops: `libcrun_join_process`, `libcrun_kill_linux`, pause/unpause, checkpoint/restore wrappers.  
  - Feature gates/fallbacks: many `#ifdef` paths for kernel/API availability.
- **Dependencies:** Large internal surface (`utils`, `cgroup*`, `scheduler`, `intelrdt`, `io_priority`, `net_device`, `terminal`, `criu`, `mount_flags`, `syscalls`) plus Linux syscalls and OCI schema types.
- **Integration role:** Main integration hub connecting OCI spec interpretation to kernel primitives; most other files in this group feed into it.
- **Risks:** Very high complexity and many kernel-version/rootless fallbacks; subtle ordering constraints (namespace joins, sync-socket protocol, deferred remounts, idmapped mount behavior); potential maintenance hazards in error-path cleanup.
- **Study notes:** Best read via call chains: `libcrun_run_linux_container` → `init_container` and `libcrun_set_mounts` → `process_single_mount` → `do_mount`; then separately `libcrun_join_process` and runtime mount APIs.

## FILE: `sources/virtualization-containers/crun/src/libcrun/linux.h`
- **Purpose:** Primary public/internal declarations for Linux runtime operations.
- **Important symbols/config:** API declarations for launch/join/mount/userns/caps/sysctl/network/IntelRDT/runtime mounts; `device_s`; `LIBCRUN_INTELRDT_*` action flags; `syscall_clone` helper.
- **Dependencies:** OCI schema headers, `container.h`, `status.h`, `error.h`.
- **Integration role:** Contract layer used across libcrun modules.
- **Risks:** Broad header surface increases coupling; incorrect assumptions about action flags or function ordering can break runtime behavior.
- **Study notes:** Good map of subsystem boundaries and externally callable Linux-path operations.

## FILE: `sources/virtualization-containers/crun/src/libcrun/mempolicy.c`
- **Purpose:** Parses OCI NUMA memory policy fields and applies them through `set_mempolicy` syscall.
- **Important symbols/config:** local MPOL constants/maps (`mpol_mode_map`, `mpol_flag_map`), `MAX_NUMA_NODES`, `libcrun_set_mempolicy`, `mpol_str2int`.
- **Dependencies:** `linux.h`, `utils.h`, OCI schema types, raw syscall interface.
- **Integration role:** Optional process setup step when `linux.memory_policy` is present.
- **Risks:** Hardcoded policy constants can drift versus kernel headers (explicitly noted in comments); bitmask size fixed to `MAX_NUMA_NODES` limit.
- **Study notes:** Uses `cpuset_string_to_bitmask` from utils, then passes kernel-facing bitmask directly without extra node validation.

## FILE: `sources/virtualization-containers/crun/src/libcrun/mempolicy.h`
- **Purpose:** Header for NUMA memory policy application API.
- **Important symbols/config:** `libcrun_set_mempolicy(runtime_spec_schema_config_schema*, err*)`.
- **Dependencies:** `error.h`, `container.h`, `status.h`.
- **Integration role:** Small extension point consumed by Linux runtime setup.
- **Risks:** None in header itself.
- **Study notes:** Mirrors the standard libcrun error-return pattern.

## FILE: `sources/virtualization-containers/crun/src/libcrun/mount_flags.c`
- **Purpose:** gperf-generated fast lookup table mapping mount option strings to mount flag semantics and extra option bits.
- **Important symbols/config:** `wordlist[]` of `propagation_flags_s`, `libcrun_mount_flag_in_word_set`, wrappers `libcrun_str2mount_flags`, `get_mount_flags_from_wordlist`.
- **Dependencies:** Generated from `mount_flags.perf`; uses mount constants and `mount_flags.h`.
- **Integration role:** Used by mount parsing (`linux.c` via `get_mount_flags`/`get_mount_flags_or_option`) to interpret OCI mount options.
- **Risks:** Auto-generated file should not be hand-edited; charset guard means non-ISO-646 environments fail compile intentionally; `get_mount_flags_from_wordlist()` only copies names (not flags), so callers must treat it as name inventory.
- **Study notes:** Includes both standard mount flags and libcrun-specific semantic options (`idmap`, `tmpcopyup`, `copy-symlink`, nofollow modes).

## FILE: `sources/virtualization-containers/crun/src/libcrun/mount_flags.h`
- **Purpose:** Defines mount-option parsing data structures and extra-option bit flags.
- **Important symbols/config:** `OPTION_TMPCOPYUP`, `OPTION_RECURSIVE`, `OPTION_IDMAP`, `OPTION_COPY_SYMLINK`, `OPTION_SRC_NOFOLLOW`, `OPTION_DEST_NOFOLLOW`; `struct propagation_flags_s`.
- **Dependencies:** None heavy; consumed by parser and mount orchestration.
- **Integration role:** Shared schema for generated lookup table and runtime mount logic.
- **Risks:** `name` is mutable `char *` even though values are string literals; accidental writes would be unsafe.
- **Study notes:** Extra-option bits are as important as `MS_*` bits for modern features.

## FILE: `sources/virtualization-containers/crun/src/libcrun/mount_flags.perf`
- **Purpose:** Source-of-truth gperf specification for mount option keyword mapping.
- **Important symbols/config:** Full keyword list for classic flags, recursive variants (`r*`), and crun extensions (`idmap`, `tmpcopyup`, `copy-symlink`, `src-nofollow`, `dest-nofollow`).
- **Dependencies:** gperf generation pipeline; `mount_flags.h` definitions.
- **Integration role:** Regenerated into `mount_flags.c`; drives runtime option parsing behavior.
- **Risks:** Any mismatch between `.perf` and committed generated `.c` can create confusing behavior; requires regeneration discipline in builds/releases.
- **Study notes:** Update this file first when adding/removing mount options, then regenerate the C artifact.

