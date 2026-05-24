# Research: sources/virtualization-containers/crun/src/oci_features.h

Source group: `group-029459-607b0f11dadc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/src/checkpoint.c`
- **Purpose:** Implements `crun checkpoint` CLI parsing and dispatch to libcrun/CRIU checkpoint logic.
- **Important symbols/config:** `libcrun_checkpoint_restore_t cr_options`; CRIU-related options (`--image-path`, `--work-path`, `--leave-running`, `--tcp-established`, `--network-lock`, `--manage-cgroups-mode`, optional pre-dump flags).
- **Dependencies:** `argp`; `libcrun/container.h`, `status.h`, `utils.h`; CRIU enums when `HAVE_CRIU && HAVE_DLOPEN`.
- **Integration role:** Converts command-line flags into `cr_options`, initializes runtime context, sets default image directory to `$PWD/checkpoint`, calls `libcrun_container_checkpoint(...)`.
- **Risks:** Global static `cr_options` state; parser functions return `0` when CRIU support is compiled out (silent fallback); unknown mode/method hard-fails.
- **Study notes:** Compare option semantics with `restore.c` for symmetry and verify CRIU-gated behavior in non-CRIU builds.

## `sources/virtualization-containers/crun/src/checkpoint.h`
- **Purpose:** Public declarations for checkpoint command helpers.
- **Important symbols/config:** `crun_parse_manage_cgroups_mode`, `crun_parse_network_lock_method`, `crun_command_checkpoint`.
- **Dependencies:** `crun.h`.
- **Integration role:** Shared by CLI entry files (notably `restore.c`) to reuse parsing helpers.
- **Risks:** Interface stability matters since helper return values are CRIU-enum-dependent.
- **Study notes:** Track call sites if adding new CRIU modes.

## `sources/virtualization-containers/crun/src/create.c`
- **Purpose:** Implements `crun create` command front-end.
- **Important symbols/config:** CLI flags for bundle/config/console/pid/no-pivot/no-new-keyring/preserve-fds; `config_file="config.json"`.
- **Dependencies:** `run_create.h` shared create/run execution path.
- **Integration role:** Thin wrapper delegating to `crun_run_create_internal(..., libcrun_container_create, ...)`.
- **Risks:** Stateful statics (`crun_context`, `bundle`, `config_file`) rely on one-command-per-process assumption.
- **Study notes:** Most behavior lives in `run_create.c`; this file mainly exposes command-specific flags.

## `sources/virtualization-containers/crun/src/create.h`
- **Purpose:** Declaration for `crun_command_create`.
- **Important symbols/config:** Single command prototype.
- **Dependencies:** `crun.h`.
- **Integration role:** Included by `crun.c` command registry.
- **Risks:** Low; header drift if signature changes.
- **Study notes:** Keep aligned with command table in `crun.c`.

## `sources/virtualization-containers/crun/src/crun.c`
- **Purpose:** Main CLI entrypoint, global option parsing, command dispatch, version/features printout, context initialization.
- **Important symbols/config:** `struct crun_global_arguments`; command registry (`commands[]`); compile-time feature gates (`HAVE_CRIU`, `HAVE_SYSTEMD`, etc.); handler loading from `CRUN_LIBDIR/handlers`.
- **Dependencies:** `argp`, dynamic loading (`dlopen`) when enabled, many command headers, libcrun logging/handler/status APIs.
- **Integration role:** Central orchestration layer connecting user CLI to per-command handlers and libcrun backend.
- **Risks:** Passing `argv[first_argument]` without deep validation for edge/no-arg paths; global state (`arguments`, `handler_manager`, `command`) is process-wide; command availability differs by build flags.
- **Study notes:** Critical file for behavior consistency across subcommands; inspect `init_libcrun_context` and `parse_opt` first when debugging global behavior.

## `sources/virtualization-containers/crun/src/crun.h`
- **Purpose:** Shared CLI-layer types and helper declarations.
- **Important symbols/config:** `struct crun_global_arguments` fields (`root`, logging, handler, cgroup mode flags, argv/argc).
- **Dependencies:** `libcrun/container.h` for context/error/container types.
- **Integration role:** Common contract across all command modules.
- **Risks:** Any field change impacts all commands.
- **Study notes:** Distinguish global CLI args (this struct) from per-command option structs.

