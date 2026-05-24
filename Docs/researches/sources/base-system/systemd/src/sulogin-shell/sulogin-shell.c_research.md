# Research: sources/base-system/systemd/src/sulogin-shell/sulogin-shell.c

Source group: `group-008837-5ba2a774d284`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/sulogin-shell/meson.build`

- **Purpose**: Adds a `systemd-sulogin-shell` executable to the build via the shared `libexec_template`.
- **Important symbols/configuration**:
  - `executables += [...]`: extends Meson build target list.
  - `'name': 'systemd-sulogin-shell'`
  - `'sources': files('sulogin-shell.c')`
- **Dependencies**:
  - Implicitly depends on Meson variables defined elsewhere (`executables`, `libexec_template`).
  - Compiles `sulogin-shell.c`.
- **Integration role**:
  - Registers this helper as a libexec-style binary in systemd’s build graph.
- **Risks**:
  - If `libexec_template` behavior changes upstream, install path/runtime expectations for this helper may shift.
  - No per-target compile flags here, so behavior is fully inherited from global/template settings.
- **Study notes**:
  - To understand install location and hardening flags, inspect where `libexec_template` is defined in the broader Meson setup.

## FILE: `sources/base-system/systemd/src/sulogin-shell/sulogin-shell.c`

- **Purpose**: Implements `systemd-sulogin-shell`, a recovery/single-user login loop that runs `sulogin`, then attempts to resume boot by isolating to the normal boot target.
- **Important symbols/configuration**:
  - `target_is_inactive(sd_bus*, const char*)`: checks unit `ActiveState` over D-Bus.
  - `start_target(sd_bus*, const char*)`: calls systemd manager `StartUnit(target, "isolate")`.
  - `fork_wait(const char* const cmdline[])`: forks and executes `SULOGIN`, waits for termination.
  - `print_mode(const char*)`: user-facing guidance text.
  - `run(...)`: main control flow.
  - `SYSTEMD_SULOGIN_FORCE` (env + kernel cmdline boolean): enables `sulogin --force` (passwordless when root locked).
  - Target selection:
    - `SPECIAL_INITRD_TARGET` when `in_initrd()`
    - `SPECIAL_DEFAULT_TARGET` otherwise.
- **Dependencies**:
  - systemd internal libs/utilities: bus helpers, logging, cmdline parsing, initrd detection, pid/process helpers, special target constants.
  - `sd-bus` for manager communication.
  - External executable macro/path: `SULOGIN`.
- **Integration role**:
  - Sits between emergency login and normal boot continuation.
  - After each shell exit, reloads manager config and tries to transition to the appropriate target; otherwise loops back to single-user shell fallback.
- **Risks**:
  - Infinite loop behavior by design; if D-Bus/systemd manager remains unhealthy, user repeatedly falls back to sulogin.
  - `--force` reduces authentication strictness in locked-root scenarios.
  - Transition requires target being `"inactive"`; unexpected target states block continuation and keep fallback loop.
- **Study notes**:
  - The `isolate` job mode is central: it replaces active unit graph similarly to switching runlevel/target.
  - Error handling is intentionally tolerant: most failures warn and continue fallback rather than exiting hard.
  - For deeper behavior, inspect definitions of `SULOGIN`, `SPECIAL_*_TARGET`, and `bus_service_manager_reload()` in surrounding systemd sources.

