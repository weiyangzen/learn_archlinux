# Research: sources/desktop/kwin/src/wayland/singlepixelbuffer.cpp

Source group: `group-011455-b42f386011f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/wayland/shadow.cpp`
- **Purpose:** Implements KDE-specific `org_kde_kwin_shadow(_manager)` Wayland protocol handling for per-surface 8-slice shadows plus offsets.
- **Important symbols/config:** `s_version=2`; `ShadowManagerInterfacePrivate::{create,unset}`; `ShadowInterfacePrivate::Commit` flags and pending/current shadow buffers; offset scaling via `surface->clientToCompositorScale()`.
- **Dependencies:** `Display::bufferForResource`, `SurfaceInterface` / `SurfaceInterfacePrivate`, `GraphicsBuffer`, generated `qwayland-server-shadow.h`.
- **Integration role:** On create/unset it updates `SurfaceState::shadow` through `SurfaceInterfacePrivate::setShadow`; surface commit machinery later emits `shadowChanged`.
- **Risks:** No explicit buffer-null validation beyond `Display::bufferForResource`; commit just swaps pointers. Protocol error string has double-space typo (`"Invalid  surface"`). Lifetime depends on wl_resource destroy callbacks.
- **Study notes:** Compare with `surface.cpp` `Field::Shadow` handling to see when shadow changes become visible.

## `sources/desktop/kwin/src/wayland/shadow.h`
- **Purpose:** Public API declarations for shadow manager and shadow object.
- **Important symbols/config:** `ShadowManagerInterface`, `ShadowInterface` getters for 8 edges/corners and `offset()`, private ctor with manager friendship.
- **Dependencies:** Forward-declared `Display`, `SurfaceInterface`, `GraphicsBuffer`, `wl_resource`; `QObject` and `QMarginsF`.
- **Integration role:** Exposes shadow state to other compositor components after protocol parsing in `.cpp`.
- **Risks:** Read-only API; correctness depends on internal `ShadowInterfacePrivate`.
- **Study notes:** Consumers should treat returned `GraphicsBuffer*` as non-owning snapshots.

## `sources/desktop/kwin/src/wayland/shmclientbuffer.cpp`
- **Purpose:** Implements `wl_shm` server side: shared-memory pools, shm buffers, optional udmabuf export, mapping/unmapping, and SIGBUS resilience.
- **Important symbols/config:** `s_version=2`; `s_formats` advertised formats; `ShmPool` bounds/stride checks; `ShmClientBuffer`; SIGBUS globals (`s_accessedBuffers`, `prevSigbusAction`); Linux DMA_BUF sync ioctls.
- **Dependencies:** `FormatInfo`, `GpuManager`, `MemoryMap`, `FileDescriptor`, Wayland `wl_shm`/`wl_buffer`, Linux headers (`dma-buf`, `ioctl`, `mmap`, `sigaction`).
- **Integration role:** Core software-buffer path used when clients attach shm buffers; can provide `DmaBufAttributes` for GPU import flow.
- **Risks:** Global lock-free linked list for active mappings can be concurrency-sensitive; SIGBUS handler complexity is high; relies on correct pool size/offset validation and robust fd behavior.
- **Study notes:** Review map/unmap lifecycle with `GraphicsBuffer::referenced/released` callbacks and DMA_BUF START/END sync semantics.

## `sources/desktop/kwin/src/wayland/shmclientbuffer.h`
- **Purpose:** Public entry point for shm buffer integration object.
- **Important symbols/config:** `ShmClientBufferIntegration(Display*)`.
- **Dependencies:** `QObject`, forward-declared private impl.
- **Integration role:** Global object created by display setup to expose `wl_shm` protocol.
- **Risks:** Minimal wrapper; behavior is entirely in private implementation.
- **Study notes:** See `_p.h`/`.cpp` for real protocol logic.

