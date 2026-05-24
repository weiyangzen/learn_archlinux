# Research: sources/gaming/gamemode/data/io.github.feralinteractive.gamemode.metainfo.xml

Source group: `group-017841-75ea935a0590`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/gamemode/data/gamemode-simulate-game.1.in`
- **Purpose:** Man page for `gamemode-simulate-game`, a CI/testing helper that starts GameMode, sleeps 10 seconds, then stops it.
- **Important symbols/config:** Uses Meson substitution token `@GAMEMODE_VERSION@`; documents exit contract (`0` success, `1` error).
- **Dependencies:** Runtime expectation of D-Bus/session bus; explicitly suggests `dbus-run-session -- gamemode-simulate-game`.
- **Integration role:** User/operator documentation for example tooling; installed only when examples are enabled (via build logic elsewhere).
- **Risks:** CI users may misread stderr output as failure even when exit code is `0`; requires D-Bus setup in headless/test environments.
- **Study notes:** Useful as the canonical behavior spec for smoke-testing GameMode request lifecycle.

### `sources/gaming/gamemode/data/gamemoded.8.in`
- **Purpose:** Primary man page for `gamemoded` daemon and CLI options.
- **Important symbols/config:** `@GAMEMODE_VERSION@`, `@SYSCONFDIR@`, `@GAMEMODE_EXAMPLE_CONFIG@`; options include request/status/test/daemonize/syslog/version.
- **Dependencies:** Documents split architecture (`gamemoded`, `libgamemode`, `libgamemodeauto`, `gamemode_client.h`) and systemd-backed messaging.
- **Integration role:** Central operator/developer reference for daemon usage plus config search/merge order.
- **Risks:** Config precedence (`@SYSCONFDIR@` → `/etc` → XDG/home → `$PWD`) can create hard-to-debug overrides; typo “Atlernatively” is minor doc quality issue.
- **Study notes:** Contains the clearest API usage snippet (`gamemode_request_start/end`) and clarifies that explicit end request is optional.

### `sources/gaming/gamemode/data/gamemodelist`
- **Purpose:** Shell utility to find running user processes that loaded `libgamemodeauto.so.0`.
- **Important symbols/config:** Hard requirement on `$USER`; regex match on `/libgamemodeauto\.so\.0/`; outputs `ps -o pid,ppid,user,ni,psr,comm`.
- **Dependencies:** Linux `/proc`, `find`, `awk`, `xargs`, `ps`; scoped to files owned by current user.
- **Integration role:** Troubleshooting helper installed into `bindir`; complements `gamemoded`/`gamemoderun` diagnostics.
- **Risks:** Only detects LD_PRELOAD/auto-loader path, not other activation paths; breaks in unusual envs where `$USER` unset; possible empty-input edge behavior through chained `xargs`.
- **Study notes:** Efficiently avoids per-PID loops by batching `find -exec awk ... {} +` and exits early per file with `nextfile`.

### `sources/gaming/gamemode/data/gamemodelist.1.in`
- **Purpose:** Man page for `gamemodelist` behavior, output columns, and limitations.
- **Important symbols/config:** `@GAMEMODE_VERSION@`; output schema docs for `PID/PPID/USER/NI/PSR/COMMAND`.
- **Dependencies:** References `ps(1)`, `nice(1)`, `taskset(1)`.
- **Integration role:** User-facing documentation matching the script’s process-table output and detection scope.
- **Risks:** `SEE ALSO` lists `gamemodrun (1)` (likely typo for `gamemoderun`), which may reduce discoverability.
- **Study notes:** Explicitly states detection is limited to `libgamemodeauto.so` usage, preventing false expectations.

### `sources/gaming/gamemode/data/gamemoderun`
- **Purpose:** Minimal launcher wrapper to preload `libgamemodeauto.so.0` into target process.
- **Important symbols/config:** `GAMEMODEAUTO_NAME="libgamemodeauto.so.0"`; prepends to `LD_PRELOAD`; optional wrapper via `$GAMEMODERUNEXEC`.
- **Dependencies:** Dynamic loader behavior (`LD_PRELOAD`), POSIX shell, `env`, target executable arguments.
- **Integration role:** Main user entrypoint for enabling GameMode without code changes.
- **Risks:** Preload ordering/interactions with existing `LD_PRELOAD` libs can cause compatibility issues; wrapper command trust/sanitization is left to caller.
- **Study notes:** `exec env ... "$@"` preserves process replacement semantics and argument passthrough cleanly.

### `sources/gaming/gamemode/data/gamemoderun.1.in`
- **Purpose:** Man page for using `gamemoderun` via direct launch or Steam launch options.
- **Important symbols/config:** `@GAMEMODE_VERSION@`; documents `GAMEMODERUNEXEC` env var behavior.
- **Dependencies:** References runtime presence of `libgamemodeauto.so.0` and `gamemoded`.
- **Integration role:** Operational docs bridging daemon architecture and practical command usage.
- **Risks:** Manual preload example uses escaped `$LIB` path form that may confuse less experienced users; behavior depends on daemon availability.
- **Study notes:** Clarifies key detail: wrapper command itself is not gamemoded, only the game process is intended target.

### `sources/gaming/gamemode/data/io.github.feralinteractive.gamemode.metainfo.xml`
- **Purpose:** AppStream metadata for distribution centers/software stores.
- **Important symbols/config:** Component ID `io.github.feralinteractive.gamemode`, licenses (`FSFAP`, `BSD-3-Clause`), categories (`Utility`, `Game`), homepage URL.
- **Dependencies:** AppStream tooling/consumers; validated by `appstreamcli` during build when available.
- **Integration role:** Packaging/discoverability metadata, not runtime logic.
- **Risks:** Metadata drift if listed feature set diverges from actual build/runtime capabilities.
- **Study notes:** Feature list provides high-level capability map (CPU governor, niceness, GPU modes, scripts, etc.) useful for orientation.

### `sources/gaming/gamemode/data/meson.build`
- **Purpose:** Build/install orchestration for data assets: service files, policies, scripts, manpages, metainfo.
- **Important symbols/config:** `configuration_data()` keys (`BINDIR`, `LIBEXECDIR`, `SYSCONFDIR`, `GAMEMODE_VERSION`, `GAMEMODE_PRIVILEGED_GROUP`, `GAMEMODE_EXAMPLE_CONFIG`); conditionals on `sd_bus_provider`, `with_systemd_unit`, `with_systemd_group`, `with_pam_renicing`, `with_examples`, `default_library`.
- **Dependencies:** Meson APIs (`configure_file`, `install_data`, `install_man`, `find_program`, `test`, `run_command`), optional `appstreamcli`.
- **Integration role:** Central glue connecting templates (`*.in`) to installed artifacts and feature flags; determines what docs/helpers are shipped.
- **Risks:** Static-library builds skip `gamemoderun` (warn-only), which may surprise downstream users; conditional installs can create packaging variance across distros.
- **Study notes:** Pulls full example INI into man page via `@GAMEMODE_EXAMPLE_CONFIG@`, making docs build-sensitive to source config content.

