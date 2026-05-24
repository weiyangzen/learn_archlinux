# Research: sources/graphics/wayland/egl/wayland-egl-symbols-check

Source group: `group-022259-d58cef4e110d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland/egl/meson.build`
- **Purpose:** Builds and installs `libwayland-egl`, exports pkg-config metadata, and wires ABI/symbol regression tests.
- **Important symbols/configuration:** `library('wayland-egl', ...)`, `install_headers(...)`, `pkgconfig.generate(...)`, `wayland_egl_dep`, `meson.override_dependency('wayland-egl', ...)`.
- **Dependencies:** Compiles `wayland-egl.c` plus `wayland_client_protocol_h`; pkg-config requires `wayland-client`; test path depends on `llvm-nm`/`nm` and `wayland-egl-symbols-check`.
- **Integration role:** Defines how consumers discover this library (`pkg-config` + Meson dependency override) and how CI catches ABI drift.
- **Risks:** `wayland-egl` pkg-config version is hardcoded (`18.1.0`) while library soname version uses `meson.project_version()`; backend ABI version is separately hardcoded to `3` and must stay in sync with header.
- **Study notes:** Symbol test is skipped for `default_library=static`; for `both`, it explicitly tests the shared artifact via `get_shared_lib()`.

### FILE: `sources/graphics/wayland/egl/wayland-egl-abi-check.c`
- **Purpose:** Runtime test binary that enforces backward-compatible layout/version evolution of `struct wl_egl_window`.
- **Important symbols/configuration:** Historical structs `wl_egl_window_v0..v3`, macros `CHECK_MEMBER`, `CHECK_RENAMED_MEMBER`, `CHECK_SIZE`, `CHECK_VERSION`, and “current” variants.
- **Dependencies:** Includes `wayland-egl-backend.h` for current struct/version; relies on C `offsetof`/`sizeof`.
- **Integration role:** Acts as ABI guardrail in test suite; any incompatible field offset/size/version change fails CI.
- **Risks:** Requires manual maintenance on intentional ABI evolution (add new vN struct + checks). Missing update yields false failures or, worse, incomplete coverage.
- **Study notes:** v2→v3 intentionally maps `surface -> version` and `private -> driver_private` at identical offsets/sizes, preserving compatibility while semantic names changed.

### FILE: `sources/graphics/wayland/egl/wayland-egl-backend.h`
- **Purpose:** Backend-facing ABI contract for `wl_egl_window` internals.
- **Important symbols/configuration:** `#define WL_EGL_WINDOW_VERSION 3`; struct fields (ordered ABI): `version`, geometry, attached size, `driver_private`, callbacks, `surface`.
- **Dependencies:** Forward-declares `struct wl_surface`; uses `<stdint.h>` for `intptr_t`.
- **Integration role:** Shared boundary between frontend API implementation and EGL backend/driver code that manipulates callbacks/private data.
- **Risks:** Field reorder/type changes are ABI breaks; comment explicitly requires sync with `wayland-egl-backend` pkg-config version in `meson.build`.
- **Study notes:** `version` is `const`, signaling backend must treat it as read-only metadata.

### FILE: `sources/graphics/wayland/egl/wayland-egl-core.h`
- **Purpose:** Core public API declarations for Wayland EGL window lifecycle and resize/attached-size operations.
- **Important symbols/configuration:** `WL_EGL_PLATFORM 1`; functions `wl_egl_window_create/destroy/resize/get_attached_size`.
- **Dependencies:** Uses forward declarations for `wl_surface` and `wl_egl_window`.
- **Integration role:** API surface consumed by applications/toolkits creating EGL-native Wayland windows.
- **Risks:** Header only declares contract; behavior guarantees (validation, threading, error reporting) depend entirely on implementation.
- **Study notes:** No explicit visibility attributes here; export control is handled in implementation (`WL_EXPORT`).

### FILE: `sources/graphics/wayland/egl/wayland-egl-symbols-check`
- **Purpose:** Test script that validates exported shared-library symbols match the expected public ABI set.
- **Important symbols/configuration:** Env inputs `WAYLAND_EGL_LIB`, `NM`; required symbols list of four `wl_egl_window_*` functions.
- **Dependencies:** POSIX shell, `nm` (or `llvm-nm`), `awk`, `grep`.
- **Integration role:** Complements struct ABI checks by detecting accidental symbol additions/removals.
- **Risks:** Platform/toolchain differences in `nm` output format can affect robustness; script ignores underscore-prefixed symbols by design.
- **Study notes:** Fails both on removed ABI and unexpected new ABI, forcing explicit test updates for intentional API growth.

### FILE: `sources/graphics/wayland/egl/wayland-egl.c`
- **Purpose:** Implements the exported `wl_egl_window_*` API.
- **Important symbols/configuration:** `WL_EXPORT` functions; `WL_EGL_WINDOW_VERSION` assignment in `create`; callback hooks `resize_callback` and `destroy_window_callback`.
- **Dependencies:** Includes `wayland-egl.h`, `wayland-egl-backend.h`, `wayland-util.h`; libc `calloc/free`.
- **Integration role:** Frontend shim object that stores geometry/state and forwards lifecycle events to backend via callbacks/private pointer.
- **Risks:** Minimal defensive checks: no null-guard for `egl_window` in most functions; invalid width/height are silently ignored/NULL-returned; no synchronization guarantees.
- **Study notes:** `create` intentionally casts away `const` to initialize `version` once, preserving read-only semantics afterward.

### FILE: `sources/graphics/wayland/egl/wayland-egl.h`
- **Purpose:** Thin public umbrella header for users of Wayland EGL window API.
- **Important symbols/configuration:** Includes `<wayland-client.h>` and `"wayland-egl-core.h"`.
- **Dependencies:** Requires Wayland client headers.
- **Integration role:** Primary include point for consumers; centralizes required headers.
- **Risks:** Very small surface; compatibility risk mostly inherited from included core header/API.
- **Study notes:** No additional declarations here, so API expansion should happen in `wayland-egl-core.h`.