## `sources/desktop/kwin/src/wayland/shmclientbuffer_p.h`
- **Purpose:** Private protocol and buffer class declarations for shm path.
- **Important symbols/config:** `ShmClientBufferIntegrationPrivate : wl_shm`; `ShmPool : wl_shm_pool`; `ShmAccess` tracking; `ShmClientBuffer : GraphicsBuffer`.
- **Dependencies:** `graphicsbuffer.h`, `memorymap.h`, `filedescriptor.h`, generated `qwayland-server-wayland.h`.
- **Integration role:** Defines server-side objects instantiated by `wl_shm.create_pool` and `wl_shm_pool.create_buffer`.
- **Risks:** Manual refcount in `ShmPool`; optional `m_shmAccess` and linked-list bookkeeping must stay balanced.
- **Study notes:** Pair every `map()` with `unmap()` path to avoid stale `ShmAccess` chain entries.

## `sources/desktop/kwin/src/wayland/singlepixelbuffer.cpp`
- **Purpose:** Implements `wp_single_pixel_buffer_manager_v1` and 1x1 immutable buffer objects.
- **Important symbols/config:** `s_version=1`; `SinglePixelBufferManagerV1::create_u32_rgba_buffer`; `SinglePixelClientBuffer` stores `SinglePixelAttributes` and prepacked ARGB8888 value.
- **Dependencies:** `Display`, `GraphicsBuffer`, Wayland `wl_buffer_interface`, Qt `qRgba`, DRM format include.
- **Integration role:** Lightweight protocol path for solid-color buffers (common in protocol optimizations and placeholders).
- **Risks:** `map(Write)` intentionally rejected; only read map returns pointer to internal `uint32_t`.
- **Study notes:** Alpha-channel detection is based on raw 32-bit alpha field being all-ones (`UINT32_MAX`) or not.

## `sources/desktop/kwin/src/wayland/singlepixelbuffer.h`
- **Purpose:** Declarations for single-pixel manager and buffer classes.
- **Important symbols/config:** `SinglePixelBufferManagerV1` protocol overrides; `SinglePixelClientBuffer` overrides `map/size/hasAlphaChannel/singlePixelAttributes`.
- **Dependencies:** `GraphicsBuffer`, generated `qwayland-server-single-pixel-buffer-v1.h`.
- **Integration role:** Exposes tiny buffer type through same `GraphicsBuffer` abstraction as other buffer backends.
- **Risks:** No `unmap()` override because mapping is trivial/in-memory.
- **Study notes:** Useful contrast with shm and dmabuf paths for minimum buffer implementation.

## `sources/desktop/kwin/src/wayland/slide.cpp`
- **Purpose:** Implements KDE slide-on-show-hide surface extension (`org_kde_kwin_slide`).
- **Important symbols/config:** `s_version=1`; manager create/unset; `SlideInterfacePrivate` keeps pending/current `Location` and `offset`, applied on `commit`.
- **Dependencies:** `SurfaceInterfacePrivate::setSlide`, generated `qwayland-server-slide.h`.
- **Integration role:** Writes slide state into `SurfaceState::slide`; `surface.cpp` emits `slideOnShowHideChanged` on apply.
- **Risks:** No enum value validation in `set_location`; protocol misuse could set unknown numeric values.
- **Study notes:** `SlideManagerInterface::remove()` calls `globalRemove()` to withdraw global while preserving existing resources.

## `sources/desktop/kwin/src/wayland/slide.h`
- **Purpose:** Public declarations for slide manager and per-surface slide object.
- **Important symbols/config:** `SlideInterface::Location` enum and accessors `location()/offset()`.
- **Dependencies:** `QObject`, `Display`, `wl_resource`.
- **Integration role:** API surface consumed by compositor effects/placement logic.
- **Risks:** Enum comments include a likely typo (`Right` comment says bottom edge).
- **Study notes:** Like shadow, object is constructed only by manager (friend private class).

## `sources/desktop/kwin/src/wayland/subcompositor.cpp`
- **Purpose:** Implements `wl_subcompositor` and `wl_subsurface` roles, parenting, stacking, sync/desync mode, and state propagation hooks.
- **Important symbols/config:** role assignment via `SubSurfaceInterface::role()`; checks for self-parent/ancestor loops; `subsurface_set_sync/desync`; `parentDesynchronized()` transaction flush recursion.
- **Dependencies:** `SurfaceInterface`, `SurfaceInterfacePrivate`, `Transaction`, generated `wl_subcompositor` wrappers.
- **Integration role:** Core tree structure for multi-surface windows; feeds into `SurfaceState.subsurface` ordering/position and transaction semantics.
- **Risks:** Parent validity is runtime-checked often; ordering and recursive desync handling are subtle and easy to regress.
- **Study notes:** `isSynchronized()` is effective mode (inherits ancestor sync), not just local mode field.

