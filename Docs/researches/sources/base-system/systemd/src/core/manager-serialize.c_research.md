# Research: sources/base-system/systemd/src/core/manager-serialize.c

Source group: `group-008615-e11803c32e54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/systemd/src/core/main.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/main.c)
- **Purpose:** PID 1 / user-manager entrypoint; orchestrates boot-time setup, config+CLI+kernel-cmdline parsing, `Manager` lifecycle, reload/reexec/switch-root/shutdown transitions.
- **Important symbols/configuration:** `arg_action` and many `arg_*` globals hold merged runtime settings; `parse_proc_cmdline_item()` handles `systemd.*` kernel keys; `parse_config_file()` defines `Manager` config table; `parse_argv()` applies CLI overrides; `initialize_runtime()`, `initialize_security()`, `invoke_main_loop()`, `do_reexecute()`, `become_shutdown()` drive phase transitions.
- **Dependencies:** Broad cross-subsystem coupling (logging, cgroups, MAC/LSM, watchdog, unit/job manager, serialization, varlink/dbus, mount/switch-root, kernel sysctls/rlimits, fd passing).
- **Integration role:** Central coordinator that wires static config into `Manager`, starts it (`manager_startup`), queues default target, then reacts to objectives from `manager_loop` and performs reexec/switch-root/shutdown handoff.
- **Risks:** High complexity and many conditional paths (`PID1` vs user, initrd vs real root, reexec vs fresh boot) make precedence/order bugs likely; fd ownership/`CLOEXEC` filtering is subtle; serialization/reexec fallback paths are failure-sensitive; security posture depends on early setup ordering.
- **Study notes:** Good tracing anchors are `main()` phase blocks, `parse_configuration()` precedence chain, and reexec path trio `prepare_reexecute()` → `invoke_main_loop()` objective return → `do_reexecute()`.

## [sources/base-system/systemd/src/core/main.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/main.h)
- **Purpose:** Exposes crash/core-related global runtime flags from `main.c` to other core modules.
- **Important symbols/configuration:** `arg_dump_core`, `arg_crash_chvt`, `arg_crash_shell`, `arg_crash_action`.
- **Dependencies:** `core-forward.h`, `crash-handler.h`.
- **Integration role:** Shared state boundary for crash handling behavior configured via cmdline/config.
- **Risks:** Global mutable state; consumers must assume values can be reset/reparsed across reload/reexec.
- **Study notes:** Keep in sync with `reset_arguments()` defaults and parser logic in `main.c`.

## [sources/base-system/systemd/src/core/manager-dump.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/manager-dump.c)
- **Purpose:** Developer-facing debug dump of manager/jobs/units, plus string-producing helpers.
- **Important symbols/configuration:** `manager_dump_jobs()`, `manager_dump_units()`, `manager_dump_header()`, `manager_dump()`, `manager_get_dump_string()`, `manager_test_summary()`.
- **Dependencies:** `hashmap` iteration, `unit_dump()`/`job_dump()`, `memstream` utilities, bus subscription tracking, fnmatch-based pattern filtering.
- **Integration role:** Used for diagnostics and `--test` summaries; intentionally non-stable human-readable output.
- **Risks:** Output order follows hashmap iteration (not guaranteed stable ordering); format is explicitly unstable and unsuitable for machine parsing.
- **Study notes:** Passing `patterns=NULL` includes manager header; non-NULL patterns restrict output to matching units/jobs.

## [sources/base-system/systemd/src/core/manager-dump.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/manager-dump.h)
- **Purpose:** Public declarations for manager dump/test-summary helpers.
- **Important symbols/configuration:** Function prototypes for dump-to-`FILE*`, dump-to-string, and test summary.
- **Dependencies:** `core-forward.h` for `Manager`.
- **Integration role:** Interface consumed by `main.c` (`manager_test_summary`) and likely debug/bus paths.
- **Risks:** Thin header; main risk is API drift vs `manager-dump.c`.
- **Study notes:** No config/state here; pure interface.

## [sources/base-system/systemd/src/core/manager-serialize.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/manager-serialize.c)
- **Purpose:** Serialize/deserialize `Manager` runtime state, unit state, and fd inventory across reload/reexec/switch-root.
- **Important symbols/configuration:** `manager_serialize()`, `manager_deserialize()`, `manager_deserialize_units()`, `manager_collect_serialized_unit_names()`, orphan handling via `manager_synthesize_orphaned_unit()` for alias-collision safety, UID/GID IPC flags via `DESTROY_IPC_FLAG`, timestamp filtering in `manager_timestamp_shall_serialize()`.
- **Dependencies:** Unit/job serialization, fdset/FD transfer helpers, dynamic-user, exec runtime, varlink servers, bus tracking, BPF restrict-fsaccess serialization, parse/deserialize helpers.
- **Integration role:** Core state continuity mechanism used by reexec paths in `main.c`; prevents loss/corruption of live state while transitioning process image/root.
- **Risks:** Serialization format is permissive (unknown keys ignored), so behavior depends on robust defaults; fd lifecycle is delicate; alias/orphan synthesis is correctness-critical to avoid overwriting canonical unit state.
- **Study notes:** Two-phase unit deserialize (collect names then load) enables alias-collision detection; reload path intentionally skips varlink server reconstruction; switching-root suppresses client env serialization.

## [sources/base-system/systemd/src/core/manager-serialize.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/manager-serialize.h)
- **Purpose:** Exposes manager serialization API and IPC-destruction flag constant.
- **Important symbols/configuration:** `DESTROY_IPC_FLAG`, `manager_open_serialization()`, `manager_serialize()`, `manager_deserialize()`.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Contract between core main loop/reexec code and serialization implementation.
- **Risks:** Constant semantics (`DESTROY_IPC_FLAG` bit usage) must remain aligned with hashmap value encoding in implementation.
- **Study notes:** Small but central interface for state handoff reliability.

