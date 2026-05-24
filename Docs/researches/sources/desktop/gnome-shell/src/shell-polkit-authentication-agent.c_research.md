# Research: sources/desktop/gnome-shell/src/shell-polkit-authentication-agent.c

Source group: `group-010302-de6bf93b2e75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/src/shell-edge-drag-gesture.c`
- **Purpose:** Implements a `ClutterGesture` subclass for one-finger touch drags that start near a monitor edge and complete after directional travel.
- **Key symbols/config:** `EDGE_THRESHOLD` (20 px), `DRAG_DISTANCE` (80 px), `CANCEL_THRESHOLD` (100 px orthogonal drift), `CANCEL_TIMEOUT_MS` (200 ms); `side` property; `progress` signal (float pixels).
- **Dependencies:** Clutter gesture APIs, `ShellGlobal`/`MetaDisplay` monitor geometry, `StSide`.
- **Integration role:** Used by shell UI behaviors that rely on edge-initiated gestures (likely overview/shell affordances); emits progressive movement and completion/cancel states.
- **Risks/notes:** `PROP_SIDE` uses `CLUTTER_TYPE_GESTURE_STATE` in `g_param_spec_enum`, which appears type-mismatched for `StSide`. Assertion-heavy paths (`g_assert_not_reached`) assume valid monitor lookup and side values.

## FILE: `sources/desktop/gnome-shell/src/shell-edge-drag-gesture.h`
- **Purpose:** Public type/API for edge-drag gesture object.
- **Key symbols:** `SHELL_TYPE_EDGE_DRAG_GESTURE`, `shell_edge_drag_gesture_set_side/get_side`.
- **Dependencies:** `clutter`, `st` (`StSide` enum).
- **Integration role:** Header consumed by gesture users configuring allowed edge.
- **Risks/notes:** Minimal API surface; behavior details are fully in `.c`.

## FILE: `sources/desktop/gnome-shell/src/shell-global-private.h`
- **Purpose:** Internal-only `ShellGlobal` hooks not exposed to regular consumers.
- **Key symbols:** `_shell_global_init`, `_shell_global_set_plugin`, `_shell_global_destroy_gjs_context`, `_shell_global_get_gjs_context`, `_shell_global_locate_pointer`, `_shell_global_notify_shutdown`.
- **Dependencies:** `ShellGlobal`, `GjsContext`, internal app-cache type.
- **Integration role:** Bootstrapping and lifecycle glue between shell core, Mutter plugin, and JS runtime.
- **Risks/notes:** Private API implies strict call-order expectations.

## FILE: `sources/desktop/gnome-shell/src/shell-global.c`
- **Purpose:** Core singleton (`ShellGlobal`) that centralizes display/backend/stage pointers, settings, JS context, runtime/persistent state, perf hooks, and assorted shell services.
- **Key symbols/config:** Many GObject properties (`session-mode`, `display`, `stage`, frame timestamp toggles, `switcheroo-control`, etc.); signals (`notify-error`, `locate-pointer`, `shutdown`); lazy getters for tracker/app system/cache/usage.
- **Dependencies:** GLib/GIO, GJS, Mutter (`Meta*`), Clutter/Cogl/St, DBus (`switcheroo-control`), GNOME systemd helper, filesystem state via `GFile`.
- **Integration role:** Backbone object used across shell C and JS layers; plugs into compositor lifecycle via `_shell_global_set_plugin`.
- **Risks/notes:**  
  - `run_leisure_functions()` uses `closures->data` inside loop instead of `iter->data` (likely logic bug).  
  - Duplicate `break` in `shell_global_get_property` (`PROP_SCREEN_WIDTH`) is harmless but sloppy.  
  - Async save/delete state paths are robust but cancellation-heavy; race behavior depends on `save_ops` correctness.

## FILE: `sources/desktop/gnome-shell/src/shell-global.h`
- **Purpose:** Public API for `ShellGlobal` singleton and utility services.
- **Key symbols:** getters for backend/display/stage/workspace/window groups/settings; leisure API; runtime/persistent state API; frame timestamp toggles.
- **Dependencies:** Clutter, GLib/GIO, Mutter, St, shell subsystem headers.
- **Integration role:** Main C entrypoint to global shell environment.
- **Risks/notes:** API is broad; callers must treat returned pointers as non-owning unless stated.

## FILE: `sources/desktop/gnome-shell/src/shell-glsl-effect.c`
- **Purpose:** Reusable offscreen effect base that lets subclasses inject GLSL snippets into a Cogl pipeline.
- **Key symbols:** class field `base_pipeline`; vfunc `build_pipeline`; helpers `shell_glsl_effect_add_glsl_snippet`, `get_uniform_location`, `set_uniform_*`.
- **Dependencies:** Clutter offscreen effect, Cogl pipeline/snippets, `ShellGlobal` stage/backend context discovery.
- **Integration role:** Infrastructure layer for custom shader effects in shell visuals.
- **Risks/notes:** `base_pipeline` is class-shared and lazily initialized; subclasses must only add snippets during build phase.

