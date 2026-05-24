# Research: sources/desktop/kwin/src/wayland/xwaylandkeyboardgrab_v1.cpp

Source group: `group-011456-a6bf72b79eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/wayland/transaction.h`
- **Purpose:** Declares atomic surface state transaction machinery (`Transaction`, `TransactionEntry`, `TransactionFence`) for deferred/apply-when-ready commits.
- **Important symbols/config:** `Transaction::add/amend/merge/commit/tryApply`, per-entry `previousTransaction/nextTransaction`, `GraphicsBufferRef`, fence FD waiting via `QSocketNotifier`.
- **Dependencies:** `SurfaceInterface`, `SurfaceState`, `core/graphicsbuffer.h`, Qt pointer/notifier types.
- **Integration role:** Coordination layer between per-surface pending state and actual application order/readiness.
- **Risks/study notes:** Header-only view; readiness logic (syncobj/dmabuf watchers, apply ordering) is in `.cpp` and should be reviewed for deadlock/starvation/discard handling.

## `sources/desktop/kwin/src/wayland/viewporter.cpp`
- **Purpose:** Implements `wp_viewporter` + per-surface `wp_viewport` protocol handling (crop/scale metadata).
- **Important symbols/config:** `s_version = 1`; `wp_viewport_set_source/destination`; reset-on-destroy writes to `SurfaceInterfacePrivate::pending`.
- **Dependencies:** `SurfaceInterface`, `SurfaceInterfacePrivate`, `SurfaceState` commit bits, generated `QtWaylandServer` classes.
- **Integration role:** Mutates pending viewport fields consumed by surface commit path.
- **Risks/study notes:** Strict bad-value checks are present; coordinate scaling uses `clientToCompositorScale()` (important for HiDPI correctness).

## `sources/desktop/kwin/src/wayland/viewporter.h`
- **Purpose:** Public QObject wrapper exposing viewporter global setup.
- **Important symbols/config:** `ViewporterInterface(Display*, QObject*)`, private `unique_ptr` d-pointer.
- **Dependencies:** `Display`, Qt object model.
- **Integration role:** API entry point used by Wayland server initialization.
- **Risks/study notes:** Minimal surface area; behavior is entirely private-side.

## `sources/desktop/kwin/src/wayland/viewporter_p.h`
- **Purpose:** Declares internal `ViewportInterface` Wayland resource object.
- **Important symbols/config:** `QPointer<SurfaceInterface> surface`; overrides for destroy/source/destination.
- **Dependencies:** generated `qwayland-server-viewporter.h`, `SurfaceInterface`.
- **Integration role:** Per-resource state bridge from protocol requests to pending surface state.
- **Risks/study notes:** Lifetime safety relies on `QPointer` and explicit cleanup in destructor.

## `sources/desktop/kwin/src/wayland/xdgactivation_v1.cpp`
- **Purpose:** Implements xdg-activation v1 token creation and activate requests.
- **Important symbols/config:** `s_version = 1`; token object tracks `serial`, `seat`, `surface`, `appId`; `CreatorFunction` called on commit; `activateRequested` signal.
- **Dependencies:** `ClientConnection`, `SeatInterface`, `SurfaceInterface`, generated xdg-activation server stubs.
- **Integration role:** Delegates trust/policy to compositor-supplied token creator, then routes activation requests upward.
- **Risks/study notes:** No in-file validation of serial/seat pairing; security policy correctness depends on external `CreatorFunction`.

## `sources/desktop/kwin/src/wayland/xdgactivation_v1.h`
- **Purpose:** Public API for xdg activation manager.
- **Important symbols/config:** `CreatorFunction` signature and `setActivationTokenCreator`, `activateRequested` signal.
- **Dependencies:** `SurfaceInterface`, `SeatInterface`, `ClientConnection`, Qt.
- **Integration role:** Contract for policy module to generate/validate activation tokens.
- **Risks/study notes:** Private ctor declaration appears unused here; check for accidental API artifacts.

## `sources/desktop/kwin/src/wayland/xdgdecoration_v1.cpp`
- **Purpose:** Implements unstable xdg-decoration manager and toplevel-decoration object.
- **Important symbols/config:** manager version `2`; one decoration per toplevel enforcement; client preferred mode tracking (`Client/Server/Undefined`).
- **Dependencies:** `XdgToplevelInterfacePrivate`, generated decoration protocol classes.
- **Integration role:** Negotiation layer for SSD/CSD preference, emits `decorationCreated` + `preferredModeChanged`.
- **Risks/study notes:** `Mode::None` is encoded as server-side on send; callers must interpret that convention consistently.

