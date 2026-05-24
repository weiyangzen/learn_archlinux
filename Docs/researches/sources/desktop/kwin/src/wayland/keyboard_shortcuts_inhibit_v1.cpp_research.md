# Research: sources/desktop/kwin/src/wayland/keyboard_shortcuts_inhibit_v1.cpp

Source group: `group-011453-ae3e26fe513b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/wayland/inputmethod_v1.h`
- Purpose: Declares Wayland `input_method_unstable_v1` server-side interfaces for IME context, input panel surfaces, and keyboard grab.
- Important symbols/config: `InputMethodV1Interface`, `InputMethodContextV1Interface`, `InputPanelV1Interface`, `InputPanelSurfaceV1Interface`, `InputMethodGrabV1`; IME lifecycle via `sendActivate()/sendDeactivate()`.
- Dependencies: `Display`, `SurfaceInterface`, `OutputInterface`, `KeyboardKeyState`, `TextInputContentHints/Purpose`, private PIMPL classes.
- Integration role: Contract layer used by compositor input/text stack to expose IME activation, surrounding text, preedit/commit flow, and virtual keyboard panel placement.
- Risks: Header-only view; behavior depends on private impl. Signal-heavy API can mis-sequence serial/state if callers are inconsistent.
- Study notes: Pair with corresponding `.cpp`/private classes and `textinput`/`seat` handling to map full IME event ordering.

### `sources/desktop/kwin/src/wayland/keyboard.cpp`
- Purpose: Implements `wl_keyboard` server behavior (focus enter/leave, key/modifier delivery, keymap/repeat info).
- Important symbols/config: `KeyboardInterfacePrivate::pressedKeys`, `modifiers`, `keyRepeat`; protocol version gates (`WL_KEYBOARD_*_SINCE_VERSION`); shared sealed keymap `RamFile`.
- Dependencies: `SeatInterface`, `Display::nextSerial()`, `SurfaceInterface`, `ClientConnection`, QtWayland generated base.
- Integration role: Core keyboard event fanout from seat/input pipeline to bound client resources, including compatibility for repeated key state.
- Risks: Focus transitions and surface destruction paths are sensitive; repeated-key compatibility split (old vs new clients) can diverge behavior.
- Study notes: Trace from `SeatInterface` callers (`setFocusedSurface`, `sendKey`, `sendModifiers`) to validate serial/timestamp consistency.

### `sources/desktop/kwin/src/wayland/keyboard.h`
- Purpose: Public API for `KeyboardInterface`.
- Important symbols/config: Focus query, repeat getters/setters, key/modifier send APIs, `clientUseCompositorRepetition()`.
- Dependencies: `KeyboardKeyState`, `SeatInterface`, `ClientConnection`, private impl.
- Integration role: Narrow façade used by seat internals and other compositor components to drive keyboard protocol state.
- Risks: Most mutators are private/friend-only; misuse is constrained but coupling to `SeatInterface` is high.
- Study notes: Read with `keyboard_p.h` for actual state model.

### `sources/desktop/kwin/src/wayland/keyboard_p.h`
- Purpose: Internal `wl_keyboard` private class and state container.
- Important symbols/config: `KeyboardInterfacePrivate` extends `QtWaylandServer::wl_keyboard`; stores focused surface, pressed keys, modifier focus override, keymap, repeat settings.
- Dependencies: `RamFile`, Wayland server headers, Qt containers.
- Integration role: Implements protocol callbacks and reusable send helpers consumed by `keyboard.cpp`.
- Risks: Shared mutable state (`pressedKeys`, modifiers serial) must stay coherent across focus and per-client sends.
- Study notes: Key function to inspect is `updateKey()` semantics for `Pressed/Released/Repeated`.

### `sources/desktop/kwin/src/wayland/keyboard_shortcuts_inhibit_v1.cpp`
- Purpose: Implements unstable keyboard shortcuts inhibition protocol.
- Important symbols/config: Manager `zwp_keyboard_shortcuts_inhibit_manager_v1` and per-(surface,seat) inhibitor map; version `1`.
- Dependencies: `Display`, `SeatInterface`, `SurfaceInterface`, QtWayland generated protocol.
- Integration role: Lets clients request suppression of compositor/global shortcuts while a specific surface+seat is active.
- Risks: Inhibitor map lifecycle relies on destroy callbacks; missing external policy checks could over-grant inhibition if not gated elsewhere.
- Study notes: Manager enforces uniqueness per `(surface, seat)` and sends protocol error `already_inhibited` on duplicates.

