# Research: sources/desktop/flatpak/common/flatpak-run-pulseaudio-private.h

Source group: `group-009660-9196c9793533`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/common/flatpak-repo-utils.c`

- **Purpose**
  - Core repo utility layer for Flatpak over OSTree: repo metadata mutation, summary/index generation, digested-summary cache and diffs, ref lookup helpers, `.flatpakrepo/.flatpakref` parsing, appstream branch generation, bundle loading/import, and mutable-tree helpers.

- **Important symbols/config**
  - Metadata setters: `flatpak_repo_set_*` (title/comment/description/icon/homepage/default-branch/redirect/authenticator keys/etc.).
  - Summary pipeline: `generate_summary()`, `generate_summary_index()`, `flatpak_repo_update()`.
  - Digested summaries: `flatpak_repo_save_digested_summary()`, `flatpak_repo_load_digested_summary()`, delta/history helpers.
  - Diff format: `flatpak_summary_generate_diff()`, `flatpak_summary_apply_diff()`, `DiffOpKind`.
  - Commit cache: `CommitData`, `populate_commit_data_cache()`, `read_commit_data()`.
  - Appstream generation: `_flatpak_repo_generate_appstream()`, `flatpak_repo_generate_appstream()`.
  - Bundle path: `flatpak_bundle_load()`, `flatpak_pull_from_bundle()`.
  - Config keys used heavily in `[flatpak]`: `title`, `comment`, `description`, `icon`, `homepage`, `redirect-url`, `default-branch`, `gpg-keys`, `authenticator-*`, `deploy-collection-id`, `deploy-sideload-collection-id`, `summary-history-length`.

- **Dependencies**
  - OSTree APIs (`OstreeRepo`, commits/summaries/static deltas/signatures).
  - GLib/GIO (`GVariant`, `GKeyFile`, `GFile`, streams, hash tables).
  - Flatpak private variant/xml utilities (`var_*`, `flatpak_xml_*`, metadata constants).
  - libglnx helpers for robust fd/filesystem operations.

- **Integration role**
  - This file is the bridge between repo on-disk objects and higher-level Flatpak client/server behavior (remote metadata exposure, signature compatibility, appstream publication, bundle ingestion).

- **Risks**
  - `flatpak_repo_get_summary_history_length()` reads `"sumary-history-length"` (typo), while setter writes `"summary-history-length"`: history-length config may silently never apply.
  - Multiple “best-effort” fallbacks can mask partial failures (cache fallback, missing old digests, optional metadata reads).
  - Recursive/complex diff and digest GC logic is correctness-sensitive; malformed data paths mostly fail closed, but complexity is high.
  - Security-critical parsing paths (`flatpak_parse_repofile`, bundle metadata consistency) are strict but still rely on many optional fields and legacy compatibility branches.

- **Study notes**
  - Read in slices: (1) metadata setters, (2) summary generation/update, (3) appstream generation, (4) bundle import.
  - Track endian conversions (`GUINT*_TO/FROM_BE/LE`) carefully; summary formats are binary/stable and mixed-endian.
  - The compatibility strategy (old summary + indexed summaries + signatures) is central to understanding Flatpak repo evolution.

---

## `sources/desktop/flatpak/common/flatpak-run-cups-private.h`

- **Purpose**
  - Private declaration for CUPS socket setup in sandbox runs.

- **Important symbols/config**
  - `flatpak_run_add_cups_args(FlatpakBwrap *bwrap)`.

- **Dependencies**
  - `FlatpakBwrap` and shared private Flatpak types.

- **Integration role**
  - Included by run/socket orchestration code when `FLATPAK_CONTEXT_SOCKET_CUPS` is enabled.

- **Risks / study notes**
  - Minimal header; behavior/risk lives in `.c`.

---

## `sources/desktop/flatpak/common/flatpak-run-cups.c`

- **Purpose**
  - Detect local CUPS server socket and expose it read-only inside sandbox at `/var/run/cups/cups.sock`.

- **Important symbols/config**
  - `flatpak_run_get_cups_server_name()` resolution order:
    1. `CUPS_SERVER`
    2. `~/.cups/client.conf` (`ServerName`)
    3. `/etc/cups/client.conf`
    4. fallback `/var/run/cups/cups.sock`
  - `flatpak_run_cups_check_server_is_socket()` only accepts local socket-style values.

- **Dependencies**
  - GLib file/stream parsing and `flatpak_bwrap_add_args()`.

- **Integration role**
  - Called from socket environment setup when cups permission is requested.

- **Risks**
  - Network CUPS servers are intentionally ignored (feature gap by design).
  - Simple config parsing (`split by first space`) may miss unusual formatting.

- **Study notes**
  - Good example of conservative policy: only local sockets are admitted to sandbox wiring.

---

## `sources/desktop/flatpak/common/flatpak-run-dbus-private.h`

- **Purpose**
  - Private API for session/system/a11y D-Bus exposure and dbus-proxy startup.

- **Important symbols/config**
  - `flatpak_run_add_session_dbus_args()`
  - `flatpak_run_add_system_dbus_args()`
  - `flatpak_run_add_a11y_dbus_args()`
  - `flatpak_run_maybe_start_dbus_proxy()`

- **Dependencies**
  - `FlatpakBwrap`, `FlatpakContext`, run flags/socket enums.

- **Integration role**
  - Contract used by run-path orchestration to build bus access model.

- **Risks / study notes**
  - Header is API map; behavior complexity is in `.c`.

---

## `sources/desktop/flatpak/common/flatpak-run-dbus.c`

- **Purpose**
  - Implements D-Bus access model: direct bind for unrestricted cases, otherwise dynamic `xdg-dbus-proxy` setup with filtered rules and synchronized startup.

- **Important symbols/config**
  - Wrapper launcher: `add_bwrap_wrapper()` + `flatpak_run_maybe_start_dbus_proxy()`.
  - Address parsing: `extract_unix_path_from_dbus_address()`.
  - Socket staging: `create_proxy_socket(".dbus-proxy/...")`.
  - Session/system/a11y configuration with per-bus flags (`NO_*_BUS_PROXY`, `LOG_*_BUS`, sandbox mode).

- **Dependencies**
  - GLib spawning/DBus APIs, libglnx fd iteration, bubblewrap helpers, `flatpak_context_add_bus_filters()`.

- **Integration role**
  - Security boundary component for IPC: policy rules are encoded into proxy args before app starts.

- **Risks**
  - If proxy startup/sync fails, app launch should fail; sync-pipe correctness is critical.
  - Session bus fallback from runtime-dir `bus` uses ownership/socket checks; if environment is odd, access can be denied.
  - Root directory mirroring in wrapper is careful about AUTOFS but still operationally sensitive across unusual filesystems.

- **Study notes**
  - Distinguish three data paths: unrestricted direct bind, filtered proxy path, and no-access path.
  - A11y path has explicit allowlist calls/broadcasts and extra rule for nested sandbox embedding.

---

## `sources/desktop/flatpak/common/flatpak-run-private.h`

- **Purpose**
  - Central private run API: app launch orchestration, argv/environment setup, permissions computation, extension/env integration.

- **Important symbols/config**
  - Main entry: `flatpak_run_app(...)`.
  - Setup stages: `flatpak_run_setup_base_argv()`, `flatpak_run_add_environment_args()`, `flatpak_run_add_app_info_args()`.
  - Permission derivation: `flatpak_app_compute_permissions()`, `flatpak_run_compute_allowed_*()`.
  - Constants for deploy fd semantics: `FLATPAK_RUN_APP_DEPLOY_*`, `FLATPAK_RUN_APP_DEPLOY_USR_ORIGINAL`.

- **Dependencies**
  - Broad private Flatpak modules (`context`, `metadata`, `exports`, `ref-utils`, `bwrap`, utilities).

- **Integration role**
  - Defines run-time pipeline interfaces that other run-* modules plug into.

- **Risks / study notes**
  - Dense orchestration surface; changes here ripple across launch security and compatibility.
  - Use as top-level navigation map before diving into per-subsystem `.c` files.

---

## `sources/desktop/flatpak/common/flatpak-run-pulseaudio-private.h`

- **Purpose**
  - Private declaration for PulseAudio/ALSA socket/device setup during sandbox launch.

- **Important symbols/config**
  - `flatpak_run_add_pulseaudio_args(FlatpakBwrap*, FlatpakContextShares)`.

- **Dependencies**
  - Bwrap plus context share flags.

- **Integration role**
  - Called from generic socket setup path.

- **Risks / study notes**
  - Header-only declaration; logic in `.c`.

---

## `sources/desktop/flatpak/common/flatpak-run-pulseaudio.c`

- **Purpose**
  - Resolves PulseAudio server/socket from env and config, maps local socket into sandbox, supports remote server passthrough, and adds ALSA device access.

- **Important symbols/config**
  - Discovery: `PULSE_SERVER`, `PULSE_CLIENTCONFIG`, user/system `pulse/client.conf`.
  - Parser: `flatpak_run_parse_pulse_server()` (supports unix/path, flags remote `tcp:`).
  - Runtime dir resolution: `PULSE_RUNTIME_PATH`, XDG runtime `pulse`, legacy `~/.pulse/<machine-id>-runtime`.
  - Sandbox env: sets `PULSE_SERVER=unix:/run/flatpak/pulse/native`, `PULSE_CLIENTCONFIG=/run/flatpak/pulse/config`.

- **Dependencies**
  - GLib I/O/parsing, `realpath()`, bwrap env/binds.

- **Integration role**
  - Handles audio IPC setup for `--socket=pulseaudio` equivalent behavior and implicitly ALSA compatibility.

- **Risks**
  - Recursive `.include` in config has no explicit cycle detection.
  - `realpath()` calls can return `NULL`; code mostly tolerates this but fallback path behavior depends on environment.
  - Remote server requires network share; otherwise only warning is logged (runtime failure likely).

- **Study notes**
  - Permission semantics intentionally couple PulseAudio socket and `/dev/snd` access for backward compatibility.

---

## `sources/desktop/flatpak/common/flatpak-run-sockets-private.h`

- **Purpose**
  - Private interface for generic socket exposure helpers.

- **Important symbols/config**
  - `flatpak_run_add_socket_args_environment(...)`
  - `flatpak_run_add_socket_args_late(...)`

- **Dependencies**
  - bwrap + share/socket flag enums + app identity inputs.

- **Integration role**
  - Declares two-phase socket setup contract used by run pipeline.

- **Risks / study notes**
  - Straightforward API surface.

---

## `sources/desktop/flatpak/common/flatpak-run-sockets.c`

- **Purpose**
  - Orchestrates “simple” socket/device bindings (Wayland/X11/SSH/Pulse/CUPS/PCSC/GPG agent) plus late network-gated extras (gssproxy/systemd-resolved/journal).

- **Important symbols/config**
  - Environment-phase: `flatpak_run_add_socket_args_environment()`.
  - Late-phase: `flatpak_run_add_socket_args_late()`.
  - Helpers: `flatpak_run_add_{gssproxy,resolved,journal,pcsc,gpg_agent,ssh}_args()`.

- **Dependencies**
  - Per-subsystem modules (`run-wayland`, `run-x11`, `run-pulseaudio`, `run-cups`) and bwrap utils.

- **Integration role**
  - Central dispatcher for socket permissions from `FlatpakContextSockets`/`FlatpakContextShares`.

- **Risks**
  - External command dependency in GPG-agent path (`gpgconf`) can fail silently to “no socket”.
  - Some binds are conditional on host filesystem state; behavior differs across distros/session managers.

- **Study notes**
  - Useful cross-cutting file to see how context flags map to concrete mounts/env rewrites.

---

## `sources/desktop/flatpak/common/flatpak-run-wayland-private.h`

- **Purpose**
  - Private API for Wayland socket detection and sandbox wiring.

- **Important symbols/config**
  - `flatpak_run_add_wayland_args(...)`
  - `flatpak_run_has_wayland()`

- **Dependencies**
  - bwrap + context-like app identity arguments.

- **Integration role**
  - Used by socket orchestrator and possibly capability probing paths.

- **Risks / study notes**
  - Behavior details in `.c`, especially security-context feature gating.

---

## `sources/desktop/flatpak/common/flatpak-run-wayland.c`

- **Purpose**
  - Exposes Wayland to sandbox via bind-mounted runtime socket; optionally integrates compositor security-context protocol for per-app/instance identification.

- **Important symbols/config**
  - Display/socket helpers: `get_wayland_display_name()`, `get_wayland_socket_path()`, `get_wayland_socket_fd()`.
  - Capability check: `flatpak_run_has_wayland()`.
  - Optional advanced path (`ENABLE_WAYLAND_SECURITY_CONTEXT`): `flatpak_run_create_wayland_security_context()`.

- **Dependencies**
  - GLib + POSIX socket/stat/fcntl; optional `wayland-client` + generated protocol header.

- **Integration role**
  - GUI path security boundary: sets/unsets `WAYLAND_DISPLAY` and `WAYLAND_SOCKET`, binds host socket into `/run/flatpak/...`.

- **Risks**
  - If security context is supported by compositor but setup fails, function fails closed (launch may lose Wayland access).
  - `WAYLAND_SOCKET` inheritance handling is subtle; mis-flagging can leak or break fd-based access.
  - Path normalization constraints (“wayland-*” safe name) are defensive but may alter unusual host setups.

- **Study notes**
  - This file is key for understanding modern Wayland sandbox identity and how Flatpak handles fd-based compositor handoff.

---

## `sources/desktop/flatpak/common/flatpak-run-x11-private.h`

- **Purpose**
  - Private API for X11 setup and DISPLAY parsing.

- **Important symbols/config**
  - `flatpak_run_add_x11_args(...)`
  - `flatpak_run_parse_x11_display(...)`

- **Dependencies**
  - bwrap + share flags; optional xauth behavior behind build flags.

- **Integration role**
  - Called by socket orchestrator when X11 permission is requested.

- **Risks / study notes**
  - Header is simple; parsing/auth complexity in implementation.

---

## `sources/desktop/flatpak/common/flatpak-run-x11.c`

- **Purpose**
  - Parses DISPLAY, binds X11 socket when possible, handles remote/abstract fallback expectations, and optionally propagates matching Xauthority cookies into sandbox.

- **Important symbols/config**
  - DISPLAY parser: `flatpak_run_parse_x11_display()` (local, IPv6 `[::1]:0`, remote host forms).
  - Xauth flow (`ENABLE_XAUTH`): `xauth_entry_should_propagate()`, `write_xauth()`.
  - Always overlays `/tmp/.X11-unix` with tmpfs for safety/consistency.

- **Dependencies**
  - GLib + POSIX; optional libX11 Xauth APIs.

- **Integration role**
  - Legacy GUI channel support, with policy tied to `--share=network` for non-filesystem socket cases.

- **Risks**
  - If local socket missing and no shared network, access likely breaks (warned).
  - Xauth propagation correctness depends on host cookie variants; includes OpenSUSE hostname workaround.
  - Remote DISPLAY handling trusts network sharing semantics; sandbox isolation changes behavior significantly.

- **Study notes**
  - Good file for studying backward-compatible hardening: conservative socket mount policy + conditional auth propagation.

