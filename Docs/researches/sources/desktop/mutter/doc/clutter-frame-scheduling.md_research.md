# Research: sources/desktop/mutter/doc/clutter-frame-scheduling.md

Source group: `group-011563-9b8e8fcc8e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/doc/building-and-running.md`
- **Purpose:** Developer runbook for building Mutter, running tests, launching nested/native sessions, and handling ref-test and remote-desktop workflows safely.
- **Important symbols/config:** `meson setup/compile/install`, `-Dtty_tests=true`, `meson test --suite mutter/tty`, `MESA_LOADER_DRIVER_OVERRIDE=swrast`, `MUTTER_REF_TEST_UPDATE`, `WAYLAND_DISPLAY`, `dbus-run-session`, `dbus-session.sh`, `GNOME_REMOTE_DESKTOP_TEST_RDP_*`.
- **Dependencies:** Meson/Ninja toolchain, Toolbx/Fedora `dnf builddep`, kernel `vkms`, `virtme-ng` + `qemu` for KVM tests, `gnome-remote-desktop`, optional `gnome-shell`.
- **Integration role:** Central operational doc linking build/test/runtime paths used by core development and CI-like local repro.
- **Risks:** Installing to `/usr` outside container can break host; weak RDP credentials expose system; tty/native runs can disrupt current session.
- **Study notes:** Learn this first for reproducible local setup; pair with debugging doc for failure triage.

## `sources/desktop/mutter/doc/clutter-frame-scheduling.md`
- **Purpose:** State-machine reference for `ClutterFrameClock` lifecycle and scheduling transitions.
- **Important symbols/config:** States `INIT`, `IDLE`, `SCHEDULED*`, `DISPATCHED_ONE`, `DISPATCHED_ONE_AND_SCHEDULED*`, `DISPATCHED_TWO`; triple-buffering entry/exit transitions.
- **Dependencies:** Conceptual dependency on Clutter render loop and presentation/abort paths.
- **Integration role:** Explains timing/concurrency behavior underlying frame dispatch and buffering.
- **Risks:** Misreading transition rules can cause wrong assumptions in latency/jank debugging.
- **Study notes:** Map each transition to concrete code paths when tracing frame pacing bugs.

## `sources/desktop/mutter/doc/clutter-rendering-model.md`
- **Purpose:** Describes Clutter’s 2D-optimized rendering in 3D space, projection math, and culling strategy.
- **Important symbols/config:** Camera fixed at `(0,0,0)` facing `-Z`; hardcoded FOV `60°`, `z-near=1.0`, computed `z-2d`/`z-far`; clip regions translated into multiple frusta.
- **Dependencies:** `ClutterStage`, actor scene graph, damage/clip region tracking.
- **Integration role:** Mental model for why redraw regions and visibility culling behave as observed.
- **Risks:** Hardcoded assumptions can surprise when changing projection/depth behavior.
- **Study notes:** Useful for rendering correctness/perf issues and understanding partial redraw behavior.

## `sources/desktop/mutter/doc/code-overview.md`
- **Purpose:** High-level architecture map of Mutter subsystems.
- **Important symbols/config:** Modules `Cogl`, `Clutter`, `Mtk`, `Mutter`; links to scheduling/rendering/KMS/constraints/focus docs.
- **Dependencies:** GNOME Shell built on Clutter/Mutter; Cogl/OpenGL pipeline.
- **Integration role:** Entry point for navigating code ownership and boundaries.
- **Risks:** “Relatively isolated” can hide real cross-module coupling during refactors.
- **Study notes:** Use as index; follow linked docs per bug domain.

## `sources/desktop/mutter/doc/coding-style.md`
- **Purpose:** Project C style guide (GNOME style + Mutter-specific rules).
- **Important symbols/config:** Prefer std C types (`stdint.h`) over GLib fundamental types (with explicit exceptions), function ordering rules, include ordering, naming patterns for overrides/interfaces/callbacks, trace span naming (`Namespace::Class::method()`).
- **Dependencies:** GLib/GObject conventions, Wayland conditional includes, Cogl tracing macros.
- **Integration role:** Defines review expectations and consistency constraints across codebase.
- **Risks:** Inconsistent application in legacy files; type-choice mismatches can cause churn.
- **Study notes:** Treat as authoritative for new code and opportunistic cleanup in touched code.

## `sources/desktop/mutter/doc/debugging.md`
- **Purpose:** Practical debugging playbook for native backend, tests, GL, and CI-failure reproduction.
- **Important symbols/config:** `G_DEBUG=fatal-warnings,fatal-criticals`, `MUTTER_DEBUG=...`, `META_DBUS_RUNNER_WRAPPER`, RenderDoc `LD_PRELOAD` placement, `gdb set exec-wrapper`, `apitrace trace --api=egl`.
- **Dependencies:** `gdb`, `screen`/ssh workflow, Meson test harness (`meta-dbus-runner.py`), RenderDoc/Apitrace tools.
- **Integration role:** Bridges runtime constraints (TTY takeover, dbus wrappers) with actionable debugger procedures.
- **Risks:** Native backend breakpoints can deadlock interaction; wrong `LD_PRELOAD` process placement silently fails capture.
- **Study notes:** Keep command templates handy; combine with build/run doc for environment setup.