### `sources/desktop/kwin/src/wayland/keyboard_shortcuts_inhibit_v1.h`
- Purpose: Public declarations for inhibitor and manager interfaces.
- Important symbols/config: `findInhibitor(surface, seat)`, `inhibitorCreated` signal, `setActive()/isActive()`.
- Dependencies: `seat.h`, `surface.h`, `Display`.
- Integration role: API consumed by policy/input layers to observe and apply inhibition state.
- Risks: Typoed comment (“shortucts”) only docs-level; functional behavior is in `.cpp`.
- Study notes: Activation signaling (`active/inactive`) is explicit and not automatic from focus changes in this file.

### `sources/desktop/kwin/src/wayland/keystate.cpp`
- Purpose: Implements KDE `org_kde_kwin_keystate` protocol for querying lock/modifier states.
- Important symbols/config: Version `5`; `fetchStates` sends lock/latched/depressed states, with version-gated `state_pressed`.
- Dependencies: Global `input()`, `KeyboardInputRedirection`, `Xkb` modifier and LED state.
- Integration role: Exposes compositor keyboard state to interested clients and pushes updates on LED/modifier changes.
- Risks: Reliance on global input singleton and version gating; state interpretation may differ for virtual modifiers (ScrollLock special handling).
- Study notes: Good entry for understanding XKB state projection into Wayland/KDE protocol enums.

### `sources/desktop/kwin/src/wayland/keystate.h`
- Purpose: Minimal public wrapper for key-state protocol global.
- Important symbols/config: `KeyStateInterface(Display*)` with private impl.
- Dependencies: `Display`, QObject.
- Integration role: Registration object only; logic resides in private class in `.cpp`.
- Risks: None obvious in header.
- Study notes: Use with `.cpp` to see update triggers and event granularity.

### `sources/desktop/kwin/src/wayland/layershell_v1.cpp`
- Purpose: Full server implementation of `zwlr_layer_shell_v1` and `zwlr_layer_surface_v1`.
- Important symbols/config: Global version `5`; role enforcement via `LayerSurfaceV1Interface::role()`; commit-state machine with `pending`/`state`, configure serial queue, validation checks.
- Dependencies: `Display`, `SurfaceInterface`, `OutputInterface`, `XdgPopupInterface`, `SurfaceExtension`.
- Integration role: Provides panels/notifications/etc. layer-surface semantics, configure/ack cycle, placement hints (anchors/margins/exclusive zone).
- Risks: Complex commit validation path; protocol errors for invalid anchor/size/exclusive edge. Reset behavior on unmap requires careful compositor handling.
- Study notes: `apply()` is the core; track checks before state mutation and emitted change signals.

### `sources/desktop/kwin/src/wayland/layershell_v1.h`
- Purpose: Public API for layer shell global and per-surface wrapper.
- Important symbols/config: `Layer` enum, geometry/focus/exclusive getters, `sendConfigure()`, `sendClosed()`, change signals.
- Dependencies: `Display`, `SurfaceInterface`, `OutputInterface`, `SurfaceRole`.
- Integration role: Surface metadata/configure interface used by scene/layout code.
- Risks: API assumes caller respects configure/ack lifecycle.
- Study notes: Match each getter to `LayerSurfaceV1State` in `.cpp` for exact semantics.

### `sources/desktop/kwin/src/wayland/linux_drm_syncobj_v1.cpp`
- Purpose: Implements explicit sync protocol `wp_linux_drm_syncobj_*_v1` for timelines and per-surface acquire/release points.
- Important symbols/config: Manager version `1`; `import_timeline` via `drmSyncobjFDToHandle`; surface-side `maybeEmitProtocolErrors()` validation.
- Dependencies: DRM (`xf86drm.h`), `DrmDevice`, `SyncTimeline`, `SurfaceInterfacePrivate`, transactions/surface pending state.
- Integration role: Bridges client explicit sync primitives into KWin’s surface commit pipeline.
- Risks: Protocol correctness depends on commit-time validation; inert timeline path after global removal avoids client crash but may mask behavior.
- Study notes: `maybeEmitProtocolErrors()` is critical for enforceable invariants (acquire/release presence, ordering, dmabuf-only).