## FILE: `sources/desktop/gnome-shell/src/shell-glsl-effect.h`
- **Purpose:** Derivable type contract for GLSL-based effects.
- **Key symbols:** `ShellGLSLEffectClass` with `base_pipeline` and `build_pipeline`.
- **Dependencies:** `st.h`/Clutter/Cogl types.
- **Integration role:** Subclasses implement shader construction without redoing pipeline plumbing.
- **Risks/notes:** API assumes Cogl snippet model familiarity; misuse timing can violate `base_pipeline` assertions.

## FILE: `sources/desktop/gnome-shell/src/shell-invert-lightness-effect.c`
- **Purpose:** Concrete offscreen effect that inverts lightness while preserving hue-ish channel relationships.
- **Key symbols:** GLSL replacement snippet (`invert_lightness_source`), per-class `base_pipeline`, constructor `shell_invert_lightness_effect_new`.
- **Dependencies:** Clutter offscreen effect, Cogl snippets/pipeline, `ShellGlobal` for context.
- **Integration role:** Accessibility/visual transformation effect usable on actors.
- **Risks/notes:** Legacy macro block contains a typo (`SHELL_INVERT_LIGHTNESS_EFFEC`), indicating brittle hand-written type macros.

## FILE: `sources/desktop/gnome-shell/src/shell-invert-lightness-effect.h`
- **Purpose:** Type declarations for invert-lightness effect.
- **Key symbols:** type macros, forward structs, `_new()`.
- **Dependencies:** Clutter.
- **Integration role:** Instantiation interface for effect users.
- **Risks/notes:** Uses old-style manual macros instead of `G_DECLARE_*`; typo risk mirrors `.c`.

## FILE: `sources/desktop/gnome-shell/src/shell-keyring-prompt.c`
- **Purpose:** Implements `GcrPrompt` bridge object backing GNOME Shell keyring/password dialogs.
- **Key symbols:** properties mirroring `GcrPrompt` fields + derived visibility flags; async prompt flows (`prompt_password_async`, `prompt_confirm_async`); completion/cancel handlers; secure text buffers; password strength scoring.
- **Dependencies:** GCR, Clutter text actors, GLib async (`GTask`), i18n.
- **Integration role:** Backend state machine consumed by JS UI (`show-password` / `show-confirm` signals) for keyring interactions.
- **Risks/notes:** Password pointer returned from text actor memory (`g_task_return_pointer(..., NULL destroy)`), so lifetime relies on prompt actor/state; paranoid blank-password check keyed by `GNOME_KEYRING_PARANOID`.

## FILE: `sources/desktop/gnome-shell/src/shell-keyring-prompt.h`
- **Purpose:** Public API for shell keyring prompt object.
- **Key symbols:** constructor, visibility getters, password/confirm actor setters/getters, `complete`, `cancel`.
- **Dependencies:** GLib/GObject, Clutter.
- **Integration role:** C/JS integration surface for rendering and driving keyring prompts.
- **Risks/notes:** Callers must provide valid `ClutterText` actors for secure buffer handling to engage.

## FILE: `sources/desktop/gnome-shell/src/shell-mount-operation.c`
- **Purpose:** Custom `GMountOperation` subclass that suppresses default auto-reply behavior and re-emits process prompts in shell-friendly form.
- **Key symbols:** overridden no-op `ask_password`/`ask_question`; `show-processes-2` signal; getters for stored pids/choices/message.
- **Dependencies:** GIO mount operation APIs, GLib containers.
- **Integration role:** C shim to make mount-auth/process-conflict prompts manageable from shell JS/UI.
- **Risks/notes:** `show_processes` state is replaced each call; consumers must fetch copies promptly.

## FILE: `sources/desktop/gnome-shell/src/shell-mount-operation.h`
- **Purpose:** Header for shell mount operation shim.
- **Key symbols:** type declaration, constructor, show-processes accessors.
- **Dependencies:** GIO.
- **Integration role:** Exposes data needed by higher-level prompt UI code.
- **Risks/notes:** Accessors return copies/refs; ownership semantics matter.

## FILE: `sources/desktop/gnome-shell/src/shell-network-agent.c`
- **Purpose:** NetworkManager secret agent implementation integrating libsecret keyring retrieval/storage with shell UI prompting.
- **Key symbols:** request lifecycle (`ShellAgentRequest`), signals (`new-request`, `cancel-request`), keyring schema tags, always-ask detection, VPN secret handling, async plugin search.
- **Dependencies:** NM `NMSecretAgentOld`, libsecret, GLib async/task APIs.
- **Integration role:** Mediates between NM secret requests and shell-auth UI, persists agent-owned secrets in keyring.
- **Risks/notes:** Complex async/cancellation paths; request key is `connection_path/setting_name` so concurrent same-pair requests force cancellation/replacement by design.

