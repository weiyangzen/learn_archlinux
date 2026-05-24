# Research: sources/base-system/systemd/src/core/generate-bpf-delegate-configs.py

Source group: `group-008612-ef031fe026ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/core/execute.c`
- **Purpose:** Core execution engine for unit commands: builds runtime execution state, decides namespace/sandbox behavior, spawns `sd-executor`, manages TTY prep/reset, per-invocation cgroup targeting, cleanup helpers, and serialization-friendly dump/introspection utilities.
- **Important symbols/config:** `exec_spawn()`, `exec_needs_*_namespace()`, `exec_get_protect_control_groups()`, `exec_context_init()/done()`, `exec_context_apply_environment()`, `exec_context_tty_reset()/revert_tty()`, `exec_shared_runtime_*`, `exec_runtime_*`, `exec_params_*_clear()`, `exec_directory_*`, `exec_status_*`, enum string tables (`exec_input/output/...`).
- **Dependencies:** Heavy coupling to cgroups (`cg_create/attach`), namespaces/mount setup logic, capability handling, seccomp/libbpf conditionals, terminal control, serialization (`exec_serialize_invocation()`), manager state (`executor_fd/path`), and filesystem utilities.
- **Integration role:** PID1-side preps invocation and sends serialized state to `sd-executor`; also provides shared helpers used by both manager and executor contexts (state dumping, effective defaults, policy calculations).
- **Risks:** Very high complexity and policy fan-in (mount/ns/cgroup/security interactions); silent downgrades (e.g., cgroup namespace unsupported); best-effort logging can hide partial hardening failures; many ownership/FD lifetime edges; behavior depends on runtime kernel features and compile-time flags.
- **Study notes:** Trace `exec_spawn()` end-to-end with `execute-serialize.c` + `exec_invoke()`; separately map mount-namespace decision tree in `exec_needs_mount_namespace()` and shared-runtime lifecycle (`acquire`→`serialize`→`deserialize`→`vacuum/destroy`).

## FILE: `sources/base-system/systemd/src/core/execute.h`
- **Purpose:** Public core API/types for execution pipeline and sandbox/runtime metadata.
- **Important symbols/config:** `ExecContext`, `ExecParameters`, `ExecRuntime`, `ExecSharedRuntime`, `ExecCommand`, `ExecStatus`; enums for stdio, preserve, keyring, THP, clean masks; `ExecFlags`; helper inlines (`exec_input_is_terminal`, `exec_context_has_tty`).
- **Dependencies:** Pulls unit/core forward types, namespace/cpu/numa/rlimit/time abstractions, logging context macros for executor-side unit-scoped logs.
- **Integration role:** Contract between PID1 (`execute.c`) and executor (`executor.c`, `exec-invoke`); centralizes what is serialized vs runtime-only.
- **Risks:** Struct growth/ABI-like drift across serializer/deserializer must stay synchronized; many bitfields/default semantics can be misread.
- **Study notes:** Keep `ExecContext` fields aligned with `exec_context_init()`, dump functions, and serialization code paths.

## FILE: `sources/base-system/systemd/src/core/executor.c`
- **Purpose:** `sd-executor` entrypoint; parses CLI, deserializes invocation from fd, invokes execution, reports failures with structured logs.
- **Important symbols/config:** `--deserialize FD`; `run()` initializes logging/MAC lazily, clears ambient caps, gathers fds via `fdset_new_fill()`, calls `exec_deserialize_invocation()` then `exec_invoke()`.
- **Dependencies:** `execute-serialize`, `exec-invoke`, logging/options framework, cgroup/context cleanup helpers, SELinux/MAC init.
- **Integration role:** Child process spawned by PID1 in `exec_spawn()`; executes already-computed policy with minimal extra parsing.
- **Risks:** Incorrect FD/capability handling would leak privilege/state; serialization trust boundary is critical.
- **Study notes:** Pair with `execute.c::exec_spawn()` to understand parent/child handoff and CLONE_INTO_CGROUP behaviors.

