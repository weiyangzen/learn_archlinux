# Research: sources/desktop/plasma-desktop/design/plasma-desktop-screen-handling

Source group: `group-011779-ffd6358ae8aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/design/CHANGELOG-4.2`
- **Purpose:** Release notes for libplasma 3.0 / KDE 4.2, capturing platform, API, shell, theme, and addon changes.
- **Important symbols/config:** `ToolTipManager`, `Context`, `Extender`, `PopupApplet`, `Corona::addOffscreenWidget`, `TryExec` in runner `.desktop`, theme assets (`widgets/*`, `dialogs/kickoff`), `plasmoidviewer` CLI flags.
- **Dependencies:** Strong Qt GraphicsView usage; KDE libs/services (`KWindowSystem`, `QDesktopWidget`, Kross, MPRIS, PowerDevil, WebKit, ksysguard, Nepomuk, KJobs).
- **Integration role:** Baseline feature map for 4.2-era plugin compatibility and behavior expectations across applets/containments/runners/dataengines.
- **Risks:** High churn (many new plugins/APIs) plus known historical crash/perf hotspots (GraphicsView focus/deletion, containment lifecycle, repaint strategy).
- **Study notes:** Track what became core API vs addon behavior; separate “design intent” from one-off plasmoid feature bullets.

### `sources/desktop/plasma-desktop/design/CHANGELOG-4.3`
- **Purpose:** Delta notes for libplasma 3.1 / KDE 4.3.
- **Important symbols/config:** `RunnerSyntax`, `RunnerContext::isValid()`, theme metadata `[Settings]` (`UseNativeWidgetStyle`, `FallbackTheme`), `ExtenderGroup`, wallpaper `configNeedsSaving`, required `X-KDE-PluginInfo-Name`.
- **Dependencies:** Adds/expands Akonadi, Nepomuk, OCS, geolocation, new tray protocol (`KNotificationItem`), conversion libs.
- **Integration role:** Matures runner UX/docs model, theme fallback semantics, and tray/jobs/notifications behavior.
- **Risks:** Theme loading can break if plugin info name mismatches directory; protocol transitions in tray increase compatibility surface.
- **Study notes:** Useful for migration checks from 4.2 because it introduces stricter metadata assumptions.

### `sources/desktop/plasma-desktop/design/CHANGELOG-4.4`
- **Purpose:** libplasma 3.2.0 / KDE SC 4.4 changes, including remote widgets and netbook shell expansion.
- **Important symbols/config:** `DataEngine::forceImmediateUpdateOfAllVisualizations`, `DataContainer::forceImmediateUpdate`, `ContainmentActions` plugins, `X-Plasma-DropMimeTypes`, `WindowEffects`, `Package::contentsHash()`, applet association API.
- **Dependencies:** Qt 4.6 animation API, KWin effects, D-Bus shell controls, networked applet/dataengine/service routing.
- **Integration role:** Introduces generic shell shared library and formalizes shell scripting/update hooks for `plasma-desktop`.
- **Risks:** Remote execution/publishing features widen security and deployment requirements; multitouch/window effects add platform variance.
- **Study notes:** Key release for “shell modularization + remote capabilities”; cross-read with `remotewidgets` and `security`.

### `sources/desktop/plasma-desktop/design/CHANGELOG-4.5`
- **Purpose:** Partial template-like notes for KDE SC 4.5 era; records a few concrete shifts.
- **Important symbols/config:** Activity manager introduction, activities-to-containments no longer 1:1, scripting config read/write on `Panel`/`Activity`, KRunner drag-drop and optional `libqalculate`.
- **Dependencies:** `liblancelot` relocation and new `liblancelot-dataengines`; JavaScript runner/dataengine extensions with file/network I/O.
- **Integration role:** Bridges desktop scripting and activity model evolution.
- **Risks:** Placeholder version fields (`3.<version>`, `4.<version>`) and sparse sections reduce reliability as canonical release record.
- **Study notes:** Treat as incomplete; validate against source commits or later docs before using for strict chronology.

