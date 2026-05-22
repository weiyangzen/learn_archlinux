# Research: sources/base-system/bash/shell.c

## Purpose
Main process bootstrap and lifecycle controller for Bash: argument parsing, mode selection (interactive/script/`-c`/wordexp), startup file policy, shell initialization/reinitialization, script opening, and final exit flow.

## Important symbols/config
- Global runtime identity/state: `shell_initialized`, `bash_argv_initialized`, `login_shell`, `interactive`, `interactive_shell`, `startup_state`, `reading_shell_script`, `shell_name`, `current_user`, `current_host_name`.
- Invocation options: `parse_long_options()`, `parse_shell_options()`, `long_args[]`.
- Startup pipeline: `run_startup_files()`, `execute_profile_file()`, `execute_bashrc_file()`, `execute_env_file()`.
- Initialization paths: `init_interactive`, `init_noninteractive`, `init_interactive_script`, `shell_initialize`, `shell_reinitialize`.
- Script/input plumbing: `open_shell_script`, `set_bash_input`, `unset_bash_input`.
- Exit paths: `exit_shell`, `subshell_exit`, `sh_exit`.

## Dependencies
- Integrates parser, traps/signals, jobs, history/readline, builtins, variables/options, path/command lookup.
- Uses platform uid/gid and file/tty APIs to handle privilege and script file validation.

## Integration role
- Top-level orchestrator tying together startup policy, environment import, signal/trap setup, and main reader loop.
- Determines POSIX/`sh` compatibility mode and restricted shell behavior.

## Risks
- Startup-file matrix is intricate (interactive vs non-interactive, login, ssh/rsh, posix, privileged, restricted).
- Reinitialization path must keep state coherent across `setjmp`-based reinvocations.
- Script-open logic mixes PATH fallback, binary checks, tty behavior, and fd relocation.

## Study notes
- `main()` has multiple staged setjmp guards (`top_level`, `subshell_top_level`) for robust control-flow recovery.
- Option `-O` shopt options are deferred and replayed after base initialization (`run_shopt_alist`).