## FILE: `sources/desktop/gnome-shell/src/shell-network-agent.h`
- **Purpose:** Public API for network secret agent helper methods.
- **Key symbols:** response enum (`CONFIRMED`, `USER_CANCELED`, `INTERNAL_ERROR`), setters for collected secrets, responder, VPN plugin search API, keyring attribute tags.
- **Dependencies:** NM and GLib.
- **Integration role:** Called by shell UI/controller that collects credentials from users.
- **Risks/notes:** Caller must respond with valid `request_id` currently present in hash table.

## FILE: `sources/desktop/gnome-shell/src/shell-perf-helper.c`
- **Purpose:** Standalone GTK service (`org.gnome.Shell.PerfHelper`) that creates/destroys controlled test windows for repeatable performance tests.
- **Key symbols/config:** DBus methods `CreateWindow`, `WaitWindows`, `DestroyWindows`, `Exit`; `--idle-timeout`; custom snapshot drawing with optional animated redraws.
- **Dependencies:** GTK4, GDBus, GLib mainloop/timers.
- **Integration role:** External harness used by shell performance test tooling to avoid noisy real-user window sets.
- **Risks/notes:** Idle timeout auto-exits service; `WaitWindows` completion depends on mapped+exposed bookkeeping.

## FILE: `sources/desktop/gnome-shell/src/shell-perf-log.c`
- **Purpose:** In-memory compact performance event/statistics recorder with replay and JSON dump support.
- **Key symbols/config:** block storage (`BLOCK_SIZE` 8192), builtin events (`perf.setTime`, `perf.statisticsCollected`), supported signatures (`""`, `s`, `i`, `x`), periodic stats interval 5000 ms.
- **Dependencies:** GLib object/collections/IO streams.
- **Integration role:** Central telemetry path used by shell performance instrumentation.
- **Risks/notes:**  
  - JSON string escaping path in `replay_to_json()` computes escaped string but formats unescaped source (quote-breaking bug).  
  - Event/statistic definitions are global and capped (16-bit event IDs).

## FILE: `sources/desktop/gnome-shell/src/shell-perf-log.h`
- **Purpose:** Public API for perf logging and statistic collection.
- **Key symbols:** define/record event APIs, define/update stats APIs, replay and dump APIs, callback typedefs.
- **Dependencies:** GLib/GIO.
- **Integration role:** Instrumentation interface for shell subsystems/tests.
- **Risks/notes:** Caller must define events/statistics before recording/updating.

## FILE: `sources/desktop/gnome-shell/src/shell-polkit-authentication-agent.c`
- **Purpose:** Polkit authentication listener that queues auth requests and exposes initiate/cancel signals to shell UI.
- **Key symbols:** register/unregister agent handle; `AuthRequest` queue; sequential processing (`current_request` + scheduled list); completion API.
- **Dependencies:** polkit-agent, GLib async/tasks/cancellable, UNIX user lookup (`getpwuid_r`), i18n.
- **Integration role:** Backend for privilege escalation dialogs in GNOME Shell.
- **Risks/notes:** Sequential queue avoids overlapping dialogs; canceled requests are deferred to idle due to historical cancellable deadlock workaround.

## FILE: `sources/desktop/gnome-shell/src/shell-polkit-authentication-agent.h`
- **Purpose:** Public API/type declarations for polkit auth agent.
- **Key symbols:** constructor, `register`, `unregister`, `complete`.
- **Dependencies:** polkitagent, GLib.
- **Integration role:** Used by shell session startup/auth UI controller.
- **Risks/notes:** Header/doc has old typoed copyright year (`20011`), no functional impact.

## FILE: `sources/desktop/gnome-shell/src/shell-screenshot.c`
- **Purpose:** Screenshot service object supporting full-screen/window/area capture, stage-to-content capture, color picking, and PNG streaming.
- **Key symbols:** async APIs via `GTask`; `screenshot-taken` signal; cursor inclusion/compositing paths; Cairo→Pixbuf conversions; `shell_screenshot_composite_to_stream`.
- **Dependencies:** Clutter/Cogl/Cairo/GdkPixbuf, Mutter display/backend/window actor APIs, `ShellGlobal`.
- **Integration role:** Core implementation behind shell screenshot features and portal-like capture flows.
- **Risks/notes:**  
  - Single-operation guard via `screenshot->stream`; overlapping calls return `G_IO_ERROR_PENDING`.  
  - Some pending-error paths pass `NULL` user_data to callback reporter (inconsistent).  
  - Window capture assumes focused window availability/compositor-private actor presence.

## FILE: `sources/desktop/gnome-shell/src/shell-screenshot.h`
- **Purpose:** Public API for screenshot operations and compositing helpers.
- **Key symbols:** async start/finish pairs for screen/window/area, stage-to-content, pick-color, composite-to-stream.
- **Dependencies:** MTK rectangle types plus Clutter/Cogl/GIO types.
- **Integration role:** Called by screenshot UI, shell services, and tooling.
- **Risks/notes:** Async contract requires matching `*_finish` with correct tagged result.