## `sources/desktop/kwin/src/wayland/subcompositor.h`
- **Purpose:** Public API for subcompositor global and subsurface objects.
- **Important symbols/config:** `SubCompositorInterface::subSurfaceCreated` signal; `SubSurfaceInterface` methods for mode, parent/main surface, position.
- **Dependencies:** `SurfaceRole`, `SurfaceInterface`, Qt signals/types.
- **Integration role:** Contract used by higher-level scene/input code to walk and react to subsurface trees.
- **Risks:** Consumers must distinguish `mode()` vs `isSynchronized()` semantics.
- **Study notes:** `Q_DECLARE_METATYPE(SubSurfaceInterface::Mode)` enables queued signal use.

## `sources/desktop/kwin/src/wayland/subsurface_p.h`
- **Purpose:** Private declarations for `wl_subcompositor` and `wl_subsurface` handlers.
- **Important symbols/config:** `SubSurfaceInterfacePrivate` stores `position`, `mode`, `QPointer` to surface/parent.
- **Dependencies:** `subcompositor.h`, generated `qwayland-server-wayland.h`.
- **Integration role:** Internal bridge between wire protocol requests and public `SubSurfaceInterface`.
- **Risks:** Parent/surface are weak pointers; handlers must guard nullness (done in `.cpp`).
- **Study notes:** This file is the minimal state model; behavioral policy lives in `subcompositor.cpp` and `surface.cpp`.

## `sources/desktop/kwin/src/wayland/surface.cpp`
- **Purpose:** Main `wl_surface` implementation: double-buffered state, commit/apply pipeline, mapping, damage, scaling/transform, subsurface coordination, extensions, output enter/leave, and many protocol integrations.
- **Important symbols/config:** `SurfaceState` merge model; `SurfaceInterfacePrivate::surface_commit()` transaction creation/merge; `applyState()` signal emission and geometry recomputation; `setShadow/setSlide`; color defaults for YUV formats; preferred buffer scale/transform propagation.
- **Dependencies:** Broad: compositor, outputs, transactions, buffer backends, color management, syncobj, pointer constraints, idle inhibit, subcompositor, shadow/slide, presentation time.
- **Integration role:** Central state hub all Wayland surface-related extensions write into; scene/input and scheduling depend on emitted change signals and mapped state.
- **Risks:** High complexity and ordering sensitivity (pending vs current vs transactions, child-first apply, mapping transitions, fifo barriers). Any change can cause protocol regressions across many extensions.
- **Study notes:** Start from `surface_commit()` and `applyState()`; then trace one extension field (e.g. `Shadow`) end-to-end to understand framework patterns.

## `sources/desktop/kwin/src/wayland/surface.h`
- **Purpose:** Public API for `SurfaceInterface`, `SurfaceRole`, and generic extension-state helpers.
- **Important symbols/config:** Rich getters/signals; transaction pointers (`firstTransaction/lastTransaction`); scaling APIs; `RawSurfaceExtension` / `SurfaceExtension` template.
- **Dependencies:** Core rendering/color types, Qt object model, many forward-declared Wayland interfaces.
- **Integration role:** Primary surface abstraction consumed compositor-wide; extension API standardizes per-surface double-buffered add-ons.
- **Risks:** Large API surface with subtle invariants (mapped semantics, role permanence, commit signal ordering).
- **Study notes:** The extension templates are key to adding new synchronized surface protocols without modifying core merge logic heavily.