## FILE: `sources/base-system/systemd/src/core/fuzz-execute-serialize.c`
- **Purpose:** Fuzzer harness for exec invocation deserialize/serialize roundtrips.
- **Important symbols/config:** `exec_fuzz_one()` does deserialize → serialize → deserialize; explicit FD sanitization before deep clear to avoid close/assert issues with fake fuzz FDs.
- **Dependencies:** `execute-serialize`, `execute` data types, `fdset`, fuzz helpers.
- **Integration role:** Regression guard for parser robustness and memory safety around invocation state encoding.
- **Risks:** Coverage limited to harnessed flow; manual cleanup workarounds indicate fragile ownership assumptions under malformed input.
- **Study notes:** Good reference for minimal safe construction/teardown of `ExecContext/ExecParameters/ExecRuntime`.

## FILE: `sources/base-system/systemd/src/core/fuzz-manager-serialize.c`
- **Purpose:** Fuzz manager (de)serialization stability.
- **Important symbols/config:** Creates test manager with `MANAGER_TEST_RUN_MINIMAL|MANAGER_TEST_DONT_OPEN_EXECUTOR`; deserializes fuzz input, serializes twice (strict/non-strict mode toggle).
- **Dependencies:** `manager`, `manager-serialize`, `fdset`, fuzz utilities.
- **Integration role:** Hardens manager state persistence parser/emitter against malformed state blobs.
- **Risks:** Not full behavior fuzzing; focuses serialization surfaces.
- **Study notes:** Useful for understanding expected manager construction flags in isolated test mode.

## FILE: `sources/base-system/systemd/src/core/fuzz-manager-serialize.options`
- **Purpose:** libFuzzer config.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** libFuzzer runtime.
- **Integration role:** Caps input size for this target.
- **Risks:** Larger-path bugs beyond 64KiB may be missed.
- **Study notes:** Tune when expanding corpus or stress testing parser scalability.

## FILE: `sources/base-system/systemd/src/core/fuzz-unit-file.c`
- **Purpose:** Fuzz unit fragment parsing and dump paths.
- **Important symbols/config:** First line selects `UnitType`; validates type has loader; parses fragment via `config_parse`; dumps unit and manager; skips `ListenNetlink` when MSAN false-positive condition detected.
- **Dependencies:** conf parser, load fragment tables, unit/manager constructors, memstream.
- **Integration role:** Exercises config parsing surface across unit types.
- **Risks:** Skipping paths under MSAN leaves some parser behaviors less tested there.
- **Study notes:** Shows minimal way to instantiate a unit object for parser tests.

## FILE: `sources/base-system/systemd/src/core/fuzz-unit-file.options`
- **Purpose:** libFuzzer config for unit-file target.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** libFuzzer runtime.
- **Integration role:** Input-size bound.
- **Risks:** Same 64KiB ceiling tradeoff as above.
- **Study notes:** Straightforward tunable only.

## FILE: `sources/base-system/systemd/src/core/generate-bpf-delegate-configs.py`
- **Purpose:** Script to extract `enum bpf_*` values and generate either C string tables or DocBook snippets.
- **Important symbols/config:** CLI: `<code|doc> <header>`; parses enums `bpf_cmd/map_type/prog_type/attach_type`; converts snake_case to camelCase.
- **Dependencies:** Python stdlib (`re`, `sys`), expected kernel-style enum formatting.
- **Integration role:** Build/docs helper to keep BPF delegate option names synchronized with headers.
- **Risks:** Regex parser is format-sensitive; minor bug in error message references `format` instead of `output`; may miss atypical enum syntax.
- **Study notes:** If enum style changes, this script likely needs updates first.

## FILE: `sources/base-system/systemd/src/core/generator-setup.c`
- **Purpose:** Utility functions for generator directory lifecycle.
- **Important symbols/config:** `lookup_paths_mkdir_generator()`, `lookup_paths_trim_generator()`, `lookup_paths_flush_generator()`.
- **Dependencies:** `LookupPaths`, mkdir/rm helpers with labeling.
- **Integration role:** Prepares and cleans generated unit output dirs (`generator`, `generator_early`, `generator_late`, `temporary_dir`).
- **Risks:** Flush is destructive by design; assumes paths are correctly resolved by caller.
- **Study notes:** Read alongside generator invocation flow to see when trim vs flush is expected.

## FILE: `sources/base-system/systemd/src/core/generator-setup.h`
- **Purpose:** Header for generator setup helpers.
- **Important symbols/config:** Function declarations for mkdir/trim/flush.
- **Dependencies:** `core-forward.h` (`LookupPaths`).
- **Integration role:** Small interface boundary for generator path management.
- **Risks:** None beyond caller misuse.
- **Study notes:** Minimal; logic lives entirely in `.c`.