## `sources/desktop/kwin/src/wayland/xdgdecoration_v1.h`
- **Purpose:** Public compositor-side APIs for decoration manager and per-toplevel decoration.
- **Important symbols/config:** `XdgToplevelDecorationV1Interface::Mode`, `sendConfigure`, `preferredModeChanged`.
- **Dependencies:** `Display`, `XdgToplevelInterface`, Qt.
- **Integration role:** Used by window management policy to set/observe decoration mode.
- **Risks/study notes:** Protocol is unstable; mode mapping should be cross-checked with client expectations.

## `sources/desktop/kwin/src/wayland/xdgdecoration_v1_p.h`
- **Purpose:** Private protocol adapters for manager and toplevel decoration resources.
- **Important symbols/config:** resource override methods and `preferredMode` storage.
- **Dependencies:** generated unstable-v1 decoration headers.
- **Integration role:** Internal glue behind public interfaces.
- **Risks/study notes:** `toplevel` pointer is raw; lifecycle assumptions rely on higher-level object ownership.

## `sources/desktop/kwin/src/wayland/xdgdialog_v1.cpp`
- **Purpose:** Implements xdg-dialog v1 (dialog metadata over xdg_toplevel), including modal toggle.
- **Important symbols/config:** version `1`; manager keeps `QHash<XdgToplevelInterface*, XdgDialogV1Interface*>`; duplicate binding rejected.
- **Dependencies:** `XdgToplevelInterface`, generated xdg-dialog protocol classes.
- **Integration role:** Provides modal state signal (`modalChanged`) for compositor stacking/focus policy.
- **Risks/study notes:** One-dialog-per-toplevel enforced; disconnect/remove logic uses lambdas and object destruction signals.

## `sources/desktop/kwin/src/wayland/xdgdialog_v1.h`
- **Purpose:** Public wrappers for dialog manager and dialog object.
- **Important symbols/config:** `dialogForToplevel`, `dialogCreated`, `isModal`, `toplevel`.
- **Dependencies:** `Display`, `XdgToplevelInterface`, Qt.
- **Integration role:** Observer/control surface for dialog semantics in shell policy.
- **Risks/study notes:** Constructor for `XdgDialogV1Interface` is private/friend-only (manager-controlled creation).

## `sources/desktop/kwin/src/wayland/xdgforeign_v2.cpp`
- **Purpose:** Implements xdg-foreign v2 export/import and transient parent-child linkage.
- **Important symbols/config:** exporter/importer versions `1`; `XdgExportedSurface` handle via UUID; importer maintains two maps (`child->parent`, `parent->child`).
- **Dependencies:** `SurfaceInterface`, Qt signals, generated unstable v2 protocol.
- **Integration role:** Cross-client transient parenting with `transientChanged` notifications.
- **Risks/study notes:** Relation model is 1:1 in current maps (parent↔child overwrite behavior); multi-child parent semantics are not represented.

## `sources/desktop/kwin/src/wayland/xdgforeign_v2.h`
- **Purpose:** Public API for xdg-foreign service plus exported-surface wrapper.
- **Important symbols/config:** `exportSurface`, `transientFor`, `transientChanged`.
- **Dependencies:** `Display`, `SurfaceInterface`.
- **Integration role:** Lets compositor query/import-derived parenting relationships.
- **Risks/study notes:** Exported handle lifetime tied to `XdgExportedSurface` object; callsites must keep/export appropriately.

## `sources/desktop/kwin/src/wayland/xdgforeign_v2_p.h`
- **Purpose:** Private class declarations for exporter/importer/imported/exported resource objects.
- **Important symbols/config:** `QHash<QString, XdgExportedSurface*>`, parent/child relation hashes, `childChanged` signal.
- **Dependencies:** `surface_p.h`, generated unstable v2 headers.
- **Integration role:** Internal protocol state holders.
- **Risks/study notes:** Raw-pointer hash storage means correctness depends on destruction cleanup paths.

