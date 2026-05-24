# Research: sources/graphics/wlroots/include/backend/session/session.h

Source group: `group-022284-05e40fe50428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/backend/session/session.h`

### Purpose
Declares the internal session-layer interface for wlroots backend session handling, centered on a `libseat`-backed `wlr_session`. It exposes lifecycle, device open/close, VT switching, and a KMS-gated device open helper.

### Important symbols / configuration
- `struct wlr_session *libseat_session_create(struct wl_display *disp);`
  - Creates a session bound to a Wayland display context.
- `void libseat_session_destroy(struct wlr_session *base);`
  - Destroys/tears down the session.
- `int libseat_session_open_device(struct wlr_session *base, const char *path);`
  - Opens a device path via session mediation; returns FD-like integer.
- `void libseat_session_close_device(struct wlr_session *base, int fd);`
  - Closes previously opened device FD through the same mediation layer.
- `bool libseat_change_vt(struct wlr_session *base, unsigned vt);`
  - Requests virtual terminal switch.
- `void session_init(struct wlr_session *session);`
  - Shared/common session initialization hook.
- `struct wlr_device *session_open_if_kms(struct wlr_session *restrict session, const char *restrict path);`
  - Opens only if target is suitable for KMS use; returns `wlr_device*` abstraction.

### Dependencies
- Direct include: `<stdbool.h>`.
- Forward declarations: `struct wl_display`, `struct wlr_session` (and uses `struct wlr_device` in return type).
- Implies coupling to:
  - Wayland server objects (`wl_display`).
  - Session backend implementation (libseat).
  - DRM/KMS device handling logic via `session_open_if_kms`.

### Integration role
- Serves as backend-internal contract between compositor/backend startup code and the session implementation.
- Likely used during backend initialization to:
  1. create/init session,
  2. open privileged device nodes (DRM/input),
  3. handle VT transitions,
  4. cleanly close and destroy on shutdown.

### Risks / edge concerns
- FD ownership discipline is critical: mismatched open/close path can leak or double-close.
- VT switching can fail depending on permissions/session state; callers must handle `false`.
- `session_open_if_kms` implies capability filtering; incorrect assumptions by callers can cause null deref or missing-device behavior.
- Interface is backend-specific (`libseat_*`) while still exposing generic `wlr_session*`; misuse across different session backends is possible if not guarded in higher layers.

### Study notes
- Follow-up reading targets:
  - Implementation file for these declarations (likely `session.c`/libseat backend source).
  - Definition of `struct wlr_session` and `struct wlr_device` to confirm ownership/lifetime rules.
  - Call sites of `session_open_if_kms` to understand fallback behavior when non-KMS devices are passed.

