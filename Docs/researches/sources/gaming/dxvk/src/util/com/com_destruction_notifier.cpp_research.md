# Research: sources/gaming/dxvk/src/util/com/com_destruction_notifier.cpp

Source group: `group-017824-bc1c97f1f977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/util/com/com_destruction_notifier.cpp`
- **Purpose:** Implements `D3DDestructionNotifier` behavior: COM forwarding to parent `IUnknown`, callback registration/unregistration, and destruction-time notification.
- **Important symbols/configuration:** `RegisterDestructionCallback`, `UnregisterDestructionCallback`, `Notify`, `m_callbacks`, `m_nextId`, `m_parent`.
- **Dependencies:** `ID3DDestructionNotifier` contract (from header), `dxvk::mutex`/`std::lock_guard`, DXGI HRESULT codes.
- **Integration role:** Lets wrappers expose D3D destruction notification while reusing parent object lifetime (`AddRef/Release/QueryInterface` forwarded).
- **Risks:** `Notify()` iterates `m_callbacks` without locking; destructor calls it directly, so concurrent register/unregister would race. Callbacks registered without requesting an ID cannot be explicitly unregistered.
- **Study notes:** Callback ID is only assigned when `pCallbackId` is provided; unset entries keep `id=0`, and `UnregisterDestructionCallback(0)` is rejected.

### `sources/gaming/dxvk/src/util/com/com_destruction_notifier.h`
- **Purpose:** Declares the notifier COM helper and callback entry storage.
- **Important symbols/configuration:** `Entry { id, cb, data }`, `small_vector<Entry, 2>`, `dxvk::mutex`, `m_parent`.
- **Dependencies:** `d3dcommon.h` (`ID3DDestructionNotifier`, callback typedefs), DXVK utility mutex/small vector.
- **Integration role:** Header-level API used by DXVK COM wrappers needing D3D destruction callback support.
- **Risks:** API allows callback list mutation from methods but does not document threading guarantees.
- **Study notes:** Small inline storage (`2`) suggests expected low callback count and optimization for common case.

### `sources/gaming/dxvk/src/util/com/com_guid.cpp`
- **Purpose:** Implements GUID-related utilities: deduplicated QueryInterface error logging and `REFIID` stream formatting.
- **Important symbols/configuration:** `GuidPair`, `g_loggedQueryInterfaceErrors`, `logQueryInterfaceError`, global mutex, `operator<<(REFIID)`.
- **Dependencies:** `DxvkHash`/`DxvkEq`, logger level API, `std::unordered_set`, COM/DXGI/D3D interface GUID headers.
- **Integration role:** Prevents repeated warning spam for unsupported interface queries and provides consistent GUID text output for logs.
- **Risks:** Dedup set can grow over process lifetime if many unique GUID pairs appear; no eviction.
- **Study notes:** Logging is suppressed unless log level is warning-or-more-verbose (`logLevel() <= Warn`).

### `sources/gaming/dxvk/src/util/com/com_guid.h`
- **Purpose:** Declares GUID logging gate and GUID stream operator.
- **Important symbols/configuration:** `logQueryInterfaceError(REFIID, REFIID)`, `std::ostream& operator<<(REFIID)`.
- **Dependencies:** `com_include.h` for COM types, `<ostream>/<iomanip>`.
- **Integration role:** Shared interface for logging/diagnostic code across COM wrappers.
- **Risks:** None visible in declaration; behavior depends on global state in `.cpp`.
- **Study notes:** Doc comment clarifies intended use: only log unknown/unsupported QueryInterface GUIDs selectively.

### `sources/gaming/dxvk/src/util/com/com_include.h`
- **Purpose:** Centralizes COM/Windows include setup and compiler compatibility shims.
- **Important symbols/configuration:** `WIN32_LEAN_AND_MEAN`, GCC diagnostic suppression for non-virtual-dtor, `typeof` alias under Wine.
- **Dependencies:** Windows headers (`windows.h`, `unknwn.h`), GCC/Wine preprocessor conditions.
- **Integration role:** Common include baseline for COM utility headers/classes in DXVK.
- **Risks:** Macro/diagnostic changes are broad and can affect downstream translation units.
- **Study notes:** `typeof` fallback exists because GCC `-std` modes may disable keyword forms expected by Wine-related code.

### `sources/gaming/dxvk/src/util/com/com_object.h`
- **Purpose:** Provides reusable COM base templates with public/private refcount split and optional release clamping.
- **Important symbols/configuration:** `ComObject<Base>`, `ComObjectClamp<Base>`, `NoWrapper<T>`, `m_refCount`, `m_refPrivate`, `HasLiveReferences`.
- **Dependencies:** `<atomic>`, COM base interfaces, `likely/unlikely` helpers.
- **Integration role:** Core lifetime primitive for DXVK COM implementations, especially where app-visible and internal lifetimes must diverge.
- **Risks:** `ComObject::Release()` can underflow if called at zero (wraparound behavior); only `ComObjectClamp` guards this.
- **Study notes:** On final private release, high bit is set before `delete this`; `HasLiveReferences` masks high bit to ignore this marker.

### `sources/gaming/dxvk/src/util/com/com_pointer.h`
- **Purpose:** Smart-pointer wrapper (`Com<T, Public>`) for automatic COM reference management with public/private ref mode.
- **Important symbols/configuration:** `ref(T*)`, `ComRef_<T,true/false>`, `Com<T,Public>`, `pubRef()`, `prvRef()`, overloaded operators.
- **Dependencies:** COM methods (`AddRef/Release`) and DXVK private ref API (`AddRefPrivate/ReleasePrivate`).
- **Integration role:** Primary ownership wrapper used throughout DXVK COM code to reduce manual refcount bookkeeping.
- **Risks:** `operator&` exposes raw storage; misuse in APIs that expect empty pointers can overwrite live references if caller is careless.
- **Study notes:** Copy assignment increments RHS before decrementing LHS, preventing accidental destruction during self/alias assignment scenarios.

### `sources/gaming/dxvk/src/util/com/com_private_data.cpp`
- **Purpose:** Implements GUID-keyed private data storage for raw bytes or interface pointers.
- **Important symbols/configuration:** `ComPrivateDataEntry` constructors/move ops, `get`, `destroy`, `ComPrivateData::setData/setInterface/getData/findEntry/insertEntry`.
- **Dependencies:** COM `IUnknown` lifetime rules, DXGI-style HRESULT semantics, `std::vector`, `malloc/free/memcpy`.
- **Integration role:** Backend for object-private storage APIs (as described in header comments), including Set/Get private data semantics.
- **Risks:** `malloc` result is not checked before `memcpy`; allocation failure could crash. No internal locking, so callers must serialize concurrent access.
- **Study notes:** `getData` follows COM pattern: if buffer null or too small, required size is returned; interface retrieval `AddRef`s before copying out pointer.

### `sources/gaming/dxvk/src/util/com/com_private_data.h`
- **Purpose:** Declares private-data entry type and container for GUID-addressable per-object storage.
- **Important symbols/configuration:** `ComPrivateDataType { None, Data, Iface }`, `ComPrivateDataEntry`, `ComPrivateData`.
- **Dependencies:** COM GUID/IUnknown types via `com_include.h`, STL vector.
- **Integration role:** Reusable component for DXGI/D3D wrapper objects that must expose private-data APIs.
- **Risks:** API contract does not advertise thread safety; storage is linear-search vector (potential cost with many entries).
- **Study notes:** Entry is move-enabled and polymorphic over payload kind (byte blob vs interface pointer), with GUID as unique key.

