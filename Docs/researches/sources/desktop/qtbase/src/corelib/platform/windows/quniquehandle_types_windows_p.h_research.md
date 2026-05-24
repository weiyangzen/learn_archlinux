# Research: sources/desktop/qtbase/src/corelib/platform/windows/quniquehandle_types_windows_p.h

Source group: `group-014234-88d069b51a06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/platform/windows/qbstr_p.h`
- **Purpose:** Private RAII wrapper (`QBStr`) for COM `BSTR` lifetime management in Qt Windows code.
- **Key symbols/config:** `QBStr`, constructors from `LPCOLESTR`/`QString`, `release()`, `operator&()`, internal `copy()` via `SysAllocStringByteLen`.
- **Dependencies:** `qt_windows.h`, `QString`, COM APIs from `<oaidl.h>`.
- **Integration role:** Safe bridge between Qt strings and COM APIs; supports in/out parameter patterns and ownership transfer.
- **Risks:** `operator&()` requires empty state (assert-only enforcement); misuse can leak/overwrite; `str()` depends on valid `m_str` contents; allocation failures are only assert-checked.
- **Study notes:** `copy()` uses byte-length copy (`SysStringByteLen`) so embedded NULs are preserved; copy/move semantics are explicitly implemented.

### `sources/desktop/qtbase/src/corelib/platform/windows/qcomobject_p.h`
- **Purpose:** Private template base for implementing COM objects (`IUnknown` contract) with Qt-friendly patterns.
- **Key symbols/config:** `QComObject<T...>`, `QComObjectWithDeleteLater<Self,...>`, `QtPrivate::QComObjectTraits`, `tryQueryInterface`.
- **Dependencies:** Windows COM types (`REFIID`, `STDMETHODIMP`, `IUnknown`), atomics for thread-safe refcount.
- **Integration role:** Central helper for Qt internal COM implementations, including multi-interface `QueryInterface` and deterministic refcount lifecycle.
- **Risks:** Trait coverage must include queryable intermediate base interfaces (explicit specialization required); `QComObjectWithDeleteLater` assumes `Self` supports `deleteLater()`/QObject threading semantics.
- **Study notes:** `Release()` uses release/acquire fence pattern to make cross-thread writes visible before destruction.

### `sources/desktop/qtbase/src/corelib/platform/windows/qcomptr_p.h`
- **Purpose:** Supplements `Microsoft::WRL::ComPtr` with missing comparison operators (notably for MinGW gaps) and provides `makeComObject`.
- **Key symbols/config:** SFINAE traits in `Detail::*has_*_operator`, injected `operator==/!=/<` in `Microsoft::WRL`, `using ComPtr`, `makeComObject`.
- **Dependencies:** `wrl/client.h`, Windows headers, Qt macro helpers (`QT_PREPEND_NAMESPACE`), type traits.
- **Integration role:** Normalizes `ComPtr` behavior across toolchains and provides a canonical Qt helper to create COM objects.
- **Risks:** Operator injection in `Microsoft::WRL` relies on compile-time detection and ADL behavior; `makeComObject` assumes object follows COM refcount conventions.
- **Study notes:** `makeComObject` deliberately avoids `Attach()` due documented MinGW64 WRL leak bug; assigns raw `new T(...)` directly to `GetAddressOf()`.

### `sources/desktop/qtbase/src/corelib/platform/windows/qcomvariant_p.h`
- **Purpose:** Private non-copyable RAII wrapper around COM `VARIANT`.
- **Key symbols/config:** `QComVariant`, constructors for `bool/int/long/double`, `ComPtr<T>` (`VT_UNKNOWN`), `QBStr`/`QString` (`VT_BSTR`), `clear()`, `release()`, `operator&()`.
- **Dependencies:** `VariantInit/VariantClear`, `QBStr`, `ComPtr`, Windows COM variant APIs.
- **Integration role:** Simplifies safe construction and transfer of `VARIANT` values between Qt and COM calls.
- **Risks:** Only a subset of VARIANT types is modeled; mutable `get()` can bypass invariants; `VariantClear` failure is assert-only checked.
- **Study notes:** Copy/move deleted to avoid accidental shared ownership/double-free patterns with `VARIANT` internals.