## `sources/virtualization-containers/crun/src/delete.c`
- **Purpose:** Implements `crun delete` with optional force and regex bulk deletion.
- **Important symbols/config:** `delete_options {force, regex}`; `-f`, `-r`.
- **Dependencies:** POSIX regex; libcrun container list/delete/status utilities.
- **Integration role:** Performs single or multi-container deletion after context initialization.
- **Risks:** Regex bulk mode masks per-container failures as warnings and still returns success; user may miss partial failure.
- **Study notes:** Bulk-delete pattern mirrors `kill.c` and is useful for consistency checks.

## `sources/virtualization-containers/crun/src/delete.h`
- **Purpose:** Declaration for delete command handler.
- **Important symbols/config:** `crun_command_delete(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Registered by `crun.c`.
- **Risks:** Minimal.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/exec.c`
- **Purpose:** Implements `crun exec`, including inline process spec construction when `--process` is not provided.
- **Important symbols/config:** `exec_options_s`; dynamic accumulators for `--env` and `--cap`; `make_oci_process_user`; `libcrun_container_exec_with_options`.
- **Dependencies:** OCI schema structs, libcrun container/linux/utils APIs, `argp`.
- **Integration role:** Bridges user flags into either process JSON path or generated `runtime_spec_schema_config_schema_process`.
- **Risks:** Manual memory assembly is complex; `process->args_len = argc` looks suspicious vs actual copied arg count; global static options can retain state if reused in-process.
- **Study notes:** High-value file for security-sensitive exec controls (`no_new_privs`, SELinux/AppArmor labels, capabilities).

## `sources/virtualization-containers/crun/src/exec.h`
- **Purpose:** Declaration for exec command handler.
- **Important symbols/config:** `crun_command_exec(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command table hook.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/kill.c`
- **Purpose:** Implements `crun kill` (single, all processes, or regex batch containers).
- **Important symbols/config:** `kill_options {all, regex}`; default signal `SIGTERM`.
- **Dependencies:** POSIX regex/signal headers; libcrun kill/list APIs.
- **Integration role:** Converts CLI signal+scope into kill operations.
- **Risks:** Regex mode performs best-effort warnings and returns success even with per-item failures.
- **Study notes:** Signal string parsing/validation is deferred to libcrun.

## `sources/virtualization-containers/crun/src/kill.h`
- **Purpose:** Declaration for kill handler.
- **Important symbols/config:** `crun_command_kill(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Registered in `crun.c`.
- **Risks:** Minimal.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/list.c`
- **Purpose:** Implements `crun list` in table or JSON mode, with quiet IDs-only mode.
- **Important symbols/config:** `list_options {quiet, format}`; formats `LIST_TABLE`/`LIST_JSON`.
- **Dependencies:** libcrun list/status/state-string APIs.
- **Integration role:** User-facing inventory view of containers.
- **Risks:** Table output depends on runtime status reads that may fail per-container and be downgraded to warnings; command may still succeed partially.
- **Study notes:** `-f json` path delegates fully to libcrun; table formatting is local.

## `sources/virtualization-containers/crun/src/list.h`
- **Purpose:** Declaration for list handler.
- **Important symbols/config:** `crun_command_list(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registry.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/mounts.c`
- **Purpose:** Implements `crun mounts add|remove CONTAINER FILE`.
- **Important symbols/config:** No flags; positional subcommand dispatch (`add`/`remove`).
- **Dependencies:** libcrun mount add/remove-from-file APIs.
- **Integration role:** Extends runtime with dynamic mount management.
- **Risks:** Argument order is non-obvious (`mounts [add|remove] CONTAINER FILE`); minimal validation beyond exact arg count and subcommand string.
- **Study notes:** Error path uses `crun_make_error` for unknown subcommand.

## `sources/virtualization-containers/crun/src/mounts.h`
- **Purpose:** Declaration for mounts handler.
- **Important symbols/config:** `crun_command_mounts(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registry.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/oci_features.c`
- **Purpose:** Implements `crun features` producing OCI features JSON.
- **Important symbols/config:** Many `crun_features_add_*` helpers mapping `features_info_s` into JSON fields (`linux`, `annotations`, seccomp/cgroup/caps/etc.).
- **Dependencies:** `json-c` and OCI json generator (`ocispec/json_common.h`), libcrun feature discovery.
- **Integration role:** Runtime capability introspection for tooling compatibility checks.
- **Risks:** Manual JSON assembly is verbose and easy to drift from OCI expectations; stringified booleans in annotations are intentional but easy to misread.
- **Study notes:** Good reference for supported feature surface; compare output schema with OCI runtime-spec features spec.

