# Research: sources/graphics/xserver/randr/rrproviderproperty.c

Source group: `group-022517-e3f3318481f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/randr/meson.build`
- **Purpose:** Defines the RandR submodule build for Xserver.
- **Important symbols/configuration:** `srcs_randr`, `hdrs_randr`, conditional `build_xinerama` (`rrxinerama.c`), static target `libxserver_randr`, conditional header install when `build_xorg`.
- **Dependencies:** Uses shared include dir `inc` and `common_dep`.
- **Integration role:** Produces the RandR static library consumed by the Xserver build; exports public headers to SDK installs for Xorg builds.
- **Risks:** Feature skew if `build_xinerama`/`build_xorg` toggles differ across builds; header install is conditional so downstream SDK consumers may miss interfaces.
- **Study notes:** Start here to map file-level ownership and optional feature gates.

### `sources/graphics/xserver/randr/randr.c`
- **Purpose:** Core RandR extension lifecycle, per-screen init/teardown, event dispatch wiring, and change notification fanout.
- **Important symbols/configuration:** `RRInit`, `RRScreenInit`, `RRExtensionInit`, `RRTellChanged`, `RRSetChanged`, `RRResourcesChanged`, `ProcRRDispatch`/`SProcRRDispatch`, global bases `RREventBase`/`RRErrorBase`, resource types `RRClientType`/`RREventType`.
- **Dependencies:** Xserver extension framework (`AddExtension`, callback/resource APIs), RandR submodules (`RRModeInit`, `RRCrtcInit`, `RROutputInit`, `RRProviderInit`, `RRLeaseInit`, monitor/pointer helpers), screen secondary-GPU lists.
- **Integration role:** Central coordinator tying protocol handlers, per-object change bits, and event emission to clients.
- **Risks:** Heavy reliance on invariants for secondary screens/providers (several paths assume provider/private exists); lifecycle ordering is critical (close/destroy/event cleanup).
- **Study notes:** Trace the “state changed” path: object mutator -> `RRSetChanged` -> `RRTellChanged` -> `WalkTree(TellChanged)`.

### `sources/graphics/xserver/randr/randrstr.h`
- **Purpose:** Public/internal RandR core ABI header: object structs, function pointer hooks, and exported entry points.
- **Important symbols/configuration:** Interface macros (`RANDR_10/12/13_INTERFACE`), `rrScrPrivRec`, `RRCrtcRec`, `RROutputRec`, `RRProviderRec`, `RRMonitorRec`, `RRLeaseRec`, function pointer typedefs for DDX hooks.
- **Dependencies:** Xorg core headers, RandR/X11 protocol headers, Render/Picture transform types.
- **Integration role:** Contract between DIX RandR core and DDX drivers; defines extension-wide state and callable surface across RandR source files.
- **Risks:** Backward-compatibility paths (1.0/1.2/1.3) increase complexity and regression surface; function-pointer contract is broad and easy to partially implement incorrectly.
- **Study notes:** Treat `rrScrPrivRec` as the key map of driver callbacks and runtime flags.

### `sources/graphics/xserver/randr/randrstr_priv.h`
- **Purpose:** Private RandR internals shared across submodule C files.
- **Important symbols/configuration:** `ProcRandrVector`/`SProcRandrVector`, verify macros (`VERIFY_RR_*`), client-private access macros, monitor/lease internal prototypes.
- **Dependencies:** Includes `randrstr.h`; depends on X resource lookup/error conventions.
- **Integration role:** Provides common validation and shared globals for all protocol handlers and object code.
- **Risks:** Macro-based control flow returns directly on failure; misuse can hide side effects or cleanup needs.
- **Study notes:** Useful for understanding request validation patterns and internal symbol visibility.

### `sources/graphics/xserver/randr/rrcrtc.c`
- **Purpose:** CRTC object lifecycle, configuration, transforms, gamma, panning, cursor constraints, and scanout pixmap sharing.
- **Important symbols/configuration:** `RRCrtcCreate/Destroy/Notify/Set`, `RRCrtcTransformSet`, `ProcRR*` CRTC handlers, `RRComputeContiguity`, `RRConstrainCursorHarder`, scanout helpers (`rrSetupPixmapSharing`, `RRReplaceScanoutPixmap`).
- **Dependencies:** RandR mode/output/property/lease modules, pixman transforms, pointer APIs, DDX hooks in `rrScrPrivRec`.
- **Integration role:** Implements the most stateful part of RandR runtime and bridges protocol requests to driver operations.
- **Risks:** Complex GPU/secondary pixmap-sharing path with many capability checks/fallbacks; failure-path correctness is delicate; many implicit invariants around primary/secondary screens.
- **Study notes:** Separate study into three flows: config set (`ProcRRSetCrtcConfig`), transform pipeline, and shared-pixmap/PRIME sync behavior.

