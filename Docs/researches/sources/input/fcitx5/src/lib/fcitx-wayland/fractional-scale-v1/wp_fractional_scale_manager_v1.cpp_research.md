# Research: sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/wp_fractional_scale_manager_v1.cpp

Source group: `group-022583-ea6b7d34eed2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/CMakeLists.txt`
- **Purpose:** Builds a static Wayland client-side wrapper library for `fractional_scale_v1`.
- **Important symbols/configuration:**  
  - `ecm_add_wayland_client_protocol(...)` generates protocol client sources from `fractional-scale-v1.xml`.  
  - `FCITX_WAYLAND_FRACTIONAL_SCALE_PROTOCOL_SRCS` includes handwritten wrappers: `wp_fractional_scale_manager_v1.cpp`, `wp_fractional_scale_v1.cpp`.  
  - Target: `Fcitx5WaylandFractionalScale` (STATIC, `POSITION_INDEPENDENT_CODE ON`).  
  - Public alias: `Fcitx5::Wayland::FractionalScale`.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, plus generated protocol headers/sources.
- **Integration role:** Exposes this protocol as a reusable internal component in fcitx5 Wayland stack.
- **Risks:** Static + PUBLIC include dirs can propagate generated/header path assumptions to dependents; build breaks if protocol generation step/tooling changes.
- **Study notes:** Verify where `Fcitx5::Wayland::FractionalScale` is linked and whether shared builds rely on PIC from this target.

## FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/fractional-scale-v1.xml`
- **Purpose:** Upstream Wayland protocol spec for compositor-suggested fractional scaling.
- **Important symbols/configuration:**  
  - Protocol: `fractional_scale_v1`.  
  - Interfaces: `wp_fractional_scale_manager_v1` and `wp_fractional_scale_v1` (version `1`).  
  - Manager request `get_fractional_scale(surface)`; error enum `fractional_scale_exists`.  
  - Surface event `preferred_scale(scale)` where scale uses denominator `120`.
- **Dependencies:** Requires `wl_surface`; intended use with `wp_viewport` and buffer-scale behavior described in protocol text.
- **Integration role:** Source of generated C client bindings used by wrapper classes.
- **Risks:** Misinterpreting scale units (120-based fixed fraction) can cause incorrect rendering size; undefined subsurface rounding behavior may cause compositor variance.
- **Study notes:** Track how consumers convert `scale/120` and apply viewport+buffer sizing rules.

## FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/wp_fractional_scale_manager_v1.cpp`
- **Purpose:** Implements RAII wrapper behavior for manager object and object creation API.
- **Important symbols/configuration:**  
  - Constructor caches runtime protocol version and sets Wayland user data to `this`.  
  - `destructor(...)` calls `wp_fractional_scale_manager_v1_destroy` for version `>=1`.  
  - `getFractionalScale(WlSurface*)` returns heap-allocated `WpFractionalScaleV1*` created from Wayland `get_fractional_scale`.
- **Dependencies:** Generated protocol C API, `WlSurface`, `WpFractionalScaleV1`.
- **Integration role:** Entry point for obtaining per-surface fractional scale interface.
- **Risks:** Returns raw pointer from `new`; caller ownership/lifetime discipline is required (possible leak risk if not wrapped higher up).
- **Study notes:** Follow call sites to confirm ownership model (likely wrapped/stored elsewhere in fcitx Wayland abstractions).

## FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/wp_fractional_scale_manager_v1.h`
- **Purpose:** Declares manager wrapper type and conversion helpers.
- **Important symbols/configuration:**  
  - `interface`, `wlInterface`, and compile-time `version = 1` constants.  
  - `UniqueCPtr<wp_fractional_scale_manager_v1, &destructor>` owns native handle.  
  - Move operations deleted; object is non-movable.  
  - `actualVersion()`, `userData`, `setUserData`, `getFractionalScale(...)`.
- **Dependencies:** Wayland C headers, fcitx `misc.h` (`UniqueCPtr`), generated protocol header.
- **Integration role:** Type-safe bridge between fcitx C++ code and Wayland manager object.
- **Risks:** `userData_` is independent of Wayland `user_data` after constructor initialization; dual user-data channels may confuse maintainers if used inconsistently.
- **Study notes:** Confirm whether `userData_` is used by higher-level wrappers or is mostly legacy pattern.

## FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/wp_fractional_scale_v1.cpp`
- **Purpose:** Implements event listener hookup and destruction for per-surface fractional scale object.
- **Important symbols/configuration:**  
  - Static listener handles `preferred_scale`.  
  - Callback asserts wrapper/native pointer identity and emits `preferredScale()` signal with raw `uint32_t scale`.  
  - Constructor sets Wayland user data and registers listener.
- **Dependencies:** Generated protocol C API, `assert`, fcitx signal mechanism (declared in header).
- **Integration role:** Receives compositor scale hints and forwards them into fcitx signal/slot flow.
- **Risks:** `assert(*obj == wldata)` is debug-only safety; release builds won’t enforce it. No range validation on incoming `scale` (assumes compositor correctness).
- **Study notes:** Inspect consumers of `preferredScale` signal to see conversion, clamping, and repaint/update logic.

## FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/fractional-scale-v1/wp_fractional_scale_v1.h`
- **Purpose:** Declares per-surface fractional scale wrapper and signal interface.
- **Important symbols/configuration:**  
  - Constants `interface`, `wlInterface`, `version=1`; `wlType` alias.  
  - `preferredScaleSignal_` typed as `Signal<void(uint32_t)>`.  
  - RAII native handle via `UniqueCPtr<wp_fractional_scale_v1, &destructor>`.  
  - `preferredScale()` exposes signal for subscription.
- **Dependencies:** Wayland headers, fcitx `misc.h`, fcitx `signals.h`, generated protocol header.
- **Integration role:** Encapsulates protocol object lifetime and publishes compositor scale events to higher-level code.
- **Risks:** Non-movable wrapper may constrain container/storage patterns; raw scale integer semantics (120 denominator) are not encoded in type system.
- **Study notes:** Consider whether a helper API returning normalized float/rational would reduce repeated conversion errors in callers.

