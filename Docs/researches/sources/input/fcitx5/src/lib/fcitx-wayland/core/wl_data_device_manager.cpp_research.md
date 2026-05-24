# Research: sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_device_manager.cpp

Source group: `group-022580-4e2b97068c71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/CMakeLists.txt`
- **Purpose:** Defines the `Fcitx5WaylandCore` static library for Wayland core wrappers and runtime glue.
- **Key config/symbols:** `FCITX_WAYLAND_CORE_SOURCES` source list; `POSITION_INDEPENDENT_CODE ON`; alias target `Fcitx5::Wayland::Core`.
- **Dependencies/integration:** Public includes expose source and generated headers; links `Wayland::Client` and `Fcitx5::Utils`.
- **Risks/study notes:** Source list includes `outputinfomation.cpp` (typo naming) while header is `outputinformation.h`; naming mismatch is intentional in-tree but easy to trip during refactors.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/display.cpp`
- **Purpose:** Implements `Display` event loop, registry/global tracking, and output lifecycle integration.
- **Key symbols:** `createGlobalHelper`, `run`, `registry`, `globalCreatedSignal_`, `globalRemovedSignal_`, `outputInfo_`.
- **Dependencies/integration:** Uses `WlRegistry`, `WlOutput`, Wayland C APIs (`wl_display_*`), and poll-based dispatch.
- **Risks/study notes:** Infinite `run()` loop exits only on I/O/protocol failure; global object creation is lazy and interface-string keyed; output tracking depends on `WlOutput` user-data pointer stability.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/display.h`
- **Purpose:** Declares central Wayland display abstraction and generic global binding framework.
- **Key symbols:** `GlobalsFactoryBase`, `GlobalsFactory<T>`, `requestGlobals<T>()`, `getGlobals<T>()`, `globals_`, `requestedGlobals_`.
- **Dependencies/integration:** Depends on `wl_registry`, `fcitx::Signal`, `OutputInfomation`, `UniqueCPtr`.
- **Risks/study notes:** Stores heterogenous globals as `shared_ptr<void>` + interface string; type safety relies on correct `T::interface`. `conns_` exists but not populated in shown code (possible leftover/extension point).

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/outputinfomation.cpp`
- **Purpose:** Implements monitor/output state aggregation from `wl_output` event stream.
- **Key symbols:** `OutputInfomationPrivate` with `current_`/`next_`; handlers for `geometry/mode/scale/done`.
- **Dependencies/integration:** Subscribes to `WlOutput` signals; updates become visible on `done`.
- **Risks/study notes:** Name typo (`Infomation`) is pervasive API surface; until `done`, reads return old/current snapshot. Initialization defaults depend on POD zero-init behavior of members as assigned over time.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/outputinformation.h`
- **Purpose:** Public accessor API for output properties (position, size, scale, transform, make/model).
- **Key symbols:** `OutputInfomation` class, PIMPL (`OutputInfomationPrivate`), getter set.
- **Dependencies/integration:** Constructed by `Display::addOutput`; hidden mutability via friend `Display`.
- **Risks/study notes:** Getter names include `phyiscalWidth/phyiscalHeight` typo; downstream callers must use misspelled API.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_buffer.cpp`
- **Purpose:** Wraps `wl_buffer` object and forwards release event into fcitx signals.
- **Key symbols:** static listener `.release`, `releaseSignal_`, version-aware destructor.
- **Dependencies/integration:** Wayland listener API + `assert` identity check.
- **Risks/study notes:** Destructor only destroys when macro path applies; fallback path no-op can be surprising if protocol headers differ.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_buffer.h`
- **Purpose:** RAII wrapper declaration for `wl_buffer`.
- **Key symbols:** `interface`, `wlInterface`, `version=1`, `release()`, `rawPointer`.
- **Dependencies/integration:** `UniqueCPtr`, `fcitx::Signal`.
- **Risks/study notes:** Non-movable object; ownership must be explicit. `userData_` is wrapper-local, distinct from Wayland user data slot.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_callback.cpp`
- **Purpose:** Wraps `wl_callback`, emitting `done(uint32_t)` signal on compositor callback.
- **Key symbols:** listener `.done`, `doneSignal_`, unconditional `wl_callback_destroy`.
- **Dependencies/integration:** Used by surface frame callbacks.
- **Risks/study notes:** One-shot callbacks must be lifecycle-managed by caller to avoid leaks.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_callback.h`
- **Purpose:** Declares callback wrapper for frame/timing synchronization.
- **Key symbols:** `done()` signal, `version=1`, `rawPointer`.
- **Dependencies/integration:** Tied to Wayland event loop.
- **Risks/study notes:** Consumers should disconnect signal handlers before object teardown if holding external captures.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_compositor.cpp`
- **Purpose:** Wraps `wl_compositor` and factory-creates `WlSurface` / `WlRegion`.
- **Key symbols:** `createSurface`, `createRegion`, destructor `wl_compositor_destroy`.
- **Dependencies/integration:** Entry point for client-side surface graph creation.
- **Risks/study notes:** Returns raw `new` pointers; ownership convention is external/manual or wrapped elsewhere.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_compositor.h`
- **Purpose:** Declaration for compositor global wrapper.
- **Key symbols:** `version=6`, surface/region creation APIs.
- **Dependencies/integration:** Used after binding from registry via `Display`.
- **Risks/study notes:** Version constant is max desired, actual negotiated via `actualVersion()`.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_device.cpp`
- **Purpose:** DnD/clipboard receive-side wrapper for seat data device events and requests.
- **Key symbols:** listener events (`data_offer`, `enter`, `leave`, `motion`, `drop`, `selection`), `startDrag`, `setSelection`.
- **Dependencies/integration:** Uses `WlDataOffer`, `WlDataSource`, `WlSurface`.
- **Risks/study notes:** On `data_offer`, allocates `WlDataOffer` with raw `new`; lifecycle must be owned by higher layer. Null `surface`/`id` cases handled defensively.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_device.h`
- **Purpose:** API surface for data device operations and signals.
- **Key symbols:** `version=3`, six event signals, drag/selection mutators.
- **Dependencies/integration:** Usually created via `WlDataDeviceManager::getDataDevice`.
- **Risks/study notes:** API exposes Wayland fixed-point types directly; consumers need conversion utilities.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_device_manager.cpp`
- **Purpose:** Wraps `wl_data_device_manager` factory operations.
- **Key symbols:** `createDataSource`, `getDataDevice`.
- **Dependencies/integration:** Bridges seat input (`WlSeat`) to clipboard/DnD endpoints.
- **Risks/study notes:** Raw-pointer factories again require consistent ownership policy across module.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_device_manager.h`
- **Purpose:** Declaration for manager global.
- **Key symbols:** `version=3`, factories for `WlDataSource` and `WlDataDevice`.
- **Dependencies/integration:** Registry-bound singleton-like global in typical clients.
- **Risks/study notes:** No capability checks in wrapper; caller should respect negotiated `actualVersion()` when using newer requests/events.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_offer.cpp`
- **Purpose:** Wraps offered data object for DnD/selection transfers.
- **Key symbols:** signals `offer/source_actions/action`; methods `accept/receive/finish/setActions`.
- **Dependencies/integration:** Emitted from `WlDataDevice::data_offer` and referenced in enter/selection events.
- **Risks/study notes:** File descriptor passed to `receive` must be managed by caller; wrapper does not abstract I/O lifecycle.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_offer.h`
- **Purpose:** Declares `wl_data_offer` wrapper.
- **Key symbols:** `version=3`, MIME/action signal APIs.
- **Dependencies/integration:** Used by both drop target and clipboard selection readers.
- **Risks/study notes:** Wayland protocol ordering (accept before receive/finish) must be upheld by client logic, not enforced here.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_source.cpp`
- **Purpose:** Wraps source-side DnD/selection object and emits compositor callbacks.
- **Key symbols:** signals `target/send/cancelled/dndDropPerformed/dndFinished/action`; methods `offer`, `setActions`.
- **Dependencies/integration:** Created by data device manager; used with `WlDataDevice::startDrag/setSelection`.
- **Risks/study notes:** `send` hands out fd to write payload; protocol correctness and closure are caller responsibilities.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_data_source.h`
- **Purpose:** Declaration for data source wrapper.
- **Key symbols:** `version=3`, source-event signal set.
- **Dependencies/integration:** Complements `WlDataOffer` (consumer side).
- **Risks/study notes:** External code must gate optional events by negotiated version.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_keyboard.cpp`
- **Purpose:** Keyboard input wrapper translating Wayland callbacks to signals.
- **Key symbols:** listener events `keymap/enter/leave/key/modifiers/repeat_info`.
- **Dependencies/integration:** Maps `wl_surface*` to `WlSurface*` via user-data.
- **Risks/study notes:** Keymap fd handling left to consumer; null surface guarded. High protocol version constant but runtime server may provide lower capability.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_keyboard.h`
- **Purpose:** Keyboard wrapper API.
- **Key symbols:** `version=10`, six key-related signals.
- **Dependencies/integration:** Obtained from `WlSeat::getKeyboard`.
- **Risks/study notes:** Raw keycodes/modifier bitfields are protocol-level; higher-level key interpretation not present here.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_output.cpp`
- **Purpose:** Output wrapper for monitor events and metadata.
- **Key symbols:** signals `geometry/mode/done/scale/name/description`.
- **Dependencies/integration:** Used directly by `Display` and `OutputInfomation`.
- **Risks/study notes:** `name/description` events are newer protocol additions; consumers should check `actualVersion()`.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_output.h`
- **Purpose:** Output wrapper declaration.
- **Key symbols:** `version=4`, six output signals.
- **Dependencies/integration:** Bound as global via registry; tracked in `Display::globals_`.
- **Risks/study notes:** Wrapper exposes protocol units directly (refresh mHz, transform enums, etc.); no normalization layer.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_pointer.cpp`
- **Purpose:** Pointer input wrapper including axis-v120/relative-direction modern events.
- **Key symbols:** listener set for enter/leave/motion/button/axis/frame and extended axis events; `setCursor`.
- **Dependencies/integration:** Surface mapping via user-data; tied to seat pointer capability.
- **Risks/study notes:** Extended events may be absent on older compositor versions; wrapper emits if protocol delivers them.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_pointer.h`
- **Purpose:** Pointer wrapper declaration.
- **Key symbols:** `version=10`, rich axis signal APIs, `setCursor`.
- **Dependencies/integration:** Acquired from `WlSeat`.
- **Risks/study notes:** Cursor setting requires valid serial/surface timing from enter/button events; wrapper does not validate.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_region.cpp`
- **Purpose:** Region geometry wrapper.
- **Key symbols:** `add`, `subtract`, version-aware destroy.
- **Dependencies/integration:** Consumed by `WlSurface::setOpaqueRegion/setInputRegion`.
- **Risks/study notes:** Coordinate math/clip correctness entirely caller-side.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_region.h`
- **Purpose:** Declares simple region RAII object.
- **Key symbols:** `version=1`, mutation methods.
- **Dependencies/integration:** Created from `WlCompositor`.
- **Risks/study notes:** No immutable snapshot or query API; write-only protocol object.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_registry.cpp`
- **Purpose:** Wraps `wl_registry` and emits global add/remove signals.
- **Key symbols:** listener `.global/.global_remove`, signal forwarding.
- **Dependencies/integration:** Core discovery mechanism used by `Display`.
- **Risks/study notes:** Relies on assert identity checks; production builds may compile out assert, so misuse becomes silent.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_registry.h`
- **Purpose:** Registry wrapper declaration plus generic `bind<T>()`.
- **Key symbols:** template `bind` using `T::wlInterface` and `requested_version`.
- **Dependencies/integration:** Central glue for all protocol object wrappers.
- **Risks/study notes:** `bind<T>` returns raw pointer from `new T(...)`; ownership policy is consistent but manual.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_seat.cpp`
- **Purpose:** Seat wrapper for capability/name events and subdevice factories.
- **Key symbols:** `capabilities`, `name` signals; `getPointer/getKeyboard/getTouch`.
- **Dependencies/integration:** Feeds input subsystem wrappers.
- **Risks/study notes:** Factories may return null underlying protocol objects depending on capabilities; wrapper code does not pre-check.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_seat.h`
- **Purpose:** Declaration for seat global.
- **Key symbols:** `version=10`, capability/name signals, input factory methods.
- **Dependencies/integration:** Typically bound once and watched for capability changes.
- **Risks/study notes:** Consumers should react to dynamic capability changes and recreate devices accordingly.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shell.cpp`
- **Purpose:** Legacy `wl_shell` wrapper and shell-surface factory.
- **Key symbols:** `getShellSurface`.
- **Dependencies/integration:** Old shell protocol path (pre-xdg-shell).
- **Risks/study notes:** Protocol is deprecated in modern compositors; integration likely compatibility-only.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shell.h`
- **Purpose:** Declaration for legacy shell global wrapper.
- **Key symbols:** `version=1`, `getShellSurface`.
- **Dependencies/integration:** Used with `WlSurface` and `WlShellSurface`.
- **Risks/study notes:** New development should prefer xdg-shell; this wrapper still needed for older environments if project supports them.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shell_surface.cpp`
- **Purpose:** Legacy shell-surface event handling and window state requests.
- **Key symbols:** signals `ping/configure/popup_done`; requests `pong/move/resize/.../setClass`.
- **Dependencies/integration:** Interacts with seat/output/surface wrappers.
- **Risks/study notes:** Legacy semantics differ from xdg-shell (e.g., configure handling); caller must implement correct response behavior.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shell_surface.h`
- **Purpose:** Declaration for `wl_shell_surface` wrapper.
- **Key symbols:** window-management request methods and three event signals.
- **Dependencies/integration:** Produced by `WlShell::getShellSurface`.
- **Risks/study notes:** API is thin and permissive; misuse order/protocol constraints are not encoded.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shm.cpp`
- **Purpose:** Shared-memory global wrapper with supported-format notifications and pool creation.
- **Key symbols:** `format()` signal, `createPool`.
- **Dependencies/integration:** Basis for software rendering buffer path (`WlShmPool` -> `WlBuffer` -> `WlSurface`).
- **Risks/study notes:** Clients must track format compatibility from signal stream; wrapper does not cache formats.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shm.h`
- **Purpose:** Declares `wl_shm` wrapper.
- **Key symbols:** `version=2`, format signal, pool factory.
- **Dependencies/integration:** Bound as compositor global and used by rendering subsystems.
- **Risks/study notes:** Protocol fd/mmap lifecycle lives outside wrapper.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shm_pool.cpp`
- **Purpose:** Wraps shm pool operations including buffer creation and resize.
- **Key symbols:** `createBuffer`, `resize`.
- **Dependencies/integration:** Produces `WlBuffer` objects consumable by `WlSurface::attach`.
- **Risks/study notes:** Resizing and buffer offsets must align with mapped memory management in higher layer.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_shm_pool.h`
- **Purpose:** Declaration for shm pool wrapper.
- **Key symbols:** `version=2`, buffer factory API.
- **Dependencies/integration:** Created from `WlShm`.
- **Risks/study notes:** No guard rails for stride/format mismatch; caller must provide protocol-valid values.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_subcompositor.cpp`
- **Purpose:** Wraps subcompositor and creates subsurface relationships.
- **Key symbols:** `getSubsurface(surface,parent)`.
- **Dependencies/integration:** Enables multi-surface composition trees.
- **Risks/study notes:** Parent/child validity and commit synchronization are external responsibilities.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_subcompositor.h`
- **Purpose:** Declaration for subcompositor global wrapper.
- **Key symbols:** `version=1`, subsurface factory.
- **Dependencies/integration:** Used with `WlSurface`/`WlSubsurface`.
- **Risks/study notes:** Thin wrapper; protocol misuse (cycles/invalid parentage) not prevented.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_subsurface.cpp`
- **Purpose:** Wraps subsurface positioning/z-order/sync control requests.
- **Key symbols:** `setPosition`, `placeAbove`, `placeBelow`, `setSync`, `setDesync`.
- **Dependencies/integration:** Operates on child surface relationship from `WlSubcompositor`.
- **Risks/study notes:** Sync/desync semantics can affect frame latency and atomicity; caller strategy matters.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_subsurface.h`
- **Purpose:** Declaration for subsurface control wrapper.
- **Key symbols:** `version=1`, positional and stacking mutators.
- **Dependencies/integration:** Returned by `getSubsurface`.
- **Risks/study notes:** No event callbacks; state must be tracked by caller if needed.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_surface.cpp`
- **Purpose:** Core surface wrapper for attach/damage/commit and output-enter notifications.
- **Key symbols:** methods `attach`, `damage`, `frame`, `commit`, transform/scale/damageBuffer/offset; signals `enter/leave/preferredBuffer*`.
- **Dependencies/integration:** Connects to `WlBuffer`, `WlRegion`, `WlCallback`, `WlOutput`.
- **Risks/study notes:** Wrapper permits both old (`damage`) and newer (`damageBuffer`, `offset`) requests; caller should gate by `actualVersion()` for compatibility.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_surface.h`
- **Purpose:** Declaration for surface wrapper API.
- **Key symbols:** `version=6`, rendering and region methods plus output/preference signals.
- **Dependencies/integration:** Created from compositor; central object for most UI interactions.
- **Risks/study notes:** Order of attach/damage/commit/frame is protocol-sensitive but not enforced by API.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_touch.cpp`
- **Purpose:** Touch input wrapper mapping protocol callbacks to signals.
- **Key symbols:** signals `down/up/motion/frame/cancel/shape/orientation`.
- **Dependencies/integration:** Converts `wl_surface*` via user-data to `WlSurface*`.
- **Risks/study notes:** Multi-touch state machine (IDs, frame batching) must be maintained in upper layers.

## `sources/input/fcitx5/src/lib/fcitx-wayland/core/wl_touch.h`
- **Purpose:** Declaration for touch wrapper.
- **Key symbols:** `version=10`, full touch signal set.
- **Dependencies/integration:** Created from `WlSeat`.
- **Risks/study notes:** Raw fixed-point values are exposed; consumers need consistent coordinate conversion and frame coalescing logic.

## Cross-file study notes
- This directory is a **thin C++ RAII + signal layer** over Wayland client protocol objects.
- Repeated pattern: `interface/wlInterface/version`, `UniqueCPtr` ownership, `wl_*_set_user_data(this)`, static listener forwarding into `fcitx::Signal`.
- Two recurring integration caveats: **raw `new` factories** (ownership external) and **version-dependent request/event safety** (callers should use `actualVersion()` and protocol discipline).

