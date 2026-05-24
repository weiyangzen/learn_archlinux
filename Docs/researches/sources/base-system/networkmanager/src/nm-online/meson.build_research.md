# Research: sources/base-system/networkmanager/src/nm-online/meson.build

Source group: `group-004146-5065688197bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-online/README.md`

**Purpose**
- Describes `nm-online` as a small client that blocks until NetworkManager finishes interface configuration.
- Clarifies target audience: mainly system/service integration, not interactive end-user use.

**Important symbols/configuration**
- Mentions `NetworkManager-wait-online.service` as the primary consumer.
- Points to authoritative behavior docs (`man 1 nm-online`) and service definition (`systemctl cat ...`).

**Dependencies**
- Conceptually depends on a running NetworkManager daemon and systemd service orchestration.

**Integration role**
- Acts as readiness gate in boot/service sequencing through `NetworkManager-wait-online.service`.

**Risks**
- Readme is intentionally minimal; operational details (timeouts, exit semantics) are elsewhere, so misuse is possible without man page/service unit review.

**Study notes**
- Treat this file as orientation only; behavior should be validated against `nm-online.c` and the man page.

---

## FILE: `sources/base-system/networkmanager/src/nm-online/meson.build`

**Purpose**
- Defines build/install rule for the `nm-online` executable.

**Important symbols/configuration**
- `executable('nm-online', 'nm-online.c', ...)` is the sole target declaration here.
- `install: true` ensures binary is installed.
- Uses linker script flags via `link_args: ldflags_linker_script_binary` and `link_depends: linker_script_binary`.

**Dependencies**
- Direct deps: `libnm_dep`, `glib_dep`.
- Extra link targets: `libnm_client_aux_extern`, `libnm_log_null`, `libnm_glib_aux`, `libnm_std_aux`, `libc_siphash`.

**Integration role**
- Places `nm-online` into the NetworkManager build graph with internal helper libs and shared linker policy.

**Risks**
- Tight coupling to internal auxiliary libs and linker-script variables means build portability depends on the wider NetworkManager Meson environment.
- Misconfigured linker script variables would break binary link stage.

**Study notes**
- For porting or isolated builds, resolve where these internal libs/variables are declared in parent Meson files.

---

## FILE: `sources/base-system/networkmanager/src/nm-online/nm-online.c`

**Purpose**
- Implements CLI utility that waits until:
  - NetworkManager startup is complete (`--wait-for-startup`), or
  - Network connectivity reaches connected states.
- Exit contract:
  - `0` success/online,
  - `1` offline/timeout,
  - `2` error,
  - plus internal bug-style codes `42`, `43`.

**Important symbols/configuration**
- `OnlineData`: runtime state container (main loop, NM client, timers, flags, timestamps, return code).
- Key flags/options:
  - `--quiet/-q`
  - `--wait-for-startup/-s`
  - `--timeout/-t` (validated 0..2073600 seconds)
  - `--exit/-x` (fail fast if NM not running/connecting)
- Environment override: `NM_ONLINE_TIMEOUT` (default 30s if unset/invalid parse fallback path).
- Progress behavior:
  - `PROGRESS_STEPS = 15`
  - time-synchronized updates in `handle_timeout()` unless quiet.
- State checks:
  - `quit_if_connected()` decides completion from `nm_client_get_state()`, `nm_client_get_nm_running()`, `nm_client_get_startup()`.

**Dependencies**
- GLib/GIO event model (`GMainLoop`, `GOptionContext`, `GAsyncInitable`, timers, signals, cancellables).
- libnm client APIs (`NMClient`, `nmc_client_new_async`, NM state enums, helper macros/utilities).
- gettext i18n (`_()`, `N_()`, textdomain setup).

**Integration role**
- Asynchronous NM client init with callback (`got_client`) + signal-driven state monitoring (`notify`) + timeout loop.
- Designed for scripting/systemd readiness checks rather than interactive management.

**Risks**
- Dual timeout model:
  - Client creation has hard 30s timeout (`got_client_timeout`) independent from user `--timeout`; can return `42` even if user requested longer wait.
- `--timeout 0` forces quiet mode and near-immediate timeout semantics; easy to misinterpret as “no timeout”.
- `--exit` behavior can return offline when NM state is not `CONNECTING`, which may surprise consumers expecting longer grace.
- Uses all-property `notify` signal; potentially noisier than property-specific signal filtering (though acceptable for short-lived utility).

**Study notes**
- Core control flow to trace: `main()` -> async client creation -> `got_client()` -> `quit_if_connected()` / `notify` callbacks -> `handle_timeout()` -> `_return()`.
- For behavior verification, test matrix should include:
  - NM absent,
  - NM running but connecting,
  - startup-complete without global connectivity,
  - `--wait-for-startup` vs default mode,
  - boundary timeouts (`0`, `1`, large max).

