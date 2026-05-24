# Research: sources/desktop/powerdevil/applets/batterymonitor/CompactRepresentation.qml

Source group: `group-013210-f5fe6309265c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/applets/batterymonitor/BatteryItem.qml`
- Purpose: Full-popup delegate for one battery entry, showing icon/state/percent/progress plus detail rows (time, health, warnings).
- Important symbols/configuration: `battery*` input properties; `isBroken` (`capacity` between 1 and 49); `remainingTime`; `chargeStopThreshold`; `extraMargin` aligned to slider height; dynamic `isPowerSupplyLabel` from `BatteryControlModel.*`.
- Dependencies: `WorkspaceComponents.BatteryIcon`, `PlasmaComponents3` controls, `KCoreAddons.Format.formatDuration`, `InhibitionHint`, `org.kde.plasma.private.battery`.
- Integration role: Used as `PopupDialog` `ListView` delegate; consumes model roles (`Percent`, `Capacity`, `ChargeState`, etc.) and top-level state (`pluggedIn`, threshold).
- Risks: `healthRowVisible` checks `batteryCapacity !== ""` while property is `int` (type-mismatch smell); heavy conditional text logic is translation-sensitive; accessibility description iterates `children` and assumes `Text` instances.
- Study notes: Good example of accessibility aggregation and keyboard/focus-friendly delegate design in Plasma QML.

## `sources/desktop/powerdevil/applets/batterymonitor/CMakeLists.txt`
- Purpose: Build/install wiring for the battery applet package.
- Important symbols/configuration: `plasma_add_applet(org.kde.plasma.battery ...)`; QML source list; `main.xml` as resource; logging categories install via `ecm_qt_install_logging_categories`; explicit dependency `batterymonitorplugin`.
- Dependencies: KDE ECM macros, Plasma CMake macros, subdirectory `plugin`.
- Integration role: Registers the applet plugin and ensures backend plugin target builds first.
- Risks: Missing QML file updates here can cause runtime packaging gaps.
- Study notes: This file is the authoritative source for what ships in the applet bundle.

## `sources/desktop/powerdevil/applets/batterymonitor/CompactRepresentation.qml`
- Purpose: Panel/tray compact view; switches between single icon mode and multi-battery grid mode.
- Important symbols/configuration: `isConstrained` by form factor; `powerModeIconSrc` vs battery icon path; required profile/inhibition booleans; `model` alias to `GridView`.
- Dependencies: `Plasmoid`, `PlasmaCore.Types`, `WorkspaceComponents.BatteryIcon`/`BadgeOverlay`, `BatteryControlModel` enum for delegate charge state.
- Integration role: Bound from `main.qml` compact representation; reflects current battery + power-profile/inhibition status.
- Risks: Delegate uses role names directly (`PluggedIn`, `Percent`) so model-role contract is strict; visibility conditions are dense and easy to regress.
- Study notes: Clear split between constrained icon UX and unconstrained multi-battery UX.

## `sources/desktop/powerdevil/applets/batterymonitor/InhibitionHint.qml`
- Purpose: Reusable row widget for icon + explanatory text in inhibition/profile sections.
- Important symbols/configuration: `iconSource`/`text` aliases; small icon sizing; label wraps and clamps to 4 lines.
- Dependencies: `RowLayout`, `Kirigami.Icon`, `PlasmaComponents3.Label`.
- Integration role: Shared by `BatteryItem`, `InhibitionItem`, and `PowerProfileItem` for consistent hint presentation.
- Risks: Uses `iconItem.visible: valid` (depends on icon validity semantics at runtime).
- Study notes: Tiny but central for UI consistency and translation wrapping behavior.

## `sources/desktop/powerdevil/applets/batterymonitor/InhibitionItem.qml`
- Purpose: Footer delegate for inactivity inhibition controls and per-application inhibition status/actions.
- Important symbols/configuration: `inhibitionChangeRequested(bool)` signal; `requestedInhibitions` schema; computed counters (`numActiveIdleInhibitions`, etc.); manual block `Switch`; EU warning hint text; allow/unblock buttons calling `pmControl.setInhibitionAllowed(...)`.
- Dependencies: `org.kde.notification.Notification`, `KWindowSystem` (Wayland/X11 fallback icon), `PlasmaComponents3`, `InhibitionHint`.
- Integration role: `PopupDialog` footer; mediates user actions to backend via emitted signal and `pmControl` object in scope.
- Risks: Relies on external `pmControl` context property (implicit coupling); many branching i18n strings increase maintenance complexity; mutating `root.isManuallyInhibitedError` inside UI logic mixes state ownership.
- Study notes: Rich policy/UI intersection point (manual inhibition, per-app overrides, compliance messaging).