### `sources/desktop/kwin/src/wayland/linux_drm_syncobj_v1.h`
- Purpose: Declarations for syncobj manager and per-surface object.
- Important symbols/config: `LinuxDrmSyncObjV1Interface::remove()`, `LinuxDrmSyncObjSurfaceV1::maybeEmitProtocolErrors()`.
- Dependencies: QtWayland generated syncobj header, `DrmDevice`, `SurfaceInterface`.
- Integration role: Entry points used by display/backend setup and surface commit path.
- Risks: Surface object keeps `QPointer`; null surface path must be handled everywhere (done in `.cpp`).
- Study notes: Pair with `_p.h` for timeline object details.

### `sources/desktop/kwin/src/wayland/linux_drm_syncobj_v1_p.h`
- Purpose: Private declaration for timeline resource wrapper.
- Important symbols/config: `LinuxDrmSyncObjTimelineV1` owning `shared_ptr<SyncTimeline>`; `timeline()` may return `nullptr` (inert resource).
- Dependencies: Public syncobj header, QtWayland server base.
- Integration role: Resource indirection used by surface acquire/release setters.
- Risks: Callers must handle null timeline (done in `.cpp`).
- Study notes: Inert-resource design is deliberate compatibility behavior during global removal.

### `sources/desktop/kwin/src/wayland/linuxdmabufv1clientbuffer.cpp`
- Purpose: Implements Linux dmabuf v1 protocol: params parsing, buffer import/test, feedback/tranche distribution, and wl_buffer backing object.
- Important symbols/config: Protocol version `5`; legacy format/modifier advertisement vs feedback objects; `LinuxDmaBufParamsV1::test()` validation; `LinuxDmaBufV1FormatTable` sealed `RamFile`.
- Dependencies: `RenderBackend`, `GpuManager`, `DrmDevice`, `SurfaceInterfacePrivate`, DRM modifier constants, Wayland.
- Integration role: Primary dmabuf client-buffer ingestion path and capability negotiation channel per client/surface.
- Risks: Many protocol error branches; per-plane modifier consistency and fd size checks are strict. Runtime behavior depends on render backend import tests.
- Study notes: Focus on `zwp_linux_buffer_params_v1_create(_immed)` and feedback `send()` for compatibility/perf behavior.

### `sources/desktop/kwin/src/wayland/linuxdmabufv1clientbuffer.h`
- Purpose: Public declarations for dmabuf integration and feedback API.
- Important symbols/config: `LinuxDmaBufV1Feedback::Tranche` (device/flags/format table), integration `setSupportedFormatsWithModifiers()`, `mainDevice(client)`.
- Dependencies: `FormatModifierMap`, `GraphicsBuffer`, Wayland types.
- Integration role: Used by backend/compositor to publish supported formats and per-output scanout preferences.
- Risks: `mainDevice()` asserts presence; call order must ensure client binding first.
- Study notes: Tranche ordering encodes preference priority.

### `sources/desktop/kwin/src/wayland/linuxdmabufv1clientbuffer_p.h`
- Purpose: Private classes for dmabuf protocol implementation.
- Important symbols/config: `LinuxDmaBufV1ClientBufferIntegrationPrivate`, `LinuxDmaBufParamsV1`, `LinuxDmaBufV1ClientBuffer`, `LinuxDmaBufV1FeedbackPrivate`, `LinuxDmaBufV1FormatTable`.
- Dependencies: `RamFile`, QtWayland dmabuf headers, drm_fourcc.
- Integration role: Internal data model for client bindings, params lifetime, resource maps, and feedback delivery.
- Risks: Manual protocol object lifetimes (`delete this` destroy handlers); state flags like `m_isUsed` enforce one-shot params semantics.
- Study notes: Useful map of where mutable protocol state is stored vs exposed.