## `sources/virtualization-containers/crun/src/oci_features.h`
- **Purpose:** Declaration for features command handler.
- **Important symbols/config:** `crun_command_features(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Registered in top-level command table.
- **Risks:** Minimal.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/pause.c`
- **Purpose:** Implements `crun pause CONTAINER`.
- **Important symbols/config:** No options; just arg presence checks and dispatch.
- **Dependencies:** libcrun pause API.
- **Integration role:** Lifecycle control command.
- **Risks:** `crun_assert_n_args(..., 1, 2)` allows an unexpected extra positional argument.
- **Study notes:** Similar structure to `start/state/unpause`; candidate for shared helper simplification.

## `sources/virtualization-containers/crun/src/pause.h`
- **Purpose:** Declaration for pause handler.
- **Important symbols/config:** `crun_command_pause(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registry.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/ps.c`
- **Purpose:** Implements `crun ps CONTAINER` with table/JSON PID output.
- **Important symbols/config:** `ps_options.format`; `libcrun_container_read_pids(..., true, ...)`.
- **Dependencies:** libcrun cgroup/container APIs.
- **Integration role:** Process introspection command.
- **Risks:** Output includes only PIDs (not command metadata), so parity with richer OCI/runc expectations may differ.
- **Study notes:** JSON formatting is local and simple; any schema change requires edits here.

## `sources/virtualization-containers/crun/src/ps.h`
- **Purpose:** Declaration for ps handler.
- **Important symbols/config:** `crun_command_ps(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command table link.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/restore.c`
- **Purpose:** Implements `crun restore` from CRIU images with runtime/security tuning flags.
- **Important symbols/config:** `cr_options` fields (`image/work path`, tcp flags, detach, locks, LSM profile/context, cgroup/network modes); bundle handling with `realpath`/`chdir`.
- **Dependencies:** `checkpoint.h` parsers, libcrun restore APIs.
- **Integration role:** Counterpart to checkpoint path, reconstructing container state.
- **Risks:** `cr_options.manage_cgroups_mode = -1;` is set **after** arg parsing, likely overriding user-provided `--manage-cgroups-mode`; path/chdir handling is stateful.
- **Study notes:** Audit this file first for checkpoint/restore option parity and potential cgroup-mode bug.

## `sources/virtualization-containers/crun/src/restore.h`
- **Purpose:** Declaration for restore handler.
- **Important symbols/config:** `crun_command_restore(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registry (CRIU-gated in `crun.c`).
- **Risks:** Availability depends on build flags.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/run.c`
- **Purpose:** Implements `crun run` frontend (create+start lifecycle).
- **Important symbols/config:** `--detach`, `--keep`, bundle/config/no-pivot/no-new-keyring/FD flags; `get_options()` maps `--keep` to `LIBCRUN_RUN_OPTIONS_KEEP`.
- **Dependencies:** `run_create.h` shared engine.
- **Integration role:** Wrapper to `crun_run_create_internal(..., libcrun_container_run, ...)`.
- **Risks:** Global static state (e.g., `keep`) assumes single command execution per process.
- **Study notes:** Compare with `create.c`; only meaningful behavioral delta is run option flags.

## `sources/virtualization-containers/crun/src/run.h`
- **Purpose:** Declaration for run handler.
- **Important symbols/config:** `crun_command_run(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registration.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/run_create.c`
- **Purpose:** Shared implementation for `run` and `create` command setup.
- **Important symbols/config:** `crun_run_create_internal(...)`; common parsing, bundle/config canonicalization, context init, container spec load, `LISTEN_FDS` integration.
- **Dependencies:** libcrun container loading/run-create APIs.
- **Integration role:** Core path reducing duplication between run/create.
- **Risks:** Depends on caller-provided statics (`config_file_ptr`, `bundle_ptr`); changes here affect both commands.
- **Study notes:** Central place for path semantics (`realpath`, `chdir`) and FD passing behavior.