### `sources/graphics/xserver/randr/rrdispatch.c`
- **Purpose:** RandR request opcode dispatch table and core version/input-selection request handlers.
- **Important symbols/configuration:** `ProcRandrVector[]`, `ProcRRQueryVersion`, `ProcRRSelectInput`, `RRClientKnowsRates`.
- **Dependencies:** Protocol version helpers, window/resource lookup, event registration resources.
- **Integration role:** Front door from wire protocol minor opcodes to concrete handlers in other RandR files.
- **Risks:** Subscription bookkeeping in `ProcRRSelectInput` is pointer/resource heavy; error paths must preserve list/resource consistency.
- **Study notes:** Opcode table is the quickest way to locate request ownership by RandR version feature.

### `sources/graphics/xserver/randr/rrinfo.c`
- **Purpose:** Driver polling path (`RRGetInfo`) and legacy RandR 1.0 config translation helpers.
- **Important symbols/configuration:** `RRGetInfo`, `RRScreenSetSizeRange`, legacy helpers `RRScanOldConfig`, `RRRegisterSize`, `RRRegisterRate`, `RRSetCurrentConfig`.
- **Dependencies:** `rrGetInfo` DDX callback, CRTC/output/mode APIs, old-interface compatibility flags.
- **Integration role:** Synchronizes driver-reported state into RandR objects, then flushes via `RRTellChanged`.
- **Risks:** Legacy 1.0 emulation path adds conversion complexity and possible mode list churn/duplication pitfalls.
- **Study notes:** Important for understanding why many updates are deferred until after `rrGetInfo` returns.

### `sources/graphics/xserver/randr/rrlease.c`
- **Purpose:** RandR 1.6 lease object management and lease protocol handlers.
- **Important symbols/configuration:** `RRLeaseType`, `ProcRRCreateLease`, `ProcRRFreeLease`, `RRCrtcIsLeased`, `RROutputIsLeased`, `RRTerminateLease`, `RRLeaseChangeState`.
- **Dependencies:** Resource DB, fd passing (`WriteFdToClient`), DDX lease callbacks (`rrCreateLease`, `rrRequestLease`, `rrTerminateLease`, `rrGetLease`).
- **Integration role:** Enforces resource exclusivity and exposes DRM lease lifecycle to clients.
- **Risks:** Async lifecycle is subtle (state transitions/events vs resource deletion); error paths around fd/resource ownership are sensitive.
- **Study notes:** Track ownership transitions of `lease->id`, list membership, and driver callback boundaries.

### `sources/graphics/xserver/randr/rrmode.c`
- **Purpose:** Global mode registry, reference counting, and mode-related protocol handlers.
- **Important symbols/configuration:** `RRModeGet/Create/Destroy`, global `num_modes` + `modes[]`, `RRModesForScreen`, `ProcRRCreateMode/DestroyMode/AddOutputMode/DeleteOutputMode`.
- **Dependencies:** RandR output module, resource types, per-screen private for screen mode aggregation.
- **Integration role:** Canonical mode object layer shared by CRTCs/outputs and client-defined modes.
- **Risks:** Global mode pool means cross-screen coupling; failure-path handling around mode-array/resource creation is fragile.
- **Study notes:** Reference-count semantics are central; mode lifetime issues often appear as leaks or stale pointers.

### `sources/graphics/xserver/randr/rrmonitor.c`
- **Purpose:** RandR monitor abstraction (client-defined + auto-generated from active CRTCs), and monitor protocol requests.
- **Important symbols/configuration:** `RRMonitorMakeList`, `RRMonitorAdd/Delete`, `ProcRRGetMonitors`, `ProcRRSetMonitor`, `ProcRRDeleteMonitor`, geometry helpers.
- **Dependencies:** CRTC/output state, panning hooks, atom namespace, secondary-screen traversal.
- **Integration role:** Builds protocol-visible monitor topology independent of raw CRTC/output lists.
- **Risks:** Multi-source geometry synthesis (client monitor + active CRTCs + secondaries) is complex and easy to desync with underlying output changes.
- **Study notes:** Understand distinction between `automatic` monitors and explicit client monitors; primary monitor resolution order matters.

