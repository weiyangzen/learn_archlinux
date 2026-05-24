# Research: sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_manager_v1.cpp

Source group: `group-022582-47eb770ff957`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/CMakeLists.txt`
- **Purpose:** Builds the Wayland `ext-data-control-unstable-v1` client wrapper library for Fcitx5.
- **Important symbols/configuration:**  
  - `ecm_add_wayland_client_protocol(...)` generates protocol client sources from `ext-data-control-v1.xml` (staging protocol).  
  - `FCITX_WAYLAND_Ext_DATA_CONTROL_PROTOCOL_SOURCES` lists manual wrapper `.cpp` files.  
  - `add_library(Fcitx5WaylandExtDataControl STATIC ...)` creates static lib.  
  - `POSITION_INDEPENDENT_CODE ON` enables PIC for static-link scenarios.  
  - Public include dirs include source, parent, and binary dir (needed for generated headers).
  - Alias target: `Fcitx5::Wayland::ExtDataControl`.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`, and Wayland protocol XML path via `WAYLAND_PROTOCOLS_PKGDATADIR`.
- **Integration role:** Packaging boundary that combines generated protocol bindings + handwritten RAII/signal wrappers into one consumable target.
- **Risks:** Protocol comes from `staging` and is marked unstable (`unstable-v1`), so API/ABI drift is possible across Wayland protocol versions.
- **Study notes:** Track where `ecm_add_wayland_client_protocol` outputs are consumed (headers/source names) to understand compile-time coupling.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_device_v1.cpp`
- **Purpose:** Implements runtime behavior for `ExtDataControlDeviceV1` Wayland wrapper (selection/primary selection device).
- **Important symbols/configuration:**  
  - Static `ext_data_control_device_v1_listener` maps Wayland callbacks to `fcitx::Signal`s: `dataOffer`, `selection`, `finished`, `primarySelection`.  
  - Constructor stores protocol version, sets Wayland user data, installs listener.  
  - `destructor(...)` destroys wl object for version `>=1`.  
  - `setSelection` / `setPrimarySelection` forward to Wayland API.
- **Dependencies:** `ext_data_control_offer_v1.h`, `ext_data_control_source_v1.h`, generated protocol C API.
- **Integration role:** Event bridge from compositor clipboard/primary-selection events into Fcitx signal system.
- **Risks:**  
  - `dataOffer` callback allocates `new ExtDataControlOfferV1`; ownership must be handled by signal consumers or leaks occur.  
  - Heavy reliance on `assert(*obj == wldata)`; behavior checks vanish in release builds.
- **Study notes:** Verify lifecycle contract for offer objects across selection updates and finished events.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_device_v1.h`
- **Purpose:** Declares RAII + signal wrapper class for `ext_data_control_device_v1`.
- **Important symbols/configuration:**  
  - Constants: `interface`, `wlInterface`, `version=1`.  
  - `UniqueCPtr<ext_data_control_device_v1, &destructor> data_` owns Wayland object.  
  - Signals: `dataOfferSignal_`, `selectionSignal_`, `finishedSignal_`, `primarySelectionSignal_`.  
  - `rawPointer(ExtDataControlDeviceV1*)` helper for nullable C pointer interop.
- **Dependencies:** `wayland-client.h`, generated protocol header, `fcitx-utils/signals.h`.
- **Integration role:** Type-safe C++ facade used by higher-level clipboard integration code.
- **Risks:** `userData_` is untyped `void*`; misuse can cause unsafe casts/lifetime bugs.
- **Study notes:** Compare API style with other `fcitx-wayland` wrappers to confirm consistent ownership conventions.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_manager_v1.cpp`
- **Purpose:** Implements manager wrapper that creates sources and devices from protocol manager.
- **Important symbols/configuration:**  
  - Constructor sets version and Wayland user data.  
  - `createDataSource()` returns `new ExtDataControlSourceV1(...)`.  
  - `getDataDevice(WlSeat*)` returns `new ExtDataControlDeviceV1(...)`.  
  - Version-gated destroy in `destructor(...)`.
- **Dependencies:** device/source wrappers, `wl_seat.h`, generated manager C API.
- **Integration role:** Entry point object for initiating ext-data-control interactions per seat.
- **Risks:** Returned raw pointers imply external ownership responsibility.
- **Study notes:** Confirm who owns manager-created objects and where they are deleted.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_manager_v1.h`
- **Purpose:** Declares manager wrapper API (`createDataSource`, `getDataDevice`).
- **Important symbols/configuration:**  
  - Same wrapper pattern: interface constants, `version=1`, `UniqueCPtr` ownership, `userData_`.  
  - Forward declarations reduce header coupling.
