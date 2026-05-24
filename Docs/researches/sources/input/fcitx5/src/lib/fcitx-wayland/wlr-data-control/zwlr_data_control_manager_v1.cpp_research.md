# Research: sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_manager_v1.cpp

Source group: `group-022589-550b1b2e9559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/CMakeLists.txt`
- **Purpose:** Builds the Wayland `wlr-data-control-unstable-v1` client wrapper library for Fcitx5.
- **Important symbols/config:** `ecm_add_wayland_client_protocol(...)` generates protocol C/C++ sources from XML; `Fcitx5WaylandWLRDataControl` static target; `POSITION_INDEPENDENT_CODE ON`; alias target `Fcitx5::Wayland::WLRDataControl`.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, generated protocol header/source.
- **Integration role:** Packaging layer that turns protocol XML + wrapper classes into a reusable internal module.
- **Risks:** Protocol codegen depends on ECM tooling and XML consistency; include path setup mixes source and binary dirs, so build-system drift can break generation.
- **Study notes:** Track how downstream targets consume `Fcitx5::Wayland::WLRDataControl` and whether this static lib is linked into shared objects.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/wlr-data-control-unstable-v1.xml`
- **Purpose:** Defines unstable Wayland protocol for privileged clipboard/selection control.
- **Important symbols/config:** Interfaces `zwlr_data_control_manager_v1` (v2), `device_v1` (v2), `source_v1` (v1), `offer_v1` (v1); v2 adds `primary_selection` and `set_primary_selection`; errors `used_source` and `invalid_offer`.
- **Dependencies:** Core Wayland types (`wl_seat`, `new_id`, `fd`) and compositor support for this extension.
- **Integration role:** Canonical contract used to generate client bindings used by wrapper classes in this folder.
- **Risks:** Explicitly unstable protocol; version/behavior may change incompatibly. Several lifecycle rules are strict (one-time source usage, offer destruction timing).
- **Study notes:** Key behavior to remember: `data_offer` arrives before `selection`/`primary_selection`, and offers/sources are stateful with protocol errors on misuse.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_device_v1.cpp`
- **Purpose:** Implements C++ wrapper behavior for `zwlr_data_control_device_v1`.
- **Important symbols/config:** Static listener forwards Wayland callbacks to `fcitx::Signal`s; `data_offer` creates `ZwlrDataControlOfferV1`; `selection`/`primary_selection` resolve existing wrapper via Wayland user data; `setSelection`, `setPrimarySelection`.
- **Dependencies:** Generated protocol API, `ZwlrDataControlOfferV1`, `ZwlrDataControlSourceV1`, `assert`.
- **Integration role:** Event bridge from raw Wayland callbacks to Fcitx signal-based consumers.
- **Risks:** `new ZwlrDataControlOfferV1(id)` uses raw allocation with external ownership expectations; potential leaks if consumers don’t clean up. No runtime guard before calling `set_primary_selection` on lower negotiated versions.
- **Study notes:** Constructor records negotiated `version_`, but method-level version checks are absent; callers likely must gate via `actualVersion()`.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_device_v1.h`
- **Purpose:** Declares RAII wrapper and signal surface for data device objects.
- **Important symbols/config:** `interface`, `wlInterface`, advertised `version = 2`; `UniqueCPtr<..., destructor>`; signals `dataOffer`, `selection`, `finished`, `primarySelection`; helper `rawPointer(...)`.
- **Dependencies:** Wayland client headers, generated protocol header, `fcitx-utils` (`misc.h`, `signals.h`).
- **Integration role:** Public typed API used by higher-level clipboard/selection management code.
- **Risks:** Untyped `void *userData_` can hide lifetime/type issues; non-copyable/non-movable means ownership patterns must stay pointer-based.
- **Study notes:** This wrapper intentionally mirrors protocol objects closely rather than abstracting policy.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_manager_v1.cpp`
- **Purpose:** Implements manager wrapper for creating source/device objects.
- **Important symbols/config:** `createDataSource()` and `getDataDevice(WlSeat*)` allocate wrapper objects; destructor calls protocol destroy.
- **Dependencies:** Generated protocol API, `WlSeat`, `ZwlrDataControlDeviceV1`, `ZwlrDataControlSourceV1`.
- **Integration role:** Entry point from registry-bound manager object into per-seat data control flows.
- **Risks:** Returns raw pointers with manual ownership; if caller conventions are inconsistent, memory/lifecycle issues follow.
- **Study notes:** No event listener here; manager is mostly a factory + lifetime holder.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_manager_v1.h`
- **Purpose:** Declares manager wrapper interface.
- **Important symbols/config:** `version = 2`; `createDataSource()`, `getDataDevice(...)`; `UniqueCPtr` + static destructor; `rawPointer(...)`.
- **Dependencies:** Wayland headers, generated protocol header, forward declarations for seat/device/source wrappers.
- **Integration role:** Lightweight API layer that other modules use after discovering `zwlr_data_control_manager_v1`.
- **Risks:** Same raw `userData_` and raw-return-pointer ownership caveats.
- **Study notes:** `actualVersion()` is available and should be used by callers for feature gating.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_offer_v1.cpp`
- **Purpose:** Implements wrapper for incoming clipboard offers.
- **Important symbols/config:** Listener emits `offer(mimeType)` signal; `receive(mimeType, fd)` forwards transfer request.
- **Dependencies:** Generated protocol API, `assert`.
- **Integration role:** Represents remote-offered data formats and transfer mechanism.
- **Risks:** File descriptor handling responsibility is external; incorrect close/read behavior can cause hangs/leaks at caller level.
- **Study notes:** MIME advertisement is callback-driven and may fire multiple times per offer.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_offer_v1.h`
- **Purpose:** Declares offer wrapper API and signal.
- **Important symbols/config:** `version = 1`; `receive(...)`; signal `offer(const char*)`; `UniqueCPtr` ownership.
- **Dependencies:** Wayland headers, generated protocol, `fcitx-utils/signals`.
- **Integration role:** Typed object passed through device selection signals for consumers to request clipboard payloads.
- **Risks:** `const char*` event payload lifetimes rely on callback context; consumers should copy MIME strings if needed later.
- **Study notes:** Minimal wrapper by design; business logic expected outside this layer.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_source_v1.cpp`
- **Purpose:** Implements wrapper for local data source (clipboard producer side).
- **Important symbols/config:** Listener emits `send(mimeType, fd)` and `cancelled()`; `offer(mimeType)` advertises supported format.
- **Dependencies:** Generated protocol API, `assert`.
- **Integration role:** Lets Fcitx-owned source provide data when compositor/consumer requests it.
- **Risks:** `send` callback requires correct fd write/close behavior by higher-level handlers; protocol errors if `offer` used after selection submission (per XML contract).
- **Study notes:** Cancellation event is critical for cleanup; source becomes invalid after replacement.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/wlr-data-control/zwlr_data_control_source_v1.h`
- **Purpose:** Declares source wrapper and producer-side signals.
- **Important symbols/config:** `version = 1`; `offer(...)`; signals `send(const char*, int32_t)` and `cancelled()`.
- **Dependencies:** Wayland headers, generated protocol header, `fcitx-utils` signal/memory helpers.
- **Integration role:** Outbound clipboard data abstraction used with `setSelection` / `setPrimarySelection`.
- **Risks:** Untyped `userData_` and raw pointer interop require careful ownership discipline across modules.
- **Study notes:** Combined with manager/device wrappers, this completes source-offer-device lifecycle mapping of the protocol.

