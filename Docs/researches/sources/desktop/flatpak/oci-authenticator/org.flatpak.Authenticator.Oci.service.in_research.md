# Research: sources/desktop/flatpak/oci-authenticator/org.flatpak.Authenticator.Oci.service.in

Source group: `group-009674-77e5c93a2b2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/oci-authenticator/flatpak-oci-authenticator.c`

- **Purpose**
  - Implements a user-session D-Bus service `org.flatpak.Authenticator.Oci` that resolves OCI auth tokens for Flatpak refs.
  - Handles token acquisition via: provided auth, local auth config files, anonymous token attempt, then interactive basic-auth prompt fallback.

- **Important symbols / flow**
  - Global lifecycle: `authenticator`, `main_loop`, `name_owner_id`, `no_idle_exit`, `http_session`.
  - Idle shutdown: `IDLE_TIMEOUT_SECS` (10 min), `schedule_idle_callback()`, `idle_timeout_cb()`, `unref_skeleton_in_timeout()`.
  - Request handling: `handle_request_ref_tokens()` (core method; runs in thread due `G_DBUS_INTERFACE_SKELETON_FLAGS_HANDLE_METHOD_INVOCATIONS_IN_THREAD`).
  - Interactive auth handshake:
    - `run_basic_auth()` emits `BasicAuth`, waits on `BasicAuthData` condvar for `BasicAuthReply`/`Close`.
    - `handle_request_ref_tokens_basic_auth_reply()` and `handle_request_ref_tokens_close()` complete D-Bus calls and unblock waiter.
  - Peer cleanup/cancellation:
    - `active_auth` hash keyed by D-Bus unique name.
    - `NameOwnerChanged` signal -> `peer_died()` -> cancels pending auth waits.
  - Token acquisition:
    - `get_token_for_ref()` extracts `summary.xa.oci-repository` and calls `flatpak_oci_registry_get_token()`.
  - Auth config lookup:
    - `lookup_auth_from_config()` checks Flatpak, containers, and Docker-style JSON auth files.
    - `lookup_auth_from_config_path()` parses `auths[registry]["auth"]` (base64 `user:pass` blob).
    - `canonicalize_registry_uri()` provides host-only fallback lookup key.

- **Dependencies**
  - GLib/GIO (main loop, D-Bus, threading primitives, variants, logging).
  - JSON-GLib for auth file parsing.
  - Flatpak internals/private headers (`flatpak-oci-registry`, auth helpers, HTTP session, generated D-Bus types).

- **Integration role**
  - Acts as auth broker between Flatpak client operations and OCI registries.
  - Exposes request object path per call (`flatpak_auth_create_request_path`) and sends async-style response via `FlatpakAuthenticatorRequest`.
  - Intended to be activated by D-Bus / systemd user service.

- **Risks / noteworthy issues**
  - **Credential leakage risk:** `g_info ("... %s %s", arg_user, arg_password)` logs plaintext password.
  - `http_session` is created but not used in this file (possible leftover/global side-effect dependency).
  - `remove_auth_for_peer()` keeps hash entries even when list becomes `NULL` (not functionally wrong, but stale-key accumulation risk).
  - `canonicalize_registry_uri()` is simplistic string parsing; unusual URI forms may not match auth keys as expected.
  - Multiple early returns emit response errors/cancel; correctness depends on request object lifetime/export cleanup handled by object finalization.

- **Study notes**
  - This is a mixed sync/async design: D-Bus handler thread blocks on condvar, while UI/client replies come via D-Bus signals/methods.
  - Error strategy is deliberate: if anonymous attempt fails for non-auth reasons, abort early to avoid bad UX retries.
  - Good file to trace with generated `flatpak-dbus-generated.h` interfaces for exact method/signal contracts.

---

### FILE: `sources/desktop/flatpak/oci-authenticator/flatpak-oci-authenticator.service.in`

- **Purpose**
  - Systemd user unit template for D-Bus-activated authenticator daemon.

- **Important configuration**
  - `BusName=org.flatpak.Authenticator.Oci`
  - `ExecStart=@libexecdir@/flatpak-oci-authenticator`
  - `Type=dbus` (service readiness tied to bus name ownership).

- **Dependencies / integration**
  - Depends on installed binary path substitution from Meson (`@libexecdir@`).
  - Linked to D-Bus service file via `SystemdService=` in companion `.service` file.

- **Risks / notes**
  - Misconfigured `libexecdir` or user systemd unit path would break activation.
  - Minimal unit (no restart policy/environment overrides), so behavior relies on daemon self-management (idle exit logic in C code).

---

### FILE: `sources/desktop/flatpak/oci-authenticator/meson.build`

- **Purpose**
  - Build/install wiring for authenticator executable and service activation files.

- **Important symbols/config**
  - Builds executable `flatpak-oci-authenticator` from `flatpak-oci-authenticator.c`.
  - Dependencies: `base_deps`, `json_glib_dep`, `libflatpak_common_base_dep`, `libflatpak_common_dep`, `libglnx_dep`, `libostree_dep`.
  - Installs binary to `get_option('libexecdir')`.
  - Configures and installs:
    - `flatpak-oci-authenticator.service` -> `systemduserunitdir`
    - `org.flatpak.Authenticator.Oci.service` -> `dbus_service_dir`

- **Integration role**
  - Bridges source to runtime activation artifacts (systemd + D-Bus).
  - Uses shared `service_conf_data` substitution values.

- **Risks / notes**
  - Runtime activation depends on consistency across install dirs/options (`libexecdir`, `systemduserunitdir`, `dbus_service_dir`).
  - If `service_conf_data` misses expected keys, generated service files may be invalid.

---

### FILE: `sources/desktop/flatpak/oci-authenticator/org.flatpak.Authenticator.Oci.service.in`

- **Purpose**
  - D-Bus service activation file for `org.flatpak.Authenticator.Oci`.

- **Important configuration**
  - `Name=org.flatpak.Authenticator.Oci`
  - `Exec=@libexecdir@/flatpak-oci-authenticator`
  - `SystemdService=flatpak-oci-authenticator.service` (delegates activation/lifecycle to systemd user unit where supported).

- **Dependencies / integration**
  - Complements the systemd user unit; D-Bus activation and systemd activation paths are explicitly linked.
  - Requires correct substitution of `@libexecdir@`.

- **Risks / notes**
  - If systemd user instance is unavailable/misconfigured, activation semantics may differ by environment.
  - Keeping `Name` aligned with C code’s owned bus name is critical (`g_bus_own_name(... "org.flatpak.Authenticator.Oci" ...)`).