### `sources/desktop/plasma-desktop/design/CHANGELOG-4.6`
- **Purpose:** Minimal release stub for KDE SC 4.6-era items.
- **Important symbols/config:** Toolbox becomes Corona-dependent plugin, `DeclarativeWidget` for QML in C++ plasmoids, activity templates, netbook newspaper generalization, new `activities` dataengine.
- **Dependencies:** QML/Declarative stack; shell plugin architecture.
- **Integration role:** Signals transition toward QML-era widget composition and more pluggable shell components.
- **Risks:** Highly incomplete changelog; many sections empty.
- **Study notes:** Use only as directional hint; not sufficient for exact API audit.

### `sources/desktop/plasma-desktop/design/CHANGELOG-template`
- **Purpose:** Skeleton for future changelog entries.
- **Important symbols/config:** Standard section structure (`libplasma`, `Desktop Shell`, `Plugins/Addons`, `KRunner`, `Platforms`).
- **Dependencies:** None runtime; process/documentation dependency.
- **Integration role:** Enforces consistent release-note taxonomy across Plasma components.
- **Risks:** If copied without filling placeholders, creates ambiguous historical artifacts.
- **Study notes:** Good reference for expected documentation coverage when authoring backfilled notes.

### `sources/desktop/plasma-desktop/design/README`
- **Purpose:** Directory-level doc explaining these are markdown design notes synced to plasma.kde.org.
- **Important symbols/config:** Links to Markdown homepage/syntax.
- **Dependencies:** Markdown tooling and website sync pipeline (implied).
- **Integration role:** Establishes docs-as-source intent and formatting expectations.
- **Risks:** External links are historical and may be stale.
- **Study notes:** Confirms these files are design/architecture notes, not guaranteed implementation truth.

### `sources/desktop/plasma-desktop/design/activities`
- **Purpose:** Concept and implementation plan for Activities as semantic work contexts.
- **Important symbols/config:** `KActivityController`, `KActivityConsumer`, `KActivityInfo`; `runtime/activitymanager` (kded); shell `Activity` and `desktopcorona` responsibilities.
- **Dependencies:** D-Bus service, KWin window association, Nepomuk metadata, containments per screen/desktop.
- **Integration role:** Defines lifecycle/UX split among KWin, Plasma shell, and activity manager service.
- **Risks:** Session restore complexity (per-process protocol, multi-activity windows), typo/informal prose indicates draft-state design.
- **Study notes:** Strong source for intent; verify “future” items against actual later behavior.

### `sources/desktop/plasma-desktop/design/containmentactions`
- **Purpose:** Plugin model for binding mouse triggers to containment actions/menus.
- **Important symbols/config:** ServiceType `Plasma/ContainmentActions`; desktop file naming `plasma-containmentactions-<plugin>.desktop`; `X-Plasma-HasConfigurationInterface`; methods `contextEvent`, `init`, config UI hooks; `setContainmentActions(trigger, plugin)`.
- **Dependencies:** Qt events, `KConfigGroup`, plugin metadata, host shell UI.
- **Integration role:** Decouples input behavior from containment implementation and standard actions.
- **Risks:** Trigger-string format coupling; runtime config UX is host-dependent and noted as needing work.
- **Study notes:** Useful contract doc for custom right-click/mouse-wheel behavior plugins.

### `sources/desktop/plasma-desktop/design/context`
- **Purpose:** High-level concept note for context dimensions: identity, environment, activities.
- **Important symbols/config:** `Context` class in libplasma scoped to containment-local context.
- **Dependencies:** Planned links to location/time/device signals; implemented dependency currently mainly activities.
- **Integration role:** Frames why activities exist and where global vs local context should live.
- **Risks:** Explicitly incomplete (“don’t grok this”), so not normative architecture.
- **Study notes:** Treat as product-thinking artifact, not API spec.

### `sources/desktop/plasma-desktop/design/dataengine`
- **Purpose:** Core architecture for read-oriented data publication to visualizations.
- **Important symbols/config:** `DataEngine`, `DataEngineManager` singleton, `DataContainer`, `NullEngine`, `connectSource`, `sourceRequestEvent`, polling semantics, `serviceForSource`.
- **Dependencies:** Plugin ServiceType `Plasma/DataEngine`, Qt signal/slot model, optional associated `Plasma::Service`.
- **Integration role:** Main reactive data backbone for applets and system UI.
- **Risks:** Over-polling/per-source churn, source lifecycle handling, LRU source limits can surprise consumers.
- **Study notes:** Critical foundational doc; understand source creation/disposal and shared-vs-unique object semantics.