### `sources/graphics/xserver/randr/rroutput.c`
- **Purpose:** Output object lifecycle, mode/crtc/clone association, primary output management, and output info protocol.
- **Important symbols/configuration:** `RROutputCreate/Destroy`, `RROutputSet*` mutators, `RROutputSetNonDesktop`, `ProcRRGetOutputInfo`, `ProcRRSetOutputPrimary`, `ProcRRGetOutputPrimary`.
- **Dependencies:** Mode/property/lease modules, `RRSetChanged`/`RRTellChanged`, atom/property system.
- **Integration role:** Represents connectors/displays and drives most client-visible topology changes.
- **Risks:** Primary-output propagation across primary/secondary screens depends on strict screen relation invariants; property-driven `nonDesktop` impacts connection reporting.
- **Study notes:** Follow how output mutators trigger change bits, then event/config propagation.

### `sources/graphics/xserver/randr/rrpointer.c`
- **Purpose:** Keeps pointer position consistent with active CRTC layout and reconfiguration.
- **Important symbols/configuration:** `RRPointerMoved`, `RRPointerScreenConfigured`, `RRPointerToNearestCrtc`, `RRCrtcContainsPosition`.
- **Dependencies:** Input device iteration, cursor positioning APIs, CRTC scanout geometry.
- **Integration role:** Post-layout safety layer invoked during RandR changes to avoid pointer ending up outside valid scanout regions.
- **Risks:** Contains explicit “untested” warning path; nearest-CRTC heuristic may still produce odd pointer behavior in edge layouts.
- **Study notes:** Pair this with `rrcrtc.c` contiguity/cursor-bound logic to understand full cursor constraints.

### `sources/graphics/xserver/randr/rrproperty.c`
- **Purpose:** Output property subsystem (create/query/change/delete, pending/current state, protocol handlers, notifications).
- **Important symbols/configuration:** `RRChangeOutputProperty`, `RRConfigureOutputProperty`, `RRGetOutputProperty`, `RRPostPendingProperties`, `ProcRR*OutputProperty`.
- **Dependencies:** Atom/property infrastructure, event walk tree delivery, optional DDX property callbacks.
- **Integration role:** Generic metadata/control channel for outputs, including special handling for `non-desktop`.
- **Risks:** Property memory and format/length handling is complex; pending/current transitions require careful consistency to avoid stale or duplicate notifications.
- **Study notes:** `RRNoticePropertyChange` is a key hook where protocol property changes mutate core output semantics.

### `sources/graphics/xserver/randr/rrprovider.c`
- **Purpose:** Provider object management and RandR 1.4 provider protocol (provider discovery/info, source/sink linkage, PRIME sync property bootstrap).
- **Important symbols/configuration:** `RRProviderCreate/Destroy/Init`, `ProcRRGetProviders`, `ProcRRGetProviderInfo`, `ProcRRSetProviderOutputSource`, `ProcRRSetProviderOffloadSink`, `RRProviderAutoConfigGpuScreen`.
- **Dependencies:** Provider-property/output-property modules, secondary-screen graph, DDX provider callbacks.
- **Integration role:** Encodes multi-GPU topology and capability relationships (source output/offload, sink output/offload).
- **Risks:** Assumes provider presence on traversed screens in several paths; dynamic source/sink reconfiguration is stateful and cross-screen.
- **Study notes:** Study with `rrcrtc.c` shared-pixmap path for full PRIME/offload behavior.

### `sources/graphics/xserver/randr/rrproviderproperty.c`
- **Purpose:** Provider property subsystem parallel to output properties.
- **Important symbols/configuration:** `RRChangeProviderProperty`, `RRConfigureProviderProperty`, `RRGetProviderProperty`, `RRPostProviderPendingProperties`, `ProcRR*ProviderProperty`.
- **Dependencies:** Atom/property system, provider objects, event delivery.
- **Integration role:** Extensible metadata/control channel for provider-level features.
- **Risks:** `RRChangeProviderProperty` has fragile data-size/append-prepend logic and is easy to corrupt if wrong; code path is sensitive to integer/length correctness.
- **Study notes:** Compare side-by-side with `rrproperty.c`; differences in prepend/size handling are particularly important for audit/debug.

