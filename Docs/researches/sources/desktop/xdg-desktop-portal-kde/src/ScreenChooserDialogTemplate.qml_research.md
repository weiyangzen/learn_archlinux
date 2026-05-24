# Research: sources/desktop/xdg-desktop-portal-kde/src/ScreenChooserDialogTemplate.qml

Source group: `group-017733-f0c352582447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/AccessDialog.qml`
- **Purpose:** Generic access prompt UI (body text + optional boolean/list choices) on top of `PortalDialog`.
- **Important symbols/config:** `acceptLabel`, `rejectLabel`, `choices`, `selectedChoices`; choice delegate switches between `CheckBox` and `ComboBox`; button labels overridden in `Component.onCompleted`.
- **Dependencies/integration:** Consumed by C++ `AccessDialog` (`accessdialog.cpp`) via dialog properties and read-back of `selectedChoices`.
- **Risks/study notes:** `selectedChoices` is a mutable JS object (no change notifications needed here, but mutation semantics matter); relies on `choices` structure matching `OptionList`.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/AppChooserDialog.qml`
- **Purpose:** Main “open with” chooser UI with search, preferred/all toggle, grid of app delegates, terminal-command mode, and Discover fallback.
- **Important symbols/config:** Required `appModel` (`AppFilterModel`) and `appChooserData`; `showingTerminalCommand`; history-backed editable combo; placeholder action switches between Discover and terminal open.
- **Dependencies/integration:** Front-end for `AppChooserDialog` C++ (`appchooserdialog.cpp/.h`) and `AppChooserPortal`.
- **Risks/study notes:** `acceptResult()` calls `grid.currentItemDelegate.click()` for non-terminal mode; if no current item exists, behavior depends on runtime state and may be fragile.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/CMakeLists.txt`
- **Purpose:** Build orchestration for the portal executable, QML module, DBus/Wayland codegen, logging categories, and install rules.
- **Important symbols/config:** `ecm_add_qml_module(... URI org.kde.xdgdesktopportal ...)`; huge `xdg_desktop_portal_kde_SRCS`; many `ecm_qt_declare_logging_category` entries; DBus interfaces/adaptors; Wayland protocol generation.
- **Dependencies/integration:** Links Qt6, KF6, Plasma Wayland client, Kirigami filepicker, XKB, etc.; installs executable and logging categories.
- **Risks/study notes:** Central coupling point; missing source or link target breaks whole build. Good map for feature-to-file ownership and logging category discovery.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/DynamicLauncherDialog.qml`
- **Purpose:** Dialog to review/edit launcher metadata (icon/name/link) before accepting dynamic launcher creation.
- **Important symbols/config:** `dialog` bridge object, `appID`, `launcherURL`, `edit`; `displayComponent` vs `editComponent`; `actions` replace standard buttons.
- **Dependencies/integration:** Driven by `DynamicLauncherDialog` C++ object properties (`name`, `icon`) and `DynamicLauncherPortal::PrepareInstall`.
- **Risks/study notes:** UI assumes `dialog` object exposes mutable `name`/`icon`; icon selection depends on `KIconThemes.IconDialog`.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/GlobalShortcutsDialog.qml`
- **Purpose:** Prompt for registering new global shortcuts and resolving conflicts.
- **Important symbols/config:** Required props `app`, `component`, `newShortcuts`, `returningShortcuts`; conflict icon/tooltips; `KQC.KeySequenceItem`; OK button disabled when conflicts exist.
- **Dependencies/integration:** Backed by `ShortcutsModel` in `globalshortcuts.cpp`; “See Other Shortcuts…” launches KCM via `KCMUtils.KCMLauncher`.
- **Risks/study notes:** Conflict gating only blocks global/internal conflicts (not standard conflicts); verify intended policy.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/InputCaptureDialog.qml`
- **Purpose:** Simple consent dialog for input capture with optional persistence checkbox.
- **Important symbols/config:** `persistenceRequested` required; `allowRestore` alias; OK button relabeled to “Allow”.
- **Dependencies/integration:** Used by input-capture portal/session flow (not shown here) via `PortalDialog`.
- **Risks/study notes:** `app` is hardcoded empty readonly string in this QML, so caller must inject visible context elsewhere or subtitle remains generic.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/PipeWireDelegate.qml`
- **Purpose:** Rich card delegate for selectable share targets (outputs/windows/synthetic actions), with live preview and output-specific decoration.
- **Important symbols/config:** Required metadata (`synthetic`, `isOutput`, `geometry`, `backgroundImage`, `nodeId`, etc.); `selectorComponent` radio/checkbox; `selectAndAccept()` intentionally abstract.
- **Dependencies/integration:** Uses `PipeWireSourceItem`, `TaskManager.TasksModel`, `ItemModels.KSortFilterProxyModel`; instantiated by `PipeWireLayout`.
- **Risks/study notes:** Complex dynamic object creation (`createObject` + background rebinding) and performance-sensitive effects/blur; test software-renderer and low-end GPU paths.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/PipeWireLayout.qml`
- **Purpose:** Layout wrapper that repeats `PipeWireDelegate` cards and wires selection behavior to dialog semantics.
- **Important symbols/config:** Required `dialog` (`ScreenChooserDialogTemplate`) and `model`; `selectAndAccept()` clears selection + checks current row + accepts.
- **Dependencies/integration:** Bridges model roles (`display`, `decoration`, `isSynthetic`, etc.) into UI; uses `TaskManager.ScreencastingRequest` for `nodeId`.
- **Risks/study notes:** Strong assumptions about model role availability and `sourceModel` type checks (`OutputsModel`); fragile if model contract changes.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/PortalDialog.qml`
- **Purpose:** Reusable base window component for portal dialogs (header/content/footer, standard buttons/actions, mobile/desktop behavior).
- **Important symbols/config:** `mainText/subtitle/iconName/actions`, `scrollable`, `headerItem/footerItem`, `standardButtons`, `acceptable`, `dialogButtonBoxLeftItem`, keyboard handlers.
- **Dependencies/integration:** Foundation for nearly all QML dialogs in this module.
- **Risks/study notes:** Contains explicit Qt 6.10 `FlexboxLayout` workaround; high blast radius for regressions in spacing/focus/mobile behavior.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/RemoteDesktopDialog.qml`
- **Purpose:** Consent dialog for remote desktop privileges with optional persistence.
- **Important symbols/config:** `description` markdown alias; `allowRestore` + `persistenceRequested`; custom approve/deny button text.
- **Dependencies/integration:** Used by remote desktop portal flow.
- **Risks/study notes:** `description` is markdown text; ensure content is trusted/escaped appropriately upstream.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/ScreenChooserDialog.qml`
- **Purpose:** Unified screen/window selection UI with output chips and text search filters.
- **Important symbols/config:** Required `outputsModel`/`windowsModel`; `multiple`; filter proxy `GeometryFilterModel`; `acceptable` depends on model selection.
- **Dependencies/integration:** Composes two `PipeWireLayout`s and filters both via `invalidateFilter`; uses `ScreenChooserDialogTemplate` bridge type.
- **Risks/study notes:** Potential indexing bug in `Component.onCompleted` second branch (`windowsLayout.model.setData(outputsLayout.view.model.index(...))` likely wrong model index).

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/ScreenChooserDialogTemplate.qml`
- **Purpose:** Type-bridge intermediate component to break circular strong-typing between screen chooser dialog and layout.
- **Important symbols/config:** Adds `multiple` and `clearSelection()` on top of `PortalDialog`.
- **Dependencies/integration:** Required by `PipeWireLayout` and `ScreenChooserDialog`.
- **Risks/study notes:** Minimal logic; key architectural role is QML type-resolution workaround.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/ScreenshotDialog.qml`
- **Purpose:** Screenshot request UI with mode/delay/options and preview.
- **Important symbols/config:** Aliases for type/model/image/cursor/borders; `acceptable: screenshot.valid`; “Take” action uses timer and `app.takeScreenshotInteractive()`.
- **Dependencies/integration:** Backed by C++ screenshot flow (not included in this batch), inherits common dialog scaffolding.
- **Risks/study notes:** `app` must implement `takeScreenshotInteractive`; no guard if method missing.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/UsbDialog.qml`
- **Purpose:** Prompt listing requested USB devices and allowing per-item removal before approval.
- **Important symbols/config:** Required `app`, `devices`; device label decoding from udev-like encoded properties.
- **Dependencies/integration:** Front-end for USB portal data model.
- **Risks/study notes:** Mutates `devices` list via `splice`; depends on caller providing mutable list semantics compatible with QML binding expectations.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/UserInfoDialog.qml`
- **Purpose:** Consent dialog to share account identity/avatar.
- **Important symbols/config:** Required `realname`, `username`, avatar alias; centered avatar + headings; OK text changed to “Share”.
- **Dependencies/integration:** Used by `AccountPortal::GetUserInformation`.
- **Risks/study notes:** Visual-only; returned values come from C++ `UserInfoDialog` implementation, not directly from this QML.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/WallpaperDialog.qml`
- **Purpose:** Confirm setting desktop/lockscreen wallpaper with preview.
- **Important symbols/config:** Required `location`, `app`, `image`; subtitle switch on `WallpaperLocation` enum and app-known/unknown variants.
- **Dependencies/integration:** Uses `org.kde.xdgdesktopportal` enum import; tied to wallpaper portal backend.
- **Risks/study notes:** No explicit fallback if `location` is unexpected; switch has no default text.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/access.cpp`
- **Purpose:** DBus adaptor implementation for `org.freedesktop.impl.portal.Access`.
- **Important symbols/config:** `AccessDialog(...)` constructs `::AccessDialog`, maps options (`deny_label`, `grant_label`, `icon`, `choices`, `modal`), then delayed DBus reply with selected choices.
- **Dependencies/integration:** Uses `Request::makeClosableDialogRequest`, `Utils::setParentWindow`, `delayReply`, `PortalResponse`.
- **Risks/study notes:** Option parsing is permissive; malformed `choices` casting could degrade behavior without strict validation.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/access.h`
- **Purpose:** DBus adaptor declaration for Access portal.
- **Important symbols/config:** D-Bus interface class info + `AccessDialog` slot signature carrying out-params.
- **Dependencies/integration:** Registered as adaptor on portal root object.
- **Risks/study notes:** Signature stability matters for DBus ABI compatibility.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/accessdialog.cpp`
- **Purpose:** C++ wrapper that prepares QML `AccessDialog` props and extracts selected choices.
- **Important symbols/config:** `m_props` defaults (`iconName`, title), setters inject dialog props, `selectedChoices()` reads `selectedChoices` property from QML object.
- **Dependencies/integration:** Extends `QuickDialog`, called by `AccessPortal`.
- **Risks/study notes:** Duplicate `using namespace Qt::StringLiterals;` is harmless noise; relies on property names matching QML exactly.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/accessdialog.h`
- **Purpose:** Interface for access dialog wrapper.
- **Important symbols/config:** Setter API mirroring portal options, `selectedChoices()`, `createDialog()`, internal `QVariantMap m_props`.
- **Dependencies/integration:** Consumed by `access.cpp`.
- **Risks/study notes:** Thin adapter; easy to drift if QML property names change.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/account.cpp`
- **Purpose:** Implements `org.freedesktop.impl.portal.Account` user-info request flow.
- **Important symbols/config:** Reads optional `reason`; instantiates `UserInfoDialog`; delayed reply returns `id/name/image` only on accept.
- **Dependencies/integration:** Uses `Utils::setParentWindow`, `delayReply`, `PortalResponse`.
- **Risks/study notes:** Returns `"file://"` when image empty (protocol placeholder); consumers must handle this sentinel.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/account.h`
- **Purpose:** Account portal adaptor declaration.
- **Important symbols/config:** `GetUserInformation` DBus slot with standard portal request pattern.
- **Dependencies/integration:** Instantiated in `DesktopPortal`.
- **Risks/study notes:** Straightforward ABI surface.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/appchooser.cpp`
- **Purpose:** DBus adaptor for app choosing (`ChooseApplication`, update choices, private variant).
- **Important symbols/config:** Tracks active dialogs in `m_appChooserDialogs`; supports `last_choice`, `filename/content_type`, `modal`; private path supports history and shell access flags.
- **Dependencies/integration:** Bridges DBus to `AppChooserDialog`; uses `Request` closable hooks and delayed reply.
- **Risks/study notes:** Dialog map keyed by handle path must stay in sync on all exit paths; private path watches caller DBus service and rejects when service disappears.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/appchooser.h`
- **Purpose:** Declaration for AppChooser portal adaptor.
- **Important symbols/config:** Public/private choose methods + `UpdateChoices`; internal `QMap<QString, AppChooserDialog*>`.
- **Dependencies/integration:** Used by `desktopportal.cpp`.
- **Risks/study notes:** Raw pointers rely on QObject ownership/lifecycle; map cleanup correctness is important.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/appchooserdialog.cpp`
- **Purpose:** Core app chooser models/data flow and dialog behavior.
- **Important symbols/config:** `AppChooserDialog`, `AppFilterModel`, `AppModel`, `ApplicationItem`, `AppChooserData`; mime detection job; preferred/default app resolution; Wayland activation token flow.
- **Dependencies/integration:** KDE service/mime stack (`KApplicationTrader`, `KService`, `KSycoca`, `KIO`), portal QML via exposed QObject properties.
- **Risks/study notes:** `setPreferredApps` emits `hasPreferredAppsChanged` multiple times; sorting/filtering logic is nuanced (default/last-used priority + filter relevance). Validate behavior on large app lists and changing mime DB.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/appchooserdialog.h`
- **Purpose:** Type declarations for chooser dialog and associated models/data.
- **Important symbols/config:** QML-exposed properties/signals, `QML_UNCREATABLE` guards, filter/sort APIs, inline `openFileDialog()` slot.
- **Dependencies/integration:** Shared between C++ portal code and QML `AppChooserDialog.qml`.
- **Risks/study notes:** Public mutable members in `AppChooserData` (`m_remember`, etc.) are directly property-backed; signal discipline matters.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/background.cpp`
- **Purpose:** Implements background portal app-state tracking, background-activity notifications, and autostart file management.
- **Important symbols/config:** `GetAppState`, `NotifyBackground`, `EnableAutostart`, window tracking via Wayland PlasmaWindowManagement; `NotifyResult` mapping.
- **Dependencies/integration:** Heavy Wayland/KWayland + notifications + config + desktop file writing.
- **Risks/study notes:** If Wayland window manager integration is unavailable, behavior falls back to `AllowOnce`; DBus reply lambdas are manual and must stay balanced; autostart writes unvalidated `Exec` commandline join.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/background.h`
- **Purpose:** Background portal adaptor declaration + enums/flags.
- **Important symbols/config:** `ApplicationState`, `AutostartFlag(s)`, `NotifyResult`; signal `RunningApplicationsChanged`.
- **Dependencies/integration:** Internal helpers `addWindow`/`setActiveWindow`.
- **Risks/study notes:** Contains unused-looking `m_notificationCounter`; check if legacy residue.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/clipboard.cpp`
- **Purpose:** Clipboard portal implementation over Wayland ext-data-control protocol with session mediation.
- **Important symbols/config:** Internal wrappers `DataControlManager/Offer/Source/Device`; portal slots `RequestClipboard`, `SetSelection`, `SelectionRead/Write/WriteDone`; transfer serial tracking.
- **Dependencies/integration:** Tied to `Session`, `RemoteDesktopSession`, `InputCaptureSession`, Wayland native interface, DBus FD passing.
- **Risks/study notes:** Per-session signal connections on shared `m_dataControlDevice` can accumulate; FD lifecycle correctness is critical (pending transfer cleanup on error paths and destructor).

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/clipboard.h`
- **Purpose:** Clipboard portal API declaration.
- **Important symbols/config:** DBus slots/signals for selection owner and transfer events; `Transfer` struct and pending list.
- **Dependencies/integration:** Companion to Wayland-backed implementation in `clipboard.cpp`.
- **Risks/study notes:** Declares `fetchData()` but implementation not visible in provided snippet; verify dead API or defined elsewhere.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/dbushelpers.cpp`
- **Purpose:** Serialization/deserialization operators for custom DBus structs (`Choice`, `Option`).
- **Important symbols/config:** `operator<<`/`operator>>` for `QDBusArgument`.
- **Dependencies/integration:** Used by Access/FileChooser and any portal options using choice structures.
- **Risks/study notes:** Field order is ABI-contract; changing order/types breaks interoperability.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/dbushelpers.h`
- **Purpose:** Shared DBus helper types, response enums, and delayed-reply utility.
- **Important symbols/config:** `PortalResponse`, aliases (`Shortcuts`, `OptionList`, etc.), metatype declarations, templated `delayReply(...)`.
- **Dependencies/integration:** Included broadly across portal adaptors.
- **Risks/study notes:** `delayReply` assumes sender object has `finished` signal compatible with callback; template misuse can fail at compile-time with non-standard async types.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/desktopportal.cpp`
- **Purpose:** Top-level portal object wiring all sub-portals.
- **Important symbols/config:** Always creates core portals; conditionally creates KDE-only/Wayland-dependent ones when `XDG_CURRENT_DESKTOP` is KDE; initializes Wayland integration.
- **Dependencies/integration:** Central composition root.
- **Risks/study notes:** Feature availability depends on env var string comparison and runtime platform assumptions.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/desktopportal.h`
- **Purpose:** Declaration for composition root object and owned portal adaptors.
- **Important symbols/config:** Member pointers for each portal component.
- **Dependencies/integration:** Instantiated by executable entrypoint (not shown in this chunk).
- **Risks/study notes:** Mixed const/non-const pointers reflect conditional initialization pattern.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/dynamiclauncher.cpp`
- **Purpose:** Dynamic launcher portal backend (`PrepareInstall`, `RequestInstallToken`) with icon parsing/rewriting.
- **Important symbols/config:** Typed `readOption<T>` helpers, `extractIcon`, launcher type title mapping, optional editable name/icon handling.
- **Dependencies/integration:** Uses `DynamicLauncherDialog`, `PortalIcon` DBus type, `Request` closeability, delayed replies.
- **Risks/study notes:** Hardcoded allowlist for install token; icon edit path only rewrites when icon becomes named-string and resolvable file bytes.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/dynamiclauncher.h`
- **Purpose:** Dynamic launcher portal adaptor declaration.
- **Important symbols/config:** Version property (`1`), supported launcher types bitmask, `PrepareInstall`, `RequestInstallToken`.
- **Dependencies/integration:** Bound to DBus interface `org.freedesktop.impl.portal.DynamicLauncher`.
- **Risks/study notes:** Enum/bitmask expansion requires careful compatibility handling.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/dynamiclauncherdialog.cpp`
- **Purpose:** C++ QuickDialog wrapper for dynamic launcher QML.
- **Important symbols/config:** Initializes dialog with title/name/icon/url and exposes `dialog` object to QML.
- **Dependencies/integration:** Used only by dynamic launcher portal.
- **Risks/study notes:** Property keys (`launcherName`, `launcherIcon`) must match QML expectations.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/dynamiclauncherdialog.h`
- **Purpose:** Dialog wrapper declaration with editable `name` and `icon` properties.
- **Important symbols/config:** `Q_PROPERTY` for `name`/`icon`, constructor signature.
- **Dependencies/integration:** Mutated from QML edit UI.
- **Risks/study notes:** `icon` stored as `QVariant`; downstream type checks are necessary (and present in backend).

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/email.cpp`
- **Purpose:** Implements email composition portal by launching configured mail client job.
- **Important symbols/config:** Reads addresses/cc/bcc/subject/body/attachments from options, starts `KEMailClientLauncherJob`, delayed reply returns success/error.
- **Dependencies/integration:** KDE PIM launcher job + DBus portal API.
- **Risks/study notes:** Accepts both `address` and `addresses`; no attachment validation beyond URL parsing.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/email.h`
- **Purpose:** Email portal adaptor declaration.
- **Important symbols/config:** Single `ComposeEmail` DBus slot.
- **Dependencies/integration:** Created in `DesktopPortal`.
- **Risks/study notes:** Minimal ABI surface.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/filechooser.cpp`
- **Purpose:** Large file chooser portal backend for open/save flows (desktop and mobile paths), filter translation, option widgets, and KIOFuse/document portal path handling.
- **Important symbols/config:** DBus filter serialization; `FileDialog` wrapper; `fuseRedirect`; `kioUrlFromSandboxPath`; `CreateChoiceControls`; `ExtractAcceptLabel`; `ExtractFilters`; `isMobile`.
- **Dependencies/integration:** Qt widgets/KFileWidget, KIOFuse DBus, documents portal DBus, Request closeability, MobileFileDialog.
- **Risks/study notes:** Contains synchronous DBus waits (`waitForFinished`) on UI path; complex path translation logic has many fallbacks; careful with filter normalization and save-path construction behavior.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/filechooser.h`
- **Purpose:** Declarations for file chooser portal types and helper APIs.
- **Important symbols/config:** `Filter`, `FilterList`, `OpenFile`, `SaveFile`, extraction/evaluation helpers, `MobileFileDialog*`.
- **Dependencies/integration:** Public DBus entrypoints + internal helper contracts used by implementation.
- **Risks/study notes:** Struct typedef style mirrors external protocol; keep synced with flatpak plugin expectations noted in comments.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/globalshortcuts.cpp`
- **Purpose:** Global shortcuts portal backend: session lifecycle, bind/list/configure, conflict modeling, and KGlobalAccel integration.
- **Important symbols/config:** Internal `ShortcutsModel` conflict roles and detection; `GlobalShortcutsSession` mapping to component/action names; `BindShortcuts` diffing new vs returning shortcuts.
- **Dependencies/integration:** KGlobalAccel DBus interfaces, `Session` framework, QML `GlobalShortcutsDialog`, KIO open-url job for system settings.
- **Risks/study notes:** Conflict logic/prompt semantics are subtle; deduplication by shortcut id is necessary for noisy clients; async shutdown/query flows should be tested with rapid session churn.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/globalshortcuts.h`
- **Purpose:** Type and adaptor declarations for global shortcuts portal.
- **Important symbols/config:** `ShortcutInfo` gadget, `GlobalShortcutsSession`, portal signals (`Activated`, `Deactivated`, `ShortcutsChanged`), DBus slots.
- **Dependencies/integration:** Relies on generated KGlobalAccel interface classes and base `Session`.
- **Risks/study notes:** `componentName()` derivation (`appId` or token) is key for namespace isolation; collisions would be problematic.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/inhibit.cpp`
- **Purpose:** Implements inhibit portal plus session-state monitor integration with logout/shutdown querying and lock-state propagation.
- **Important symbols/config:** Internal `SessionStateMonitorSession`, `SessionStateAdaptor` (`org.kde.SessionState`), `InhibitionRequest` RAII for Solid inhibition cookie, monitor map and pending shutdown reply handling.
- **Dependencies/integration:** Solid PowerManagement DBus, ScreenSaver DBus, Session framework, Request close notifications.
- **Risks/study notes:** Timing-sensitive async logic (`QueryEndResponse`, 1.5s timeout, extra 100ms delay workaround); correctness depends on race handling around app responses.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/inhibit.h`
- **Purpose:** Inhibit portal adaptor declaration and state enums.
- **Important symbols/config:** Portal version `3`; slots `Inhibit/CreateMonitor/QueryEndResponse`; signal `StateChanged`; internal lock/session state tracking fields.
- **Dependencies/integration:** Works with `SessionStateAdaptor` and monitor sessions defined in `.cpp`.
- **Risks/study notes:** `m_pendingCanShutDownReply` state machine is central; guard conditions prevent duplicate replies but deserve focused regression tests.