## `sources/desktop/kwin/src/wayland/surface_p.h`
- **Purpose:** Private data layout and protocol handler declaration for `wl_surface`.
- **Important symbols/config:** `SurfaceState::Field` bitset; current/pending states; substructures for subsurface/viewport/acquire-release; private pointers to optional protocol extensions.
- **Dependencies:** `graphicsbuffer`, `region`, generated Wayland server stubs, many extension forward declarations.
- **Integration role:** Defines authoritative mutable state used by `surface.cpp`, `transaction.cpp`, and protocol-specific modules.
- **Risks:** Bitfield coverage must stay aligned with `mergeInto()` and `applyState()` logic; missing flag handling can silently drop state.
- **Study notes:** Cross-check each new field in enum with initialization, merge, apply, and signal emission paths.

## `sources/desktop/kwin/src/wayland/tablet_v2.cpp`
- **Purpose:** Full server implementation of `zwp_tablet_manager_v2`, seat/tablet/tool/pad/group/ring/strip/dial objects and event routing to focused client surfaces.
- **Important symbols/config:** `s_version=2`; per-client resource maps; `TabletToolV2Interface` proximity/down serial tracking; cursor role assignment (`tablet_cursor_v2`); pad mode groups and feedback events.
- **Dependencies:** `Display`, `SeatInterface`, `SurfaceInterface`, input device abstractions, generated `qwayland-server-tablet-v2.h`.
- **Integration role:** Bridges hardware tablet ecosystem into Wayland protocol objects tied to seat and focused surfaces.
- **Risks:** Many per-client/per-resource maps and lifetime edges; serial correctness (implicit grab, action ordering) is critical; role conflicts for cursor surfaces produce protocol errors.
- **Study notes:** Trace from `TabletManagerV2Interface::seat()` -> `TabletSeatV2Interface::add*()` -> per-object send methods for a clean mental model.

## `sources/desktop/kwin/src/wayland/tablet_v2.h`
- **Purpose:** Public API declarations for tablet manager, seat, tablet, tool, pad, groups, and cursor source types.
- **Important symbols/config:** Tool `Type`/`Capability` enums; event-send methods; implicit-grab queries; `TabletCursorSourceV2` variant.
- **Dependencies:** Qt containers/signals, forward declarations for input/display/surface.
- **Integration role:** Exposes compositor-facing control plane for sending tablet events and handling feedback.
- **Risks:** API breadth mirrors protocol complexity; callers must respect focus/client-support checks.
- **Study notes:** `isClientSupported`, `isSurfaceSupported`, and serial helpers are key guardrails before sending events.

## `sources/desktop/kwin/src/wayland/tearingcontrol_v1.cpp`
- **Purpose:** Implements `wp_tearing_control_manager_v1` and per-surface tearing hint object.
- **Important symbols/config:** `s_version=1`; one control object per surface enforced via `SurfaceInterfacePrivate::tearing`; toggles `pending->presentationHint` between `Async` and `VSync`.
- **Dependencies:** `SurfaceInterfacePrivate`, `SurfaceState::Field::PresentationModeHint`, generated tearing-control protocol headers.
- **Integration role:** Lets clients signal presentation preference; surface apply path emits `presentationModeHintChanged`.
- **Risks:** `get_tearing_control` assumes valid surface (no null guard before `SurfaceInterfacePrivate::get(surface)`); protocol misuse may crash if upstream validation changes.
- **Study notes:** Destructor resets hint back to VSync, so object lifetime directly affects effective mode.

## `sources/desktop/kwin/src/wayland/tearingcontrol_v1.h`
- **Purpose:** Public wrapper declaration for tearing-control manager global.
- **Important symbols/config:** `TearingControlManagerV1Interface` with private impl pointer.
- **Dependencies:** `surface.h`, generated protocol header, `QObject`.
- **Integration role:** Entry point used by display setup to publish protocol global.
- **Risks:** Minimal API; behavior hidden privately.
- **Study notes:** Per-surface object is intentionally private/internal.

## `sources/desktop/kwin/src/wayland/textinput.cpp`
- **Purpose:** Thin translation unit that includes `textinput.h` and moc output.
- **Important symbols/config:** No runtime logic.
- **Dependencies:** Qt moc.
- **Integration role:** Ensures meta-object code for enums/flags in `textinput.h` is compiled.
- **Risks:** None beyond build-system wiring.
- **Study notes:** Functional behavior is in v2/v3 modules, not here.