### `sources/desktop/qtbase/src/corelib/platform/windows/qfactorycacheregistration.cpp`
- **Purpose:** Implements linked-list registry of WinRT factory-cache clear callbacks (enabled only with `QT_USE_FACTORY_CACHE_REGISTRATION`).
- **Key symbols/config:** `registrationMutex`, `firstElement`, `QWinRTFactoryCacheRegistration` ctor/dtor, `clearAllCaches()`.
- **Dependencies:** `QBasicMutex`, `QMutexLocker`, function pointer callback.
- **Integration role:** Allows centralized cache invalidation by iterating all registered clear functions.
- **Risks:** `clearAllCaches()` invokes callbacks while lock is held; long-running/reentrant callbacks can block or deadlock.
- **Study notes:** Uses pointer-to-link (`m_prevNext`) technique for O(1) unlink without separate prev pointer traversal.

### `sources/desktop/qtbase/src/corelib/platform/windows/qfactorycacheregistration_p.h`
- **Purpose:** Declares registration class and compile-time gating for WinRT factory-cache clearing support.
- **Key symbols/config:** `QT_USE_FACTORY_CACHE_REGISTRATION` macro, `detail::QWinRTFactoryCacheRegistration`, inline global `reg` calling `winrt::clear_factory_cache()`.
- **Dependencies:** `qt_winrtbase_p.h`, `QFunctionPointer`, Qt feature macros (`QT_CONFIG(cpp_winrt)`, `QT_BOOTSTRAPPED`).
- **Integration role:** Auto-registers default WinRT factory cache clearer during static initialization when enabled.
- **Risks:** Static initialization order sensitivity across translation units/platform configs.
- **Study notes:** Copy/move disabled; registration lifetime is automatic through inline global object.

### `sources/desktop/qtbase/src/corelib/platform/windows/qt_winrtbase_p.h`
- **Purpose:** Central private include shim for C++/WinRT support and related workarounds.
- **Key symbols/config:** `QT_CONFIG(cpp_winrt)` gate, includes `guiddef.h`, `winrt/base.h`, `qfactorycacheregistration_p.h`, forward declaration workaround for `winrt::impl::wait_for`.
- **Dependencies:** Windows SDK + C++/WinRT headers, Qt feature system.
- **Integration role:** Single integration point to enable WinRT base APIs and known compiler/SDK compatibility fixes.
- **Risks:** Tight coupling to SDK quirks; workaround declarations may become stale with SDK updates.
- **Study notes:** Comments reference specific upstream issues; this file is effectively compatibility glue.

### `sources/desktop/qtbase/src/corelib/platform/windows/quniquehandle_types_windows.cpp`
- **Purpose:** Out-of-line implementation for Windows HDC close trait.
- **Key symbols/config:** `QtUniqueHandleTraits::HDCTraits::close`, calls `::ReleaseDC(hwnd, handle)`.
- **Dependencies:** Win32 GDI/USER API.
- **Integration role:** Backend for `QUniqueHDCHandle` deleter defined in header.
- **Risks:** `ReleaseDC` correctness depends on matching the originating `HWND`.
- **Study notes:** Minimal implementation isolates platform call from template header.

### `sources/desktop/qtbase/src/corelib/platform/windows/quniquehandle_types_windows_p.h`
- **Purpose:** Defines `QUniqueHandle` specialization for `HDC` with context-aware deleter.
- **Key symbols/config:** `HDCTraits`, `HDCDeleter(HWND)`, `using QUniqueHDCHandle = QUniqueHandle<...>`.
- **Dependencies:** `qt_windows.h`, `quniquehandle_p.h`, Qt assert macros.
- **Integration role:** Provides RAII ownership for device contexts used in Qt Windows internals.
- **Risks:** Wrong `HWND` in deleter can make `ReleaseDC` fail; failure is assert-only (silent in release).
- **Study notes:** Deleter stores `HWND` state, enabling correct cleanup for DCs tied to specific windows.