## `sources/desktop/kwin/src/wayland/xdgoutput_v1.cpp`
- **Purpose:** Implements xdg-output manager and per-output logical geometry/name/description broadcasting.
- **Important symbols/config:** manager version `3`; per-client scaling via `ClientConnection::scaleOverride`; version-dependent done semantics.
- **Dependencies:** `OutputInterface`, `LogicalOutput`, `ClientConnection`, generated xdg-output protocol.
- **Integration role:** Advertises compositor logical output layout to clients with proper protocol-version behavior.
- **Risks/study notes:** Rounding after scale override may introduce off-by-one layout diffs; update path intentionally skips removed outputs.

## `sources/desktop/kwin/src/wayland/xdgoutput_v1.h`
- **Purpose:** Public manager wrapper exposing `offer(OutputInterface*)`.
- **Important symbols/config:** d-pointer only public API.
- **Dependencies:** `Display`, `OutputInterface`, Qt.
- **Integration role:** Called by output management code when publishing outputs.
- **Risks/study notes:** No revoke API here; removal handled via output destruction connections in `.cpp`.

## `sources/desktop/kwin/src/wayland/xdgsession_v1.cpp`
- **Purpose:** Implements xdg session management v1, application sessions, toplevel sessions, and persistence backend wrappers.
- **Important symbols/config:** version `1`; takeover/replacement semantics (`markReplaced`); `XdgSessionDataV1` stores QVariantHash in `KSharedDataCache`; add/restore/remove/rename toplevel session operations.
- **Dependencies:** `XdgToplevelInterfacePrivate`, `KSharedDataCache`, `QDataStream`, generated xdg-session protocol.
- **Integration role:** Persist/restore window state identifiers across restarts and client takeover.
- **Risks/study notes:** Storage schema is opaque QVariant serialization (compatibility risk); replacement/inert session paths must be handled by callers to avoid stale writes.

## `sources/desktop/kwin/src/wayland/xdgsession_v1.h`
- **Purpose:** Public API for session storage/data plus Wayland session manager/session/toplevel-session objects.
- **Important symbols/config:** `XdgSessionStorageV1`, `XdgSessionDataV1` CRUD, `XdgApplicationSessionV1Interface`, `XdgToplevelSessionV1Interface`.
- **Dependencies:** `KSharedDataCache`, `XdgToplevelInterface`, Qt.
- **Integration role:** Formal contract used by window-management state persistence logic.
- **Risks/study notes:** Comments mention `xx_session_*` naming; verify protocol name consistency with generated headers.

## `sources/desktop/kwin/src/wayland/xdgshell.cpp`
- **Purpose:** Core xdg-shell implementation (`xdg_wm_base`, `xdg_surface`, `xdg_toplevel`, `xdg_popup`, `xdg_positioner`), including configure/ping flow and commit application.
- **Important symbols/config:** version `6`; ping timer emits delayed then timeout; strict role assignment; configure/ack state tracking; scale conversions for geometry/configure; popup placement constraints (flip/slide/resize).
- **Dependencies:** `SurfaceInterface` and `SurfaceExtension` commit framework, `SeatInterface`, `OutputInterface`, `Display`, generated xdg-shell protocol.
- **Integration role:** Central shell protocol backend that window-management logic consumes through rich Qt signals.
- **Risks/study notes:** Many protocol error branches; correctness hinges on configure-before-map enforcement and role-generation resets. Placement math is nontrivial and worth targeted tests.

## `sources/desktop/kwin/src/wayland/xdgshell.h`
- **Purpose:** Public API surface for xdg-shell objects and signals (`XdgShellInterface`, `XdgSurfaceInterface`, `XdgToplevelInterface`, `XdgPopupInterface`, `XdgPositioner`).
- **Important symbols/config:** toplevel `State/Capability` flags, configure/send APIs, lifecycle and user-action signals.
- **Dependencies:** core rect types, Qt, Wayland resource types.
- **Integration role:** Main compositor-facing interface for xdg client interaction policy.
- **Risks/study notes:** Large API with many async signals; callers should track object lifetime (`aboutToBeDestroyed`) carefully.