## `sources/desktop/kwin/src/wayland/textinput.h`
- **Purpose:** Shared enums/flags for text input semantics across protocol versions.
- **Important symbols/config:** `TextInputContentHint(s)`, `TextInputContentPurpose`, `TextInputChangeCause`; meta-type and flag operator declarations.
- **Dependencies:** Qt metatype/flags macros.
- **Integration role:** Common type layer used by text-input v2/v3 implementations and consumers.
- **Risks:** Enum mapping drift if protocol adds new bits and converters aren’t updated.
- **Study notes:** v3 adds newer hints (`OnScreenInputProvided`, `NoEmoji`, `PreeditShown`) represented here.

## `sources/desktop/kwin/src/wayland/textinput_v2.cpp`
- **Purpose:** Implements unstable text-input-v2 manager and seat-bound text input objects.
- **Important symbols/config:** `s_version=1`; hint/purpose conversion helpers; `EnabledEmitter` RAII for `enabledChanged`; focused-surface enter/leave; state update and input-panel requests.
- **Dependencies:** `SeatInterface`, `SurfaceInterface`, generated `qwayland-server-text-input-unstable-v2.h`, shared enums.
- **Integration role:** Legacy text-input protocol path used by clients/IM stacks still on v2.
- **Risks:** Enabled-surface tracking relies on connect/disconnect symmetry; focus/client resource matching is strict and easy to desync if seat logic changes.
- **Study notes:** Cursor rectangle is scaled by `clientToCompositorScale`, unlike some other geometry paths.

## `sources/desktop/kwin/src/wayland/textinput_v2.h`
- **Purpose:** Public API for text-input-v2 manager and runtime interface object.
- **Important symbols/config:** `UpdateReason` enum; getters for content/surrounding/cursor; server-to-client editing methods (`preEdit`, `commitString`, etc.); panel/language/modifier APIs.
- **Dependencies:** `RectF`, shared textinput enums, Qt signals.
- **Integration role:** Seat and IM components use this to exchange text editing context/events with focused client.
- **Risks:** API consumers must respect `isEnabled()` and current surface/client support before sending state.
- **Study notes:** The class abstracts unstable wire protocol behind stable compositor-side methods.

## `sources/desktop/kwin/src/wayland/textinput_v2_p.h`
- **Purpose:** Private protocol-object declarations for v2 manager and text input.
- **Important symbols/config:** focused surface/serial tracking, `m_enabledSurfaces`, cached fields (content, surrounding text, cursor rect, panel state).
- **Dependencies:** `clientconnection.h`, `textinput_v2.h`, Wayland generated v2 header.
- **Integration role:** Holds authoritative server-side state backing public `TextInputV2Interface`.
- **Risks:** Mutable shared state across multiple resources per client can diverge if not updated consistently.
- **Study notes:** `textInputsForClient()` pattern repeats across many input protocols in this directory.

## `sources/desktop/kwin/src/wayland/textinput_v3.cpp`
- **Purpose:** Implements unstable text-input-v3 manager and stateful per-resource text input with commit serial protocol.
- **Important symbols/config:** `s_version=2`; converters for hints/purpose/change-cause; `TextInputV3State` pending vs committed; per-resource serial; delayed cursor-rect apply on surface commit for v2 resources.
- **Dependencies:** `SeatInterface`, `SurfaceInterface`, generated `qwayland-server-text-input-unstable-v3.h`, shared textinput enums.
- **Integration role:** Modern text input path with richer state transaction model and optional v2 features (`available_actions`, `preedit_hint`, `language`, `action`).
- **Risks:** Per-resource state machine is intricate; ordering between client `commit`, server `done`, and surface commits is easy to break; mixed protocol version behavior adds branching complexity.
- **Study notes:** `implicitShowPanelRequired()` captures compatibility behavior based on bound resource versions.