## `sources/desktop/powerdevil/applets/batterymonitor/Messages.sh`
- Purpose: Translation extraction script for applet sources.
- Important symbols/configuration: Runs `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; outputs `plasma_applet_org.kde.plasma.battery.pot`.
- Dependencies: gettext tooling and KDE translation environment (`$podir`).
- Integration role: L10n pipeline helper for string catalog generation.
- Risks: Uses backticks and `find` without robust quoting; may behave oddly with unusual filenames.
- Study notes: Standard KDE legacy extraction pattern.

## `sources/desktop/powerdevil/applets/batterymonitor/PopupDialog.qml`
- Purpose: Full representation container with scrollable list: profile controls (header), batteries (delegate), inhibition controls (footer).
- Important symbols/configuration: property pass-through for battery/profile/inhibition state; `positionViewAtItem` helper for keyboard focus visibility; key navigation chains across header/delegates/footer.
- Dependencies: `PlasmaExtras.Representation`, `PlasmaComponents3.ScrollView/ListView`, `BatteryItem`, `PowerProfileItem`, `InhibitionItem`.
- Integration role: Main expanded UI surface wired from `main.qml`.
- Risks: Commented workaround indicates known `ListView`/component-instantiation fragility and slight unwanted scroll; focus-chain logic is delicate.
- Study notes: Good reference for accessible keyboard traversal in mixed header/delegate/footer list structures.

## `sources/desktop/powerdevil/applets/batterymonitor/PowerProfileItem.qml`
- Purpose: Delegate for selecting/displaying power profile and related constraints/holds.
- Important symbols/configuration: `profileData` (power-saver/balanced/performance with `canBeInhibited`); `activeProfileIndex`; slider `onMoved` guard when inhibited; notification on `activeProfileError`; hints for inhibition/degradation reasons and app holds.
- Dependencies: `PlasmaComponents3.Slider`, `org.kde.notification.Notification`, `InhibitionHint`, Kirigami theme/icons.
- Integration role: `PopupDialog` header control; emits `activateProfileRequested(profile)` to top-level handler.
- Risks: Uses magic slider range `0..2` tied to `profileData` ordering; inhibited-state visualization is a “fake disabled half” overlay (can drift from real logic if changed).
- Study notes: Encodes both policy feedback and control affordance in one component; keep backend reason enums aligned with switch cases.

## `sources/desktop/powerdevil/applets/batterymonitor/README.txt`
- Purpose: Legacy asset notes for battery SVG layer composition workflow.
- Important symbols/configuration: Inkscape source (`battery-inkscape.svg`) vs exported plain SVG (`battery.svg`); layer naming (`Battery`, `Fill10...Fill010`, `AcAdapter`, `Shadow`).
- Dependencies: SVG asset pipeline and theme artwork conventions.
- Integration role: Documentation for icon/theme maintainers, not runtime logic.
- Risks: Potentially stale naming text (“Fill20 30%”) and old Oxygen references.
- Study notes: Useful when editing icon assets; confirms renderer overlays one fill layer plus optional AC layer.

## `sources/desktop/powerdevil/applets/batterymonitor/main.qml`
- Purpose: Applet root orchestration: backend controls, tooltip/status logic, compact/full representations, actions, and input handlers.
- Important symbols/configuration: `PowerProfilesControl`, `BatteryControlModel`, `InhibitionControl`; computed profile-state helpers; signals `inhibitionChangeRequested`/`activateProfileRequested`; `Plasmoid.status` policy; tooltip composition; middle-click inhibition toggle; wheel-based profile switching; KCM authorization gates.
- Dependencies: `org.kde.plasma.private.batterymonitor`, `org.kde.plasma.private.battery`, KConfig authorization, KCM launcher APIs, Kirigami/Plasma core.
- Integration role: Central integration point binding backend state to all UI components and contextual actions.
- Risks: Dense conditional logic in tooltip/status can regress edge cases; wheel-profile index logic assumes `profiles` ordering and presence; behavior differs by panel vs non-panel layout.
- Study notes: Best file to trace end-to-end event flow and applet behavior decisions.

## `sources/desktop/powerdevil/applets/batterymonitor/main.xml`
- Purpose: Applet KConfig schema.
- Important symbols/configuration: `General/showPercentage` bool default `false`.
- Dependencies: KDE `kcfg` system.
- Integration role: Backs `Plasmoid.configuration.showPercentage` used in compact/grid badge visibility and contextual action toggle.
- Risks: Minimal; config key rename would break persisted settings unless migrated.
- Study notes: Single-user-facing persistent setting in this applet layer.

## `sources/desktop/powerdevil/applets/batterymonitor/metadata.json`
- Purpose: Plasma plugin metadata manifest.
- Important symbols/configuration: plugin identity (`Name`, `Icon`, `Description`, `License`), `X-Plasma-API-Minimum-Version: 6.0`, DBus activation service `org.kde.Solid.PowerManagement`, provided capability `org.kde.plasma.powermanagement`, form factor/category/keywords/localizations.
- Dependencies: Plasma plugin loader and metadata schema.
- Integration role: Discovery, loading, localization metadata, and service association for the applet.
- Risks: Metadata drift (API minimum, DBus service, provides key) can break loading/integration even if QML compiles.
- Study notes: Treat as packaging contract; highly localized fields indicate translation-heavy maintenance surface.