## `sources/desktop/mutter/doc/git-conventions.md`
- **Purpose:** Commit message and metadata conventions for Mutter contributions.
- **Important symbols/config:** Topic-prefixed subjects (`compositor:`, `clutter/actor:`), mandatory issue/MR URL, `Closes:` semantics, `Fixes:` tag generation command/alias, no `Part-of:`.
- **Dependencies:** GNOME handbook commit-message policy.
- **Integration role:** Standardizes history quality and automated issue linkage.
- **Risks:** Missing required URL or malformed tags can break project workflow expectations.
- **Study notes:** Use the provided `git show`/alias snippet to avoid manual `Fixes:` errors.

## `sources/desktop/mutter/doc/monitor-configuration.md`
- **Purpose:** Documents `monitors.xml` storage, schema, and policy controls.
- **Important symbols/config:** Locations from `XDG_CONFIG_DIRS`/`XDG_CONFIG_HOME`; root `<monitors version="2">`; per-hardware `<configuration>`; optional `<policy>` with `<stores>` and `<dbus>` (`yes`/`no`).
- **Dependencies:** Mutter D-Bus configuration API used by Settings.
- **Integration role:** Defines persistence and policy override mechanism for monitor setups.
- **Risks:** Wrong policy can disable user config or D-Bus reconfiguration unexpectedly.
- **Study notes:** Key for enterprise/admin scenarios needing system-level precedence control.

## `sources/desktop/mutter/doc/multi-gpu.md`
- **Purpose:** Explains primary GPU selection and cross-GPU copy paths.
- **Important symbols/config:** udev tag `mutter-device-preferred-primary`, rule matching PCI `vendor/device`, debug force var `MUTTER_DEBUG_MULTI_GPU_FORCE_COPY_MODE` (`zero-copy`, `primary-gpu-gpu`, `primary-gpu-cpu`).
- **Dependencies:** udev, DRM/KMS device topology, journald logs from `gnome-shell`.
- **Integration role:** Operational guidance for hybrid/multi-GPU behavior tuning and diagnosis.
- **Risks:** Incorrect udev rule causes unexpected primary selection; forced copy modes may hide fallback behavior or regress performance.
- **Study notes:** Validate via journal logs after reboot; understand fallback order (secondary -> zero-copy -> primary).

## `sources/desktop/mutter/doc/mutter-constraints.txt`
- **Purpose:** Deep design rationale for window move/resize constraint engine.
- **Important symbols/config:** Priority-based constraint solving (`ConstraintPriority`), `ConstraintInfo` fields (`orig`, `current`, `resize_gravity`, `fixed_directions`, regions/xinerama caches), maximal/spanning rectangles, user-action vs app-action semantics.
- **Dependencies:** `constraints.c`, `boxes.[ch]`, `meta_window_move_resize_internal()`, workarea/strut/xinerama data.
- **Integration role:** Core behavior spec for onscreen enforcement, size hints, gravity handling, and conflict resolution.
- **Risks:** High complexity; subtle regressions when changing input sanitization, priority rules, or gravity/fixed-direction logic.
- **Study notes:** Read top comment in `constraints.c` first (explicitly required), then this file for edge-case intent.

## `sources/desktop/mutter/doc/mutter-focus.txt`
- **Purpose:** Policy and invariants for focus behavior across click/sloppy/mouse modes and keynav/mousenav conflicts.
- **Important symbols/config:** Focus method invariants; `mouse_mode` arbitration; timestamp-based focus-stealing prevention (`_NET_WM_USER_TIME` semantics); special handling for `WM_DOCK`/`WM_DESKTOP`; DEMANDS_ATTENTION behavior.
- **Dependencies:** X11 event model (`EnterNotify`/grabs), EWMH hints/messages, workspace and transient-window logic.
- **Integration role:** Behavioral contract for focus selection in many lifecycle transitions (map, close, minimize, workspace switch).
- **Risks:** Race-heavy domain; invariants are intentionally compromise-based and can appear inconsistent when mixing keynav/mouse.
- **Study notes:** Treat as historical policy record plus rationale; bug list is useful for regression archetypes.

## `sources/desktop/mutter/doc/mutter-kms-abstractions.md`
- **Purpose:** Defines KMS abstraction architecture and object model.
- **Important symbols/config:** Main vs impl context split; public API objects `MetaKms`, `MetaKmsDevice`, `MetaKmsCrtc`, `MetaKmsConnector`, `MetaKmsPlane`, `MetaKmsMode`, `MetaKmsUpdate`; private `MetaKmsImpl*`, `MetaKmsPageFlip`.
- **Dependencies:** DRM/KMS APIs, GLib main loop/context, native backend.
- **Integration role:** Transactional boundary hiding raw KMS interactions and enabling future threaded impl execution.
- **Risks:** Context/thread assumptions are critical; future impl-thread move may expose race/ownership bugs.
- **Study notes:** Follow `MetaKmsUpdate` flow to understand atomic/non-atomic update semantics per device.

## `sources/desktop/mutter/doc/mutter-relationships.md`
- **Purpose:** Diagrammatic map of compositor objects, monitor stack, and KMS/native-backend relationships.
- **Important symbols/config:** Entities `MetaBackend`, `MetaGpu`, `MetaMonitorManager`, `MetaMonitor`, `MetaLogicalMonitor`, `MetaOutput`, `MetaCrtc`, `ClutterStageView`, `MetaKms*`; ownership/association cardinalities; mirrored monitor and virtual monitor relationships.
- **Dependencies:** Mermaid diagrams; concepts from monitor and KMS docs.
- **Integration role:** Structural reference for where configuration and rendering/hardware mapping meet.
- **Risks:** Typos (`MetaOuptut`, `MetarCrtcXrandr`) suggest docs may lag exact class names.
- **Study notes:** Use with code search to verify current class names/inheritance before implementing cross-layer changes.