## `sources/desktop/kwin/src/wayland/textinput_v3.h`
- **Purpose:** Public API for v3 manager and v3 text input runtime object.
- **Important symbols/config:** `Action` and `PreeditHint` enums; methods to send preedit/commit/done/action/language and query available actions.
- **Dependencies:** shared textinput types, `RectF`, Qt sets/signals.
- **Integration role:** IM/compositor logic uses this to process client-committed state and send editing operations back.
- **Risks:** Callers need to sequence `sendPreEditString` / `commitString` / `done` correctly.
- **Study notes:** `enabledChanged`, `stateCommitted`, `enableRequested` provide key hooks for IM state machines.

## `sources/desktop/kwin/src/wayland/textinput_v3_p.h`
- **Purpose:** Private declarations for v3 protocol handlers and state containers.
- **Important symbols/config:** `TextInputV3State` with `pending`, committed fields, serial, `committedCursorRectangle`; `stateMap` and `actionSerialHash`.
- **Dependencies:** `textinput_v3.h`, `surface.h`, generated v3 protocol header.
- **Integration role:** Per-resource state authority enabling multi-client/multi-resource correctness.
- **Risks:** State-map lifecycle must track resource bind/destroy exactly; stale entries would corrupt enabled calculation.
- **Study notes:** `stateForFocusedSurface()` returns first enabled resource for current focused client, which defines getter semantics.

## `sources/desktop/kwin/src/wayland/touch.cpp`
- **Purpose:** Implements seat touch event dispatch (`wl_touch`) for down/up/motion/cancel/frame.
- **Important symbols/config:** `TouchInterface::sendDown/Up/Motion/Cancel/Frame`; client batching via `m_clientsInFrame`; coordinate conversion with `surface->toSurfaceLocal`.
- **Dependencies:** `SeatInterface` timestamp, `SurfaceInterface`, `ClientConnection`, private touch protocol wrapper.
- **Integration role:** Low-level touch channel parallel to pointer/keyboard, emitted per focused/target surface client.
- **Risks:** Frame batching relies on explicit `addToFrame`; missing frame sends can degrade client gesture handling.
- **Study notes:** `sendCancel` targets only the given surface’s client resources.

## `sources/desktop/kwin/src/wayland/touch.h`
- **Purpose:** Public class declaration for touch interface attached to a seat.
- **Important symbols/config:** Event send methods and private constructor (seat-owned).
- **Dependencies:** Qt object, forward decls for seat/surface/client.
- **Integration role:** Seat internals use it to expose touch protocol events.
- **Risks:** Typo in docstring (“repserents”) only cosmetic.
- **Study notes:** Ownership constrained through `SeatInterfacePrivate` friend relationship.

## `sources/desktop/kwin/src/wayland/touch_p.h`
- **Purpose:** Private `wl_touch` protocol subclass declaration and state.
- **Important symbols/config:** `touch_release` request handler; `touchesForClient`; `m_clientsInFrame` list of weak client refs.
- **Dependencies:** generated `qwayland-server-wayland.h`, `QPointer`.
- **Integration role:** Bridges wire resources to `TouchInterface` send helpers.
- **Risks:** Weak pointers require null checks (handled in `sendFrame`).
- **Study notes:** Minimal protocol-side logic; mostly dispatch utility.

## `sources/desktop/kwin/src/wayland/transaction.cpp`
- **Purpose:** Implements cross-surface transaction scheduling/apply logic with dependency gating on previous transactions, fences, role generation, and FIFO barriers.
- **Important symbols/config:** `TransactionEntry`, `TransactionFence` (`QSocketNotifier`); `isReady()` checks previous txn, fence readiness, role generation, fifo wait; `commit()/tryApply()/apply()`; Linux dma-buf sync file export.
- **Dependencies:** `SurfaceInterface`/`SurfaceInterfacePrivate`, `SubSurfaceInterface` ancestry, `SyncTimeline`, `FileDescriptor`, Linux `DMA_BUF_IOCTL_EXPORT_SYNC_FILE`.
- **Integration role:** Core synchronization engine that makes `wl_surface.commit` coherent across subsurface trees and GPU/acquire fences.
- **Risks:** Ordering bugs here can cause visual tearing, deadlocks, or stale states; fence readiness and transaction chain rewiring are particularly sensitive.
- **Study notes:** Read `apply()` sorting rule (descendants before ancestors) together with `SurfaceInterfacePrivate::applyState()` for full commit semantics.