## FILE: `sources/base-system/systemd/src/core/ima-setup.c`
- **Purpose:** Optional early boot IMA policy loading from `/etc/ima/ima-policy` into securityfs.
- **Important symbols/config:** `ima_setup()` under `#if ENABLE_IMA`; tries direct write of policy path to kernel interface, falls back to line-by-line copy.
- **Dependencies:** securityfs (`/sys/kernel/security/ima`), file I/O helpers, logging.
- **Integration role:** Security policy bootstrap step when IMA is enabled.
- **Risks:** Fallback writes line-by-line and may fail mid-policy; behavior depends on kernel IMA interface semantics and prior policy state (W_OK check).
- **Study notes:** Check ordering against other early security setup to avoid conflicting policy ownership.

## FILE: `sources/base-system/systemd/src/core/ima-setup.h`
- **Purpose:** Declares `ima_setup()`.
- **Important symbols/config:** Single function prototype.
- **Dependencies:** None significant.
- **Integration role:** Allows init path to invoke IMA policy setup.
- **Risks:** None in header itself.
- **Study notes:** Trivial interface.

## FILE: `sources/base-system/systemd/src/core/import-creds.c`
- **Purpose:** Imports credentials from multiple external channels into systemd credential directories, enforces size/name rules, sets env vars, and makes dirs read-only.
- **Important symbols/config:** `import_credentials()` orchestrates sources: boot sidecars, kernel cmdline (`systemd.set_credential*`), QEMU fw_cfg, SMBIOS type 11 strings, initrd handoff dir; constants `SYSTEM_CREDENTIALS_DIRECTORY`, `ENCRYPTED_SYSTEM_CREDENTIALS_DIRECTORY`; limit checks via `credential_size_ok()`.
- **Dependencies:** credential utility stack, mount/path/fs helpers, virtualization/container detection, SMBIOS/fw_cfg readers, cmdline parser.
- **Integration role:** Early-boot bridge from platform-provided secrets/config into uniform `$CREDENTIALS_DIRECTORY` / `$ENCRYPTED_CREDENTIALS_DIRECTORY` consumption model.
- **Risks:** Trust boundary is nuanced (trusted vs untrusted inputs); duplicate names ignored; partial import failures logged but may leave mixed state; confidentiality depends on mount/read-only transitions succeeding.
- **Study notes:** Study source-specific trust assumptions and when import is skipped due to pre-set env vars; check `setenv_notify_socket()` side effect (`vmm.notify_socket` credential to `NOTIFY_SOCKET`).

## FILE: `sources/base-system/systemd/src/core/import-creds.h`
- **Purpose:** Declares credential import entrypoint.
- **Important symbols/config:** `int import_credentials(void);`
- **Dependencies:** None significant.
- **Integration role:** Called during early manager boot sequencing.
- **Risks:** None in header itself.
- **Study notes:** Pair with boot order code to see when env vars are already set.

## FILE: `sources/base-system/systemd/src/core/ipe-setup.c`
- **Purpose:** Optional early boot IPE policy loader/updater/activator from configured `.p7b` files.
- **Important symbols/config:** `ipe_setup()` under `#if ENABLE_IPE`; scans `ipe` config dirs via `conf_files_list_nulstr`; writes to `/sys/kernel/security/ipe/new_policy` or existing `.../policies/<name>/update`, then activates via `active=1`.
- **Dependencies:** securityfs IPE interface, conf-file discovery, atomic copy/write helpers, path validation.
- **Integration role:** Applies signed IPE policies as part of system security initialization.
- **Risks:** Requires complete one-shot binary copy (kernel rejects partial); policy naming/activation failures abort; `ESTALE` treated as already-loaded newer/equal version.
- **Study notes:** Validate policy discovery precedence/masking behavior from `conf_files_list_nulstr()` when debugging unexpected policy selection.

## FILE: `sources/base-system/systemd/src/core/ipe-setup.h`
- **Purpose:** Declares `ipe_setup()`.
- **Important symbols/config:** Single prototype.
- **Dependencies:** None significant.
- **Integration role:** Hook for boot-time IPE initialization.
- **Risks:** None in header.
- **Study notes:** Minimal interface wrapper.