- **Dependencies:** Wayland client headers, generated protocol header, Fcitx signal utility include (though no signals used directly here).
- **Integration role:** Factory-like component binding seat objects to data-control device objects.
- **Risks:** No move support and raw-pointer returns require disciplined manual lifecycle management.
- **Study notes:** Investigate whether callers wrap returned pointers in smart pointers immediately.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_offer_v1.cpp`
- **Purpose:** Implements data-offer wrapper handling advertised MIME types and data receive requests.
- **Important symbols/configuration:**  
  - Listener emits `offer()` signal with `mimeType`.  
  - Constructor sets user data + listener registration.  
  - `receive(const char*, int32_t fd)` forwards to protocol call.
- **Dependencies:** generated offer protocol API, `cassert`.
- **Integration role:** Represents incoming clipboard offer; lets consumers request payload via file descriptor.
- **Risks:** FD handling responsibility is external; misuse can cause leaks or blocking I/O issues.
- **Study notes:** Check caller behavior for nonblocking/close discipline after `receive`.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_offer_v1.h`
- **Purpose:** Declares offer wrapper and MIME-offer signal.
- **Important symbols/configuration:**  
  - `offerSignal_` emits each available MIME type string.  
  - `receive(...)` API exposed for transfer.  
  - `UniqueCPtr` RAII owner + `rawPointer` helper.
- **Dependencies:** Wayland client + generated protocol + Fcitx signals.
- **Integration role:** Mid-layer object passed through device signals to clipboard consumer code.
- **Risks:** `setUserData(void*)` permits arbitrary out-of-band state attachment; type/lifetime discipline required.
- **Study notes:** Confirm whether multiple MIME offers are accumulated or processed streaming-style.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_source_v1.cpp`
- **Purpose:** Implements source wrapper for publishing clipboard data to compositor.
- **Important symbols/configuration:**  
  - Listener emits `send(mimeType, fd)` when compositor requests content.  
  - Listener emits `cancelled()` when source becomes invalid.  
  - `offer(const char*)` announces supported MIME types.
- **Dependencies:** generated source protocol API.
- **Integration role:** Outgoing clipboard producer endpoint used when setting selection/primary selection.
- **Risks:** Producer must write correct data to provided FD on `send`; protocol misuse can hang transfer.
- **Study notes:** Map call flow: manager creates source -> source offers MIME -> device sets selection -> compositor triggers `send`.

---

### `sources/input/fcitx5/src/lib/fcitx-wayland/ext-data-control/ext_data_control_source_v1.h`
- **Purpose:** Declares outgoing source wrapper with send/cancelled signal hooks.
- **Important symbols/configuration:**  
  - Signals: `sendSignal_`, `cancelledSignal_`.  
  - Interface metadata and version constants mirror protocol object.  
  - `UniqueCPtr` ownership and `rawPointer` interop.
- **Dependencies:** Wayland headers, generated protocol header, Fcitx signals.
- **Integration role:** C++ abstraction enabling higher layers to implement clipboard provider behavior without direct C listener wiring.
- **Risks:** Same raw `void* userData_` and raw-pointer interop hazards as other wrappers.
- **Study notes:** Evaluate thread/loop assumptions; callbacks appear designed for Wayland event-loop thread only.