### `sources/desktop/plasma-desktop/design/ideas.txt`
- **Purpose:** Informal animation and UX enhancement backlog.
- **Important symbols/config:** Mentions `Plasma::Animator`, kinetic scrolling, pulser/zoom/geo animations, per-plasmoid enhancement ideas.
- **Dependencies:** Animation framework and widget-specific implementations.
- **Integration role:** Design ideation input, not committed roadmap/spec.
- **Risks:** Outdated TODOs may conflict with shipped behavior; no ownership/status discipline except ad-hoc “done”.
- **Study notes:** Useful for historical intent around motion design priorities.

### `sources/desktop/plasma-desktop/design/notifications`
- **Purpose:** UX behavior spec for notification visualization in plasma-desktop/system tray.
- **Important symbols/config:** Notification dataengine (`org.freedesktop.Notifications`), `NotificationStack`, `NotificationScroller`, `JobsOverview`, max stack logic.
- **Dependencies:** Freedesktop notification spec, system tray widget, jobs dataengine.
- **Integration role:** Defines alert vs information channels and cohabitation with job progress UI.
- **Risks:** Ambiguities/typos (“oldest/newest?”) and TODO about moving widget out of systray imply evolving implementation.
- **Study notes:** Good behavior baseline; validate edge-case logic (replacement/timeout/dismiss sync) in code.

### `sources/desktop/plasma-desktop/design/plasma-desktop-screen-handling`
- **Purpose:** Responsibility split for screen add/remove/geometry changes.
- **Important symbols/config:** `PlasmaApp` manages views; `DesktopCorona` + `Activity` manage containments.
- **Dependencies:** Multi-screen event handling, view classes (`DesktopView`, `PanelView`).
- **Integration role:** Explains why containments persist when screens disappear.
- **Risks:** Future-work items (panel migration/containment hibernation) indicate unresolved UX/state migration.
- **Study notes:** Useful mental model for debugging “missing widgets after monitor changes”.

### `sources/desktop/plasma-desktop/design/remotewidgets`
- **Purpose:** Architecture and security model for network-published/consumed applets.
- **Important symbols/config:** `AccessManager`, `AccessAppletJob`, `AuthorizationManager`, `AuthorizationInterface`, `Applet::publish/unpublish`, private `RemoteDataEngine/RemoteService` and providers, `/etc/plasma-remotewidgets.conf`.
- **Dependencies:** D-Bus/service routing semantics, RSA credentials in KWallet, QtJolie/sodep protocol, optional future GPG trust levels.
- **Integration role:** Extends applet/dataengine/service model across machines transparently to applet code.
- **Risks:** Client/server plugin mismatch for binary applets, complex auth policy surface, historical reliance on unreleased/private QtJolie branch.
- **Study notes:** Security flow is central; pair with `security` doc for policy posture.

### `sources/desktop/plasma-desktop/design/screensaver`
- **Purpose:** Process architecture for secure screensaver with Plasma overlay.
- **Important symbols/config:** `lockprocess`, `[k|x]screensaver` binaries, `plasma-overlay`, D-Bus coordination, idle/active modes, config mode behavior.
- **Dependencies:** XEmbed for saver binaries, D-Bus IPC, authentication path in lockprocess.
- **Integration role:** Keeps lock enforcement isolated while still enabling plasmoid-based overlay UX.
- **Risks:** Plasmoid attack/mischief surface on lock screen; correctness depends on strict event filtering and fail-safe behavior.
- **Study notes:** Explicitly security-oriented design; important for threat modeling and crash recovery behavior.

### `sources/desktop/plasma-desktop/design/security`
- **Purpose:** Security model for Plasma applets, especially constrained shells like screensaver.
- **Important symbols/config:** Security modes (co-operative/trust-based/enforced), `X-Plasma-Requires-<feature>` with `Required/Unused/Optional`, `hasAuthorization`, category exclusion, config locking.
- **Dependencies:** Accurate plugin metadata, scripting API restrictions, potential `KAuthorized` hooks.
- **Integration role:** Defines policy contract between shell, applet metadata, and runtime authorization checks.
- **Risks:** Co-operative model relies on developer honesty/completeness; undocumented constraints default behavior was transitional.
- **Study notes:** Crucial for legacy security assumptions; verify whether enforced controls were fully implemented.

