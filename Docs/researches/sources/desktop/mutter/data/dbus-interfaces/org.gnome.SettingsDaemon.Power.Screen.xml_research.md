# Research: sources/desktop/mutter/data/dbus-interfaces/org.gnome.SettingsDaemon.Power.Screen.xml

Source group: `group-011559-5692cae600e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/data/dbus-interfaces/meson.build`
- **Purpose:** Defines `dbus_interfaces_dir` as the current source dir for this interface bundle.
- **Important symbols/config:** `dbus_interfaces_dir = meson.current_source_dir()`.
- **Dependencies:** Meson build system.
- **Integration role:** Anchor variable likely consumed by sibling/subdir `meson.build` logic to locate XML introspection files.
- **Risks:** Minimal by itself; downstream breakage if other build files assume this variable exists and this file is reordered/renamed.
- **Study notes:** Check parent/consumer Meson files to confirm how XMLs are installed/generated into code.

## `sources/desktop/mutter/data/dbus-interfaces/org.freedesktop.RealtimeKit1.xml`
- **Purpose:** Introspection for RealtimeKit control methods used to raise thread scheduling priority/realtime status.
- **Important symbols/config:** `MakeThreadRealtime*`, `MakeThreadHighPriority*`, admin methods (`ResetKnown`, `ResetAll`, `Exit`), limits (`RTTimeUSecMax`, `MaxRealtimePriority`, `MinNiceLevel`).
- **Dependencies:** `org.freedesktop.RealtimeKit1` service; standard `org.freedesktop.DBus.Properties` + `Introspectable`.
- **Integration role:** Lets Mutter/related components request privileged scheduling changes through RTKit rather than direct `sched_*` syscalls.
- **Risks:** Priority escalation misuse can cause starvation/jank; availability differences across systems; permission failures must be handled.
- **Study notes:** Map caller-side fallback paths when RTKit is absent or denies requests.

## `sources/desktop/mutter/data/dbus-interfaces/org.freedesktop.a11y.xml`
- **Purpose:** Accessibility manager API for keyboard monitoring/grabbing and pointer location metadata.
- **Important symbols/config:** `KeyboardMonitor` (`GrabKeyboard`, `WatchKeyboard`, `SetKeyGrabs`, `KeyEvent`), `PointerLocator` (`QueryPointer`, `PointerPositionChanged`).
- **Dependencies:** Well-known bus/object `org.freedesktop.a11y.Manager` at `/org/freedesktop/a11y/Manager`; XKB keysyms/modifier masks; AT-SPI metadata in `a{sv}`.
- **Integration role:** Bridge between compositor input stream and assistive tech, including controlled event interception.
- **Risks:** Input-grab semantics can suppress normal compositor handling; malformed/overbroad grabs can degrade UX/security boundaries.
- **Study notes:** Verify per-client lifetime cleanup on DBus disconnect and throttling behavior for pointer updates.