## `sources/virtualization-containers/crun/src/run_create.h`
- **Purpose:** Declarations/types for shared run/create helper.
- **Important symbols/config:** `container_run_create_func_t`, `get_options_func_t`, `crun_run_create_internal`.
- **Dependencies:** `crun.h`.
- **Integration role:** Contract for `run.c` and `create.c`.
- **Risks:** Signature stability is important for both commands.
- **Study notes:** Useful abstraction point for future lifecycle command variants.

## `sources/virtualization-containers/crun/src/spec.c`
- **Purpose:** Implements `crun spec` to generate default OCI `config.json`.
- **Important symbols/config:** `--bundle`, `--file`, `--rootless`; default output `config.json`; overwrite protection only when default filename is used.
- **Dependencies:** libcrun spec generator.
- **Integration role:** Bootstrap command for creating bundle configs.
- **Risks:** Existing file checks differ depending on `--file`; behavior may surprise users expecting strict no-overwrite globally.
- **Study notes:** Rootless option flips boolean passed to `libcrun_container_spec(!rootless, ...)`.

## `sources/virtualization-containers/crun/src/spec.h`
- **Purpose:** Declaration for spec handler.
- **Important symbols/config:** `crun_command_spec(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registry.
- **Risks:** Minimal.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/start.c`
- **Purpose:** Implements `crun start CONTAINER`.
- **Important symbols/config:** No command flags; strict single container arg.
- **Dependencies:** libcrun start API.
- **Integration role:** Lifecycle transition from created to running.
- **Risks:** Very thin wrapper; all semantics delegated to backend.
- **Study notes:** Similar minimalist pattern to pause/state/unpause.

## `sources/virtualization-containers/crun/src/start.h`
- **Purpose:** Declaration for start handler.
- **Important symbols/config:** `crun_command_start(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command table entry.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/state.c`
- **Purpose:** Implements `crun state CONTAINER`, printing OCI state JSON via libcrun.
- **Important symbols/config:** No options; simple positional parsing.
- **Dependencies:** libcrun state API.
- **Integration role:** Query endpoint for external tooling/orchestrators.
- **Risks:** None locally; backend output contract critical for compatibility.
- **Study notes:** Output stream is `stdout` directly from libcrun.

## `sources/virtualization-containers/crun/src/state.h`
- **Purpose:** Declaration for state handler.
- **Important symbols/config:** `crun_command_state(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Registered command interface.
- **Risks:** Minimal.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/unpause.c`
- **Purpose:** Implements `crun resume CONTAINER` (function name `unpause`).
- **Important symbols/config:** Args doc uses `resume`; calls `libcrun_container_unpause`.
- **Dependencies:** libcrun unpause API.
- **Integration role:** Lifecycle recovery from paused state.
- **Risks:** `crun_assert_n_args(..., 1, 2)` allows extra unused arg.
- **Study notes:** Command aliasing handled in `crun.c` (`resume` mapped to this handler).

## `sources/virtualization-containers/crun/src/unpause.h`
- **Purpose:** Declaration for unpause/resume handler.
- **Important symbols/config:** `crun_command_unpause(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command registry.
- **Risks:** Low.
- **Study notes:** N/A.

## `sources/virtualization-containers/crun/src/update.c`
- **Purpose:** Implements `crun update` for cgroup/resource tuning and Intel RDT settings.
- **Important symbols/config:** Option-to-resource mapping via `descriptors[]`; `set_value()` builds `libcrun_update_value_s[]`; supports `--resources FILE` and direct flags; RDT via `--l3-cache-schema`/`--mem-bw-schema`.
- **Dependencies:** libcrun update APIs (`update_from_values`, `update_from_file`, `update_intel_rdt`).
- **Integration role:** Runtime resource mutation endpoint.
- **Risks:** Direct CLI values are treated as strings/numeric hints and validated later; mixed update paths can produce partial updates if later RDT step fails.
- **Study notes:** Descriptor table is the key extension point when adding new update flags.

## `sources/virtualization-containers/crun/src/update.h`
- **Purpose:** Declaration for update handler.
- **Important symbols/config:** `crun_command_update(...)`.
- **Dependencies:** `crun.h`.
- **Integration role:** Command table entry.
- **Risks:** Minimal.
- **Study notes:** N/A.