### `sources/desktop/kwin/src/wayland/lockscreen_overlay_v1.cpp`
- Purpose: Implements KDE lockscreen overlay protocol global.
- Important symbols/config: Version `1`; request handler `allow(surface)` rejects already mapped surfaces.
- Dependencies: `Display`, `SurfaceInterface`, QtWayland generated header.
- Integration role: Lets trusted client request a surface be allowed as lockscreen overlay; compositor decides via signal.
- Risks: Access-control not in this file; security depends on who may bind protocol.
- Study notes: Emits `allowRequested(surface)` only if initial unmapped-state requirement passes.

### `sources/desktop/kwin/src/wayland/lockscreen_overlay_v1.h`
- Purpose: Public interface for lockscreen overlay global.
- Important symbols/config: `allowRequested(SurfaceInterface*)` signal.
- Dependencies: `Display`, QObject.
- Integration role: Hook point for lockscreen policy component.
- Risks: None in declaration; policy enforcement external.
- Study notes: Private ctor overload appears unused in shown code, likely legacy/internal pattern.

### `sources/desktop/kwin/src/wayland/output.cpp`
- Purpose: Implements core Wayland `wl_output` global/resource behavior.
- Important symbols/config: Global version `4`; per-resource send of geometry/mode/scale/name/description; batched `done` via zero-interval `QTimer`.
- Dependencies: `LogicalOutput`/`BackendOutput`, `DisplayPrivate`, `ClientConnection`, transform/subpixel mapping helpers.
- Integration role: Canonical display descriptor for clients; updates propagated from `LogicalOutput` signals.
- Risks: Lifetime ordering around global removal and handle disconnects; correctness depends on emitting `done` after grouped property updates.
- Study notes: Compare with richer KDE output-device protocol for mutable/configurable properties.

### `sources/desktop/kwin/src/wayland/output.h`
- Purpose: Public API wrapper for `wl_output`.
- Important symbols/config: `remove()`, `scheduleDone()`, `done(client)`, `clientResources()`, `bound` signal.
- Dependencies: `LogicalOutput`, `Display`, Wayland resource types.
- Integration role: Used by display management internals and features that need client-bound output resources.
- Risks: Callers must avoid using after `isRemoved()`.
- Study notes: `bound` signal is useful for client-specific extension hookup.

### `sources/desktop/kwin/src/wayland/output_order_v1.cpp`
- Purpose: Implements KDE output-order protocol publishing ordered output names.
- Important symbols/config: Version `1`; `setOutputOrder()` pushes list and `done`.
- Dependencies: `Display`, `LogicalOutput`, QtWayland generated protocol.
- Integration role: Communicates compositor-defined output ordering to clients (e.g., UI ordering).
- Risks: Uses output names as identity; placeholder outputs skipped.
- Study notes: Very small protocol: list replay on bind and updates.

### `sources/desktop/kwin/src/wayland/output_order_v1.h`
- Purpose: Declaration for output-order global wrapper.
- Important symbols/config: `setOutputOrder(const QList<LogicalOutput*>&)`.
- Dependencies: `Display`, `LogicalOutput`.
- Integration role: API surface for output management code to publish order.
- Risks: Minimal.
- Study notes: No signals; write-only outward protocol object.

### `sources/desktop/kwin/src/wayland/outputdevice_v2.cpp`
- Purpose: Implements KDE output-device-v2 registry + per-output/per-mode resources with large capability/state surface.
- Important symbols/config: Registry version `23`; exhaustive send/update methods for geometry, modes, HDR/WCG, ICC, brightness, VRR, RGB range, EDR, ABM, etc.; batched `done`.
- Dependencies: `BackendOutput`, `OutputMode`, `Display`, QtWayland generated protocol, timers.
- Integration role: Rich descriptive protocol consumed by output-management clients (e.g., settings UIs) and paired with outputmanagement apply path.
- Risks: High complexity and version-gated fields; type/unit conversions (`*10'000`, rounding) can introduce subtle mismatch.
- Study notes: `update*()` methods mirror `BackendOutput` signals one-to-one; useful for tracing property propagation.

### `sources/desktop/kwin/src/wayland/outputdevice_v2.h`
- Purpose: Public declarations for output device registry/device/mode wrappers.
- Important symbols/config: `OutputDeviceRegistryV2::offer/withdraw`, `OutputDeviceV2Interface::offer(...)`, static `get(wl_resource*)`.
- Dependencies: `BackendOutput`, `OutputMode`, Wayland types.
- Integration role: Bridges backend outputs into protocol objects and allows per-client announcement.
- Risks: Template `offer` creates resources directly; caller must pass correct version/context.
- Study notes: Private `update*` set indicates event-driven synchronization model.