## `sources/desktop/mutter/data/dbus-interfaces/org.freedesktop.login1.xml`
- **Purpose:** Large systemd-logind introspection schema for power/session/seat/inhibitor/device control.
- **Important symbols/config:** Interfaces `Manager`, `Session`, `Seat`; methods for session lifecycle, power actions, inhibit API, device pause/resume, many properties/signals with change annotations.
- **Dependencies:** `org.freedesktop.login1` service (system bus), systemd semantics, Unix FD passing (`h`) for device/fifo calls.
- **Integration role:** Core OS integration point for seat/session state, suspend/shutdown orchestration, DRM/input device handoff.
- **Risks:** API breadth and version drift; privileged methods may fail under policy; race conditions around changing session/seat topology.
- **Study notes:** Focus on subset actually consumed by Mutter; track signal-driven state sync (`PrepareForSleep`, `PauseDevice`, etc.).

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.Clipboard.xml`
- **Purpose:** Mutter-local clipboard transport/control API with explicit mime advertisement and FD-based payload transfer.
- **Important symbols/config:** `Enable`/`Disable`, `SetSelection`, `SelectionWrite`/`SelectionWriteDone`, `SelectionRead`, signals `SelectionOwnerChanged` and `SelectionTransfer`.
- **Dependencies:** GDBus Unix FD passing; mime-type var-dicts in `a{sv}`.
- **Integration role:** Async clipboard broker for clients that need compositor-mediated ownership and data streaming.
- **Risks:** Incomplete transfer handling can leak pending requests; inconsistent serial tracking can deadlock copy/paste flows.
- **Study notes:** Compare with RemoteDesktop clipboard API (very similar) for shared implementation patterns.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.ColorManager.xml`
- **Purpose:** API for monitor calibration sessions and gamma LUT control.
- **Important symbols/config:** `CalibrateMonitor`, session interface methods `SetCrtcGammaLut`, `Stop`, property `GammaLutSize`, signal `Stopped`.
- **Dependencies:** Connector naming from display backend; LUT arrays `aq`.
- **Integration role:** Short-lived calibration control plane likely used by color-management tooling.
- **Risks:** Invalid LUT sizes/data can fail or produce poor output; session cleanup required to avoid stale calibration contexts.
- **Study notes:** Trace relationship to `DisplayConfig` gamma methods and ownership boundaries.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.DebugControl.xml`
- **Purpose:** Runtime debug/toggle switches exposed over DBus.
- **Important symbols/config:** RW booleans: `ForceHDR`, `ForceLinearBlending`, `SessionManagementProtocol`, `InhibitHwCursor`, `A11yManagerWithoutAccessControl`.
- **Dependencies:** Internal Mutter feature flags.
- **Integration role:** Diagnostics/testing override surface for compositor behavior.
- **Risks:** High-risk if exposed beyond trusted callers; can alter rendering/input/a11y security behavior.
- **Study notes:** Confirm bus policy restrictions and whether settings persist or are session-scoped.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.Devkit.xml`
- **Purpose:** Small interface exposing environment-style key/value map.
- **Important symbols/config:** Read-only `Env` (`a{ss}`).
- **Dependencies:** Internal producer of env dictionary.
- **Integration role:** Dev/testing introspection for runtime configuration visibility.
- **Risks:** Potential information disclosure of sensitive env values if not filtered/policy-protected.
- **Study notes:** Identify who reads this and what keys are actually published.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.DisplayConfig.xml`
- **Purpose:** Main display topology/configuration API (legacy CRTC/output + newer monitor/logical-monitor model).
- **Important symbols/config:** `GetResources`/`ApplyConfiguration`, `GetCurrentState`/`ApplyMonitorsConfig`, backlight/gamma/CTM methods, properties (`PowerSaveMode`, `Backlight`, `NightLightSupported`, etc.), `MonitorsChanged`.
- **Dependencies:** Display backend state, connector IDs, mode metadata, variant dictionaries, serial-based optimistic concurrency.
- **Integration role:** Primary control path between Mutter and settings daemons/UI for monitor layout, scale, transform, color/backlight.
- **Risks:** Complex typed tuples are error-prone; stale serial causes rejects; persistent invalid configs can hurt startup UX.
- **Study notes:** Build a type map for all composite DBus tuples; separate deprecated vs current methods.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.IdleMonitor.xml`
- **Purpose:** User-idle detection/watch API.
- **Important symbols/config:** `GetIdletime`, `AddIdleWatch`, `AddUserActiveWatch`, `RemoveWatch`, `ResetIdletime`, signal `WatchFired`.
- **Dependencies:** Input activity tracking in compositor.
- **Integration role:** Used by desktop components to trigger idle/active transitions without polling.
- **Risks:** Watch lifecycle leaks if clients disconnect unexpectedly; unit confusion (`t` interval docs say ms).
- **Study notes:** Verify whether watches are per-connection and auto-cleaned on disconnect.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.InputCapture.xml`
- **Purpose:** Private API for barrier/zones-based input capture sessions and EIS connection.
- **Important symbols/config:** Global `CreateSession`, `SupportedCapabilities`; session methods `GetZones`, `AddBarrier`, `Enable/Disable`, `ConnectToEIS`, `Release/Close`; activation/deactivation signals.
- **Dependencies:** EIS fd channel; compositor zone/barrier model; capability bitmask (`KEYBOARD`, `POINTER`, `TOUCH`).
- **Integration role:** Drives controlled capture handoff/triggers for integrated subsystems.
- **Risks:** Declared unstable API; barrier misuse could trap input or create usability issues.
- **Study notes:** Correlate activation IDs/serial semantics with caller state machine.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.InputMapping.xml`
- **Purpose:** Query tablet/input-device mapping rectangle.
- **Important symbols/config:** `GetDeviceMapping(device_node:o) -> rect:(iiii)`.
- **Dependencies:** Device object-path model and input mapping backend.
- **Integration role:** Calibration helper path for GNOME control tooling.
- **Risks:** Object-path validity and hotplug races.
- **Study notes:** Check what namespace `device_node` paths come from and how errors are surfaced.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.RemoteDesktop.xml`
- **Purpose:** Private remote desktop control/injection API with session abstraction.
- **Important symbols/config:** Root `CreateSession`, `SupportedDeviceTypes`, `Version`; session methods for keyboard/pointer/touch injection, clipboard mirroring, EIS connection, keymap management; `Closed` signal.
- **Dependencies:** EIS/FD passing, keymap capability dicts, stream/session linkage via `SessionId`.
- **Integration role:** Core compositor endpoint for remote control features (used by integrated stack, not stable public API).
- **Risks:** High security sensitivity around input injection and clipboard access; version/capability mismatch handling required.
- **Study notes:** Map deprecated lock-state properties and evolving keymap contract (`KeymapCapabilities`, `CurrentKeymap`).

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.ScreenCast.xml`
- **Purpose:** Private screencast API for creating sessions/streams and recording monitor/window/area/virtual outputs.
- **Important symbols/config:** Root `CreateSession(properties)`, `Version`; session `Record*` variants; stream `Start/Stop`, `PipeWireStreamAdded`, `Parameters`.
- **Dependencies:** PipeWire node IDs, optional tie-in to remote desktop via `remote-desktop-session-id`, cursor mode enums, API-version-gated properties.
- **Integration role:** Main capture pipeline orchestration layer between compositor and recording/sharing clients.
- **Risks:** API version differences alter property availability; virtual monitor mode config errors can break stream creation.
- **Study notes:** Build compatibility matrix by `Version` for `disable-animations`, `cursor-mode`, `is-recording`, virtual platform options.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.ServiceChannel.xml`
- **Purpose:** Opens privileged service-oriented channels into compositor (Wayland service/client connections).
- **Important symbols/config:** `OpenWaylandServiceConnection(service_client_type)` and `OpenWaylandConnection(options)` with Unix FD out; optional `window-tag`.
- **Dependencies:** Wayland mode availability; compositor-side service client type enum.
- **Integration role:** IPC bootstrap path for trusted service clients/portal backends.
- **Risks:** Misclassification of client type or weak policy can widen compositor attack surface.
- **Study notes:** Validate NOT_SUPPORTED handling under X11 and audit caller authorization.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.Mutter.X11.xml`
- **Purpose:** Minimal X11-specific control surface.
- **Important symbols/config:** RW property `UiScalingFactor`.
- **Dependencies:** X11 backend mode in Mutter.
- **Integration role:** Exposes UI scale override for X11 sessions.
- **Risks:** Divergence from Wayland scaling behavior; frequent writes can cause unstable UX.
- **Study notes:** Check whether value changes emit property notifications and trigger immediate relayout.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.SettingsDaemon.Color.xml`
- **Purpose:** Settings daemon color/night-light state interface consumed by compositor-side logic.
- **Important symbols/config:** `DisabledUntilTomorrow` (rw), `NightLightActive` (ro), `Temperature` (rw).
- **Dependencies:** `org.gnome.SettingsDaemon.Color` service.
- **Integration role:** External settings/state input for color temperature behavior.
- **Risks:** Cross-service synchronization lag between setter and compositor render pipeline.
- **Study notes:** Confirm ownership of truth when both Mutter and settings daemon can influence night light behavior.

## `sources/desktop/mutter/data/dbus-interfaces/org.gnome.SettingsDaemon.Power.Screen.xml`
- **Purpose:** Settings daemon screen power brightness interface.
- **Important symbols/config:** RW property `Brightness` (`i`).
- **Dependencies:** `org.gnome.SettingsDaemon.Power.Screen` service.
- **Integration role:** Simple brightness control bridge between settings stack and compositor/display backend.
- **Risks:** Backlight range normalization differences vs `DisplayConfig` backlight APIs.
- **Study notes:** Compare policy precedence with `org.gnome.Mutter.DisplayConfig` `SetBacklight`/`Backlight` property paths.