## `sources/desktop/kwin/src/wayland/xdgshell_p.h`
- **Purpose:** Internal private state for all xdg-shell objects and protocol resource handlers.
- **Important symbols/config:** `XdgSurfaceCommit`, `XdgToplevelCommit`, `XdgPopupCommit`; `pending` pointers bridging role-specific state into xdg_surface; ping tracking map.
- **Dependencies:** generated xdg-shell headers, `surface_p.h`, Qt containers/pointers.
- **Integration role:** Hidden implementation backbone for commit/apply/reset flows.
- **Risks/study notes:** Shared `pending` pointer reassignment between roles is delicate; invalid role/lifetime transitions are a key bug surface.

## `sources/desktop/kwin/src/wayland/xdgsystembell_v1.cpp`
- **Purpose:** Implements xdg-system-bell v1 global with ring requests.
- **Important symbols/config:** version `1`; `ring(surface)` vs generic `ring(client)` signaling.
- **Dependencies:** `ClientConnection`, `SurfaceInterface`, generated protocol stubs.
- **Integration role:** Routes bell requests to compositor policy/UI feedback layer.
- **Risks/study notes:** No rate-limit or policy checks here; expected to be handled by consumers of emitted signals.

## `sources/desktop/kwin/src/wayland/xdgsystembell_v1.h`
- **Purpose:** Public wrapper for system bell protocol endpoint.
- **Important symbols/config:** `remove()` to unpublish global; signals `ring` and `ringSurface`.
- **Dependencies:** `Display`, `ClientConnection`, `SurfaceInterface`.
- **Integration role:** Lifecycle control and event interface for bell handling.
- **Risks/study notes:** `remove()` only removes global; existing resources’ behavior depends on base class semantics.

## `sources/desktop/kwin/src/wayland/xdgtopleveldrag_v1.cpp`
- **Purpose:** Implements xdg-toplevel-drag manager/object, associating DnD data source with a target toplevel + offset.
- **Important symbols/config:** version `1`; `attach` allowed once; destroy denied with protocol error if drag still ongoing.
- **Dependencies:** `DataSourceInterface`(+private), `XdgToplevelInterface`, generated protocol.
- **Integration role:** Adds protocol path for dragging toplevel representations tied to DnD lifecycle.
- **Risks/study notes:** `attach` uses `SingleShotConnection` to clear toplevel on reset; ensure consumers handle null toplevel after resets.

## `sources/desktop/kwin/src/wayland/xdgtopleveldrag_v1.h`
- **Purpose:** Public object wrappers for toplevel-drag manager and drag instance.
- **Important symbols/config:** `toplevel()`, `offset()`, `toplevelChanged` signal.
- **Dependencies:** `DataSourceInterface`, `XdgToplevelInterface`, Qt.
- **Integration role:** Interface used by compositor drag handling logic.
- **Risks/study notes:** Header declares `dataSource()` but this snippet’s `.cpp` has no visible implementation; confirm definition exists elsewhere or is missing.

## `sources/desktop/kwin/src/wayland/xdgtoplevelicon_v1.cpp`
- **Purpose:** Implements xdg-toplevel-icon v1 manager and icon object (theme name or buffer-backed icons).
- **Important symbols/config:** version `1`; manager advertises one preferred icon size (`96`); validates buffer square-ness and readability.
- **Dependencies:** `Display::bufferForResource`, `GraphicsBufferView`, `XdgToplevelInterfacePrivate`, generated protocol.
- **Integration role:** Updates `XdgToplevelInterfacePrivate::customIcon` and emits `customIconChanged`.
- **Risks/study notes:** If icon name resolves, subsequent buffers are ignored; scale handling sets DPR directly from protocol `scale`.

## `sources/desktop/kwin/src/wayland/xdgtoplevelicon_v1.h`
- **Purpose:** Public wrapper for toplevel icon manager global.
- **Important symbols/config:** ctor/dtor only, private d-pointer.
- **Dependencies:** `Display`, Qt.
- **Integration role:** Shell extension publishing endpoint.
- **Risks/study notes:** Minimal API; behavior entirely in private implementation.

## `sources/desktop/kwin/src/wayland/xdgtopleveltag_v1.cpp`
- **Purpose:** Implements xdg_toplevel_tag manager for setting per-toplevel tag/description strings.
- **Important symbols/config:** version `1`; direct writes to `XdgToplevelInterfacePrivate::tag/description` and signal emission.
- **Dependencies:** `XdgToplevelInterfacePrivate`, generated protocol.
- **Integration role:** Metadata channel for shell/window-management UX.
- **Risks/study notes:** No validation/length checks in this layer.

