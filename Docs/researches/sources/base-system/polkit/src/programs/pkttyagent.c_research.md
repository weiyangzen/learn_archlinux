# Research: sources/base-system/polkit/src/programs/pkttyagent.c

Source group: `group-004342-e63f7495cb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/polkit/src/programs/meson.build`
- **Purpose**: Declares and builds the four polkit CLI programs in this directory.
- **Important symbols/configuration**:
  - `programs` array maps binary name to dependency list.
  - `executable(...)` loop enforces uniform build settings (`include_directories: top_inc`, `install: true`).
  - Dependency split:
    - `pkexec` links `auth_deps + [libpolkit_agent_dep]`
    - `pkcheck`, `pkttyagent` link `libpolkit_agent_dep`
    - `pkaction` links `libpolkit_gobject_dep`
- **Dependencies**: Meson + internal dependency variables defined higher in project (`auth_deps`, `libpolkit_*_dep`, `top_inc`).
- **Integration role**: Build-system junction tying each tool source (`<name>.c`) to the right auth/polkit libraries.
- **Risks**:
  - Any mismatch between program source file names and list entries breaks build.
  - Dependency drift (e.g., API move between `libpolkit-agent` and `libpolkit-gobject`) will fail link stage.
- **Study notes**: This file is the quickest place to understand which binary needs agent APIs vs plain gobject APIs.

## `sources/base-system/polkit/src/programs/pkaction.c`
- **Purpose**: Lists polkit action definitions; optionally prints one action or verbose metadata.
- **Important symbols/configuration**:
  - CLI opts: `--action-id/-a`, `--verbose/-v`, `--version`.
  - `print_action(...)`:
    - non-verbose: action ID only
    - verbose: description, message, vendor/url, icon, implicit auth defaults, annotations.
  - Sorting via `action_desc_compare_by_action_id_func`.
  - Hardening: `setenv("GIO_USE_VFS","local",1)` disables remote GIO backends.
- **Dependencies**: GLib option/i18n APIs + polkit authority/action-description APIs.
- **Integration role**: Operational introspection tool for policy action catalog exposed by `polkitd`.
- **Risks**:
  - Relies on successful authority connection and action enumeration; failures are terminal.
  - Output stability depends on daemon-provided action metadata/annotations.
- **Study notes**: Good reference for `PolkitActionDescription` fields and implicit authorization semantics.

## `sources/base-system/polkit/src/programs/pkcheck.c`
- **Purpose**: Checks whether a subject is authorized for an action; supports temp auth listing/revocation.
- **Important symbols/configuration**:
  - Manual arg parsing (not `GOptionContext`).
  - Subject selectors:
    - `--process/-p PID[,START_TIME,UID]`
    - `--system-bus-name/-s BUS_NAME`
  - Auth controls:
    - `--action-id/-a`
    - `--allow-user-interaction/-u`
    - `--enable-internal-agent`
    - `--detail/-d KEY VALUE` inserts into `PolkitDetails`
  - Temp auth admin:
    - `--list-temp`
    - `--revoke-temp`
  - Return-code contract:
    - `0` authorized, `1` not authorized, `2` challenge/no usable auth path, `3` dismissed, `126/127` invocation/runtime failures.
  - Internal retry loop (`goto try_again`) after registering text agent.
- **Dependencies**: `libpolkit`, `libpolkit-agent`, GLib, `/proc` access for cmdline reporting.
- **Integration role**: Script-friendly policy probe and session temp-authorization management tool.
- **Risks**:
  - Help text says `--details`, parser uses `--detail` (UX/documentation mismatch).
  - Uses deprecated GLib time API (`GTimeVal`, `g_get_current_time`) and deprecated `PolkitUnixProcess` constructors under ignore pragmas.
  - Reads `/proc/<pid>/cmdline`; partial/failed reads degrade diagnostics.
- **Study notes**: Key file for understanding CLI-facing exit-code semantics and challenge/agent flow.

## `sources/base-system/polkit/src/programs/pkexec.c`
- **Purpose**: setuid-root command launcher that authorizes via polkit, sanitizes environment, then execs as target user.
- **Important symbols/configuration**:
  - CLI: `--user/-u`, `--disable-internal-agent`, `--keep-cwd`, `--help`, `--version`.
  - Security gates:
    - Requires `geteuid()==0` (must be installed setuid root).
    - Clears environment (`clearenv`) and rebuilds allowlisted vars.
    - Validates env values (`validate_environment_variable`) with strict checks; special-case `SHELL` against `/etc/shells`.
    - Linux parent-death handling via `prctl(PR_SET_PDEATHSIG, SIGTERM)`.
    - Rejects orphaned parent (`getppid()==1`).
    - Closes inherited FDs >= 3 via `fdwalk` + `FD_CLOEXEC`.
  - Policy mapping:
    - `find_action_for_path(...)` matches command path/argv1 against policy annotations:
      - `org.freedesktop.policykit.exec.path`
      - `org.freedesktop.policykit.exec.argv1`
      - `org.freedesktop.policykit.exec.allow_gui`
    - Falls back to `org.freedesktop.policykit.exec`.
  - Identity/session:
    - Builds detailed `PolkitDetails` strings for prompt messages.
    - Optional PAM `open_session` path when compiled with `POLKIT_AUTHFW_PAM`.
    - Drops to target user/group (`setgroups/initgroups/setregid/setreuid`) before `execv`.
- **Dependencies**: POSIX auth/process primitives, GLib, polkit + polkit-agent, optional PAM, syslog, Linux-specific `prctl`.
- **Integration role**: Main privileged execution path for desktop/system workflows needing interactive authorization.
- **Risks**:
  - High-risk attack surface (setuid + env handling + exec path); correctness is security-critical.
  - Relies on policy annotations for GUI env passthrough; misconfigured policy can broaden exposure.
  - Some calls (`setreuid/setregid`) do not check immediate return values in all spots (final invariant checks exist, but delayed).
  - Platform divergence: non-Linux lacks parent-death signal behavior.
- **Study notes**: Central file for threat modeling polkit client-side privilege transitions and environment hardening.

## `sources/base-system/polkit/src/programs/pkttyagent.c`
- **Purpose**: Runs a text-mode polkit authentication agent and registers it for a subject/process/bus owner.
- **Important symbols/configuration**:
  - CLI opts:
    - `--fallback` (don’t replace existing agent)
    - `--notify-fd`
    - `--process/-p PID[,START_TIME]`
    - `--system-bus-name/-s`
    - `--version`
  - Default subject: parent process (`getppid()` + `polkit_unix_process_new_for_owner`).
  - Registers listener via `polkit_agent_listener_register_with_options(...)`.
  - Event loop: `g_main_loop_run`.
  - TTY signal/termios handling:
    - Tracks `tty_attrs_changed` signal from listener.
    - On `SIGTERM/SIGINT/SIGTSTP`, restores tty attrs then re-raises signal.
- **Dependencies**: GLib main loop/options, polkit authority, polkit-agent text listener, POSIX signals/termios.
- **Integration role**: Standalone terminal agent used by tools/workflows that need interactive auth without GUI agent.
- **Risks**:
  - Signal/thread/TTY restoration logic is fragile; race conditions can still leave terminal state odd.
  - Requires controlling terminal for text listener; otherwise registration fails.
  - Uses deprecated `PolkitUnixProcess` constructors in parsing fallback paths.
- **Study notes**: Useful for understanding agent registration options (`fallback`) and terminal-state recovery behavior during auth prompts.