### `sources/desktop/plasma-desktop/design/standardEffects`
- **Purpose:** Tiny catalog of standard graphical effects.
- **Important symbols/config:** `CrossFade` (source/destination image + timelapse), `Spin` (source/destination `QGraphicsItem`).
- **Dependencies:** Graphics item/image rendering stack.
- **Integration role:** Early shared vocabulary for reusable visual effects.
- **Risks:** Very incomplete; not a full API reference.
- **Study notes:** Treat as conceptual stub, likely superseded by later animator docs/code.

### `sources/desktop/plasma-desktop/design/systemtraywidget`
- **Purpose:** Internal architecture of system tray widget split into core, protocol adapters, and UI.
- **Important symbols/config:** Core entities `Task`, `Notification`, `Job`; `Protocol`; central `Manager`; `ExtenderTask`; protocol implementations (`DBusSystemTrayProtocol`, `FdoProtocol`, `JobsProtocol`, `NotificationsProtocol`, `PlasmoidProtocol`).
- **Dependencies:** D-Bus StatusNotifier stack, XEmbed FDO tray, DataEngines for jobs/notifications.
- **Integration role:** Unifies heterogeneous tray sources into one UI model and supports multi-host task widget mapping.
- **Risks:** XEmbed limitation (single-widget viability), incomplete `PlasmoidProtocol`, typo-level doc quality.
- **Study notes:** Excellent map for where tray behavior bugs likely originate (protocol vs manager vs UI).

### `sources/desktop/plasma-desktop/design/tooltips`
- **Purpose:** Design/API notes for consistent extended tooltips in libplasma.
- **Important symbols/config:** `ToolTipManager`, `ToolTipContent`, `registerWidget`, `unregisterWidget`, hooks `toolTipAboutToShow` / `toolTipHidden`, internal `ToolTip` class.
- **Dependencies:** QWidget/QGraphicsWidget hover events, Plasma theme rendering.
- **Integration role:** Centralized tooltip lifecycle and styling across widgets.
- **Risks:** Event-filter interactions can suppress tooltip behavior if other filters consume hover events.
- **Study notes:** Watch multiple spelling typos (`ToolTipManger` etc.); semantics still clear.

### `sources/desktop/plasma-desktop/design/wallpaper`
- **Purpose:** Plugin contract for rendering containment backgrounds.
- **Important symbols/config:** ServiceType `Plasma/Wallpaper`; desktop file naming `plasma-wallpaper-<plugin>.desktop`; `Actions=` with `Desktop Action`; `X-Plasma-FormFactors`; `setWallpaper`, `setDrawWallpaper(false)`, `update(QRectF)`, `paint(QPainter, exposedArea)`.
- **Dependencies:** Plugin metadata/KPluginInfo, containment painting pipeline.
- **Integration role:** Standardizes wallpaper selection, painting, and optional configuration UI embedding.
- **Risks:** Repaint-performance sensitivity if exposed area usage is poor; mode/action metadata must stay consistent.
- **Study notes:** Strong reference for writing custom wallpapers and host integration points.

### `sources/desktop/plasma-desktop/design/widgets`
- **Purpose:** Philosophy and API pattern for Plasma wrapper widgets over Qt widgets.
- **Important symbols/config:** Standard properties (`parent`, `text`, `image`, `stylesheet`, `nativeWidget`), lightweight API additions per widget, `make_widget.sh` generator.
- **Dependencies:** `QGraphicsProxyWidget`, Qt stylesheets, optional direct native widget access.
- **Integration role:** Lowers applet-authoring barrier while preserving safe/simple scripting surface.
- **Risks:** Overuse of `nativeWidget()` can bypass simplicity/safety intent; look-and-feel consistency split between QStyle and custom paint paths.
- **Study notes:** Foundational for understanding why Plasma widgets are wrappers, not full custom toolkit replacements.