## `sources/desktop/kwin/src/wayland/xdgtopleveltag_v1.h`
- **Purpose:** Public class declaration combining QObject + generated manager protocol base.
- **Important symbols/config:** overrides for destroy/set_tag/set_description.
- **Dependencies:** generated `qwayland-server-xdg-toplevel-tag-v1.h`.
- **Integration role:** Exposes protocol global class directly (no separate private d-pointer).
- **Risks/study notes:** Mixed inheritance style differs from many other wrappers; ensure consistent ownership expectations.

## `sources/desktop/kwin/src/wayland/xwaylandkeyboardgrab_v1.cpp`
- **Purpose:** Implements xwayland keyboard grab manager and grab objects.
- **Important symbols/config:** version `1`; manager stores grabs keyed by `(SurfaceInterface*, SeatInterface*)`; `hasGrab()` query.
- **Dependencies:** `SurfaceInterface`, `SeatInterface`, generated unstable protocol.
- **Integration role:** Tracks active keyboard-grab claims for Xwayland integration logic.
- **Risks/study notes:** New grab insertion overwrites same key without explicit conflict error; policy may need duplicate-handling guarantees.

## `sources/desktop/kwin/src/wayland/xwaylandkeyboardgrab_v1.h`
- **Purpose:** Public API for manager/grab wrappers.
- **Important symbols/config:** `hasGrab(surface, seat)` as only exposed query.
- **Dependencies:** `Display`, `SeatInterface`, `SurfaceInterface`.
- **Integration role:** Used by input routing to check active Xwayland grabs.
- **Risks/study notes:** No direct enumeration API; debugging may require internal instrumentation.

## `sources/desktop/kwin/src/wayland/xwaylandshell_v1.cpp`
- **Purpose:** Implements xwayland-shell v1 and per-surface serial association object.
- **Important symbols/config:** version `1`; assigns dedicated surface role `xwayland_surface_v1`; 64-bit serial set once then emits `surfaceAssociated`.
- **Dependencies:** `SurfaceInterface`, `SurfaceExtension`, generated xwayland-shell protocol.
- **Integration role:** Binds Wayland surfaces to Xwayland serial metadata for cross-stack window association.
- **Risks/study notes:** Serial validity checks exist (`!=0`, set-once). Lookup is linear over list (`findSurface`), which may matter at scale.

## `sources/desktop/kwin/src/wayland/xwaylandshell_v1.h`
- **Purpose:** Public wrappers for xwayland shell global and associated surface objects.
- **Important symbols/config:** `findSurface(uint64_t serial)`, `serial()` optional value.
- **Dependencies:** `Display`, `SurfaceInterface`, Qt/optional.
- **Integration role:** Interface for components needing serial-to-surface resolution.
- **Risks/study notes:** No map-based API exposure; relies on manager internals for performance characteristics.

## `sources/desktop/kwin/src/wayland/xxpip_v1.cpp`
- **Purpose:** Implements custom `xx_pip_v1` protocol for picture-in-picture surfaces and shell manager.
- **Important symbols/config:** version `1`; role assignment to `XXPipV1Interface::role`; commit tracks `origin` and `originRect`; move/resize requests gated on configured state.
- **Dependencies:** `XdgSurfaceInterface` + private commit machinery, `SeatInterface`, `Gravity`, generated `xx-pip-v1` protocol.
- **Integration role:** Extends xdg-surface lifecycle with PiP-specific metadata/actions and compositor configure flow.
- **Risks/study notes:** Header exposes `origin()`/`originRect()` but no implementations are visible in this snippet; verify elsewhere. Initialization path emits `initializeRequested` when not configured.

## `sources/desktop/kwin/src/wayland/xxpip_v1.h`
- **Purpose:** Public API for PiP shell global and PiP surface objects.
- **Important symbols/config:** `pipCreated`, PiP signals (`initializeRequested`, `moveRequested`, `resizeRequested`, `applicationIdChanged`), configure/close/bounds senders.
- **Dependencies:** `Display`, `XdgSurfaceInterface`, `SurfaceRole`, `SeatInterface`, `Gravity`.
- **Integration role:** Consumer-facing contract for compositor PiP policy and UI control.
- **Risks/study notes:** API promises origin getters; ensure corresponding cpp definitions are present in full source to avoid link issues.

