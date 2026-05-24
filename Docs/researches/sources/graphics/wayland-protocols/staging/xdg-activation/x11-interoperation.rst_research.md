# Research: sources/graphics/wayland-protocols/staging/xdg-activation/x11-interoperation.rst

Source group: `group-022213-21d098670176`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/staging/xdg-activation/README`
- **Purpose:** Minimal module header for the `xdg-activation` staging protocol directory.
- **Important symbols/config:** No protocol symbols; only maintainer metadata (`Aleix Pol Gonzalez`).
- **Dependencies:** None expressed in this file.
- **Integration role:** Acts as ownership/signpost metadata for the staging protocol subtree.
- **Risks:** Very low technical content; cannot rely on this file for behavior/spec details.
- **Study notes:** Use this as a pointer only; real semantics are in `xdg-activation-v1.xml` and interop notes.

## `sources/graphics/wayland-protocols/staging/xdg-activation/x11-interoperation.rst`
- **Purpose:** Non-normative guidance for bridging Wayland activation tokens with legacy X11 startup notification.
- **Important symbols/config:** `DESKTOP_STARTUP_ID`, startup-notification `new`/`remove` messages, optional `_TIME[timestamp]` suffix expectations.
- **Dependencies:** X11 startup-notification protocol/library behavior; compositor-side token pool logic.
- **Integration role:** Defines two mixed-stack flows:
  - Wayland launcher -> X11 app (token exported via env var, consumed via startup-notification remove).
  - X11 launcher -> Wayland app (ID announced via startup-notification new, reused by Wayland activate request).
- **Risks:** Interop fragility across implementations, especially timestamp suffix handling; fallback env-var handling is required for legacy compatibility.
- **Study notes:** Treat as operational compatibility guidance, not normative wire protocol requirements.

## `sources/graphics/wayland-protocols/staging/xdg-activation/xdg-activation-v1.xml`
- **Purpose:** Normative Wayland protocol spec for requesting/authorizing surface activation across clients.
- **Important symbols/config:**
  - Global interface: `xdg_activation_v1` (version `1`).
  - Requests: `get_activation_token`, `activate`, `destroy`.
  - Token object: `xdg_activation_token_v1` with `set_serial`, `set_app_id`, `set_surface`, `commit`, `done`, `destroy`.
  - Error enum: `already_used`.
  - External transfer channels documented: `XDG_ACTIVATION_TOKEN` env var, D-Bus `org.freedesktop.Application` `platform_data["activation-token"]`.
- **Dependencies:** Core Wayland objects `wl_surface`, `wl_seat`; compositor policy engine for focus/activation decisions.
- **Integration role:** Enables launcher/launchee handoff:
  1. Launcher requests token and optionally attaches provenance (`serial`, `seat`, `app_id`, requesting surface).
  2. Token passed out-of-band to target client.
  3. Target calls `activate(token, surface)`.
  4. Compositor validates token and applies focus-stealing prevention policy.
- **Risks:** Token validity is opaque to clients (no explicit success/failure callback on `activate`); token leakage via environment propagation; missing/old serial or missing requesting surface may cause compositor denial; unknown/invalid tokens may be ignored silently.
- **Study notes:** Protocol is marked **testing/staging**; expect compatible evolution with version bumps and possible major-version replacement for incompatible changes.