### `sources/desktop/kwin/src/wayland/outputmanagement_v2.cpp`
- Purpose: Implements KDE output-management-v2 configuration protocol, including mutable configuration objects and custom mode lists.
- Important symbols/config: Global version `21`; `OutputConfigurationV2Interface` accumulates `OutputConfiguration` changes; apply-time validation + failure reasons; `OutputModeListV2` for custom modes.
- Dependencies: `OutputDeviceV2Interface`, `OutputBackend`, `Workspace::applyOutputConfiguration`, `IccProfile`, i18n.
- Integration role: Client control plane to change output topology and advanced settings exposed by outputdevice_v2.
- Risks: Many validation paths; stale config invalidated on output add/remove; failure semantics depend on backend driver responses/timeouts.
- Study notes: `kde_output_configuration_v2_apply()` is key: checks all-disabled, positions, replication loops, custom mode sanity, then delegates to workspace/backend.

### `sources/desktop/kwin/src/wayland/outputmanagement_v2.h`
- Purpose: Public wrapper declaration for output-management global.
- Important symbols/config: Constructor/destructor only, private impl.
- Dependencies: `Display`.
- Integration role: Instantiated to expose management protocol; logic all private.
- Risks: None in header.
- Study notes: Requires reading `.cpp` to understand protocol capabilities and constraints.

### `sources/desktop/kwin/src/wayland/plasmashell.cpp`
- Purpose: Implements KDE Plasma shell protocol for Plasma-specific surface metadata/behavior.
- Important symbols/config: Global version `8`; static list `s_shellSurfaces`; per-surface role/panel behavior/skip flags/position/open-under-cursor; role and panel auto-hide request signals.
- Dependencies: `Display`, `SurfaceInterface`, `SurfaceExtension`, QtWayland plasma shell protocol.
- Integration role: Adds Plasma-desktop semantics beyond generic shell roles (panel behavior, taskbar/switcher visibility hints).
- Risks: `set_output` TODO unimplemented; static global list lookup may become scaling/cleanup concern.
- Study notes: Commit-applied property currently only global position; other properties apply immediately on request.

### `sources/desktop/kwin/src/wayland/plasmashell.h`
- Purpose: Public API for Plasma shell global and per-surface metadata object.
- Important symbols/config: `Role`, deprecated `PanelBehavior`, skip flags, auto-hide notify helpers, `panelTakesFocus`.
- Dependencies: `Display`, `SurfaceInterface`, Wayland resource type.
- Integration role: Consumed by compositor window-management policy to classify/place Plasma surfaces.
- Risks: Powerful protocol (absolute positioning hints) needs access control outside this class.
- Study notes: Signals map closely to protocol requests and should drive policy code, not auto-apply blindly.

### `sources/desktop/kwin/src/wayland/plasmavirtualdesktop.cpp`
- Purpose: Implements KDE Plasma virtual desktop management + per-desktop objects.
- Important symbols/config: Version `4`; management tracks desktop list/rows and emits create/remove requests; desktop object tracks id/name/position/active and active outputs.
- Dependencies: `Display`, QtWayland plasma virtual desktop protocol, `quirks::truncate`.
- Integration role: Synchronization layer between compositor virtual-desktop model and clients.
- Risks: `leaveOutput()` updates set but does not emit `output_left` in shown code (may be protocol/version design or missing behavior); lifecycle sends `removed` on destructor.
- Study notes: Management does not directly activate/deactivate desktops on client request; it emits signals for policy decision.

### `sources/desktop/kwin/src/wayland/plasmavirtualdesktop.h`
- Purpose: Public declarations for virtual desktop management and desktop objects.
- Important symbols/config: Creation/removal APIs, per-desktop state mutators, signals for client requests.
- Dependencies: `Display`, QObject.
- Integration role: API surface for workspace/virtual-desktop controller to mirror state into protocol.
- Risks: Mutual exclusivity of active desktops is caller responsibility.
- Study notes: `scheduleDone()` batches management updates; per-desktop `sendDone()` marks desktop state synchronization completion.

