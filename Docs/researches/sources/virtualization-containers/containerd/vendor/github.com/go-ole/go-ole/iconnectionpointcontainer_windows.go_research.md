# Research: sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer_windows.go

Source group: `group-028867-36733fc8654a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/.travis.yml`
- **Purpose:** Legacy Travis CI matrix for Go build validation.
- **Key config:** Tests Go `1.9.x`, `1.10.x`, `1.11.x`, and `tip`; `sudo: false`.
- **Integration role:** Mostly historical CI metadata for upstream `go-ole`, vendored into containerd.
- **Risks/study notes:** Very old Go versions; likely stale and not representative of current compatibility.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/ChangeLog.md`
- **Purpose:** Human-readable release history for `go-ole`.
- **Key content:** Cross-platform no-op support, COM test server references, IEnumVARIANT and VARIANT/time improvements.
- **Integration role:** Helps date API behavior in vendored snapshot.
- **Risks/study notes:** “1.x.x placeholder” indicates incomplete forward changelog; treat as historical guidance only.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/LICENSE`
- **Purpose:** MIT license grant and warranty disclaimer.
- **Key content:** Broad reuse rights with attribution requirement.
- **Integration role:** Legal basis for vendor inclusion in containerd tree.
- **Risks/study notes:** Standard MIT; ensure notices preserved in redistributions.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/README.md`
- **Purpose:** Package overview, install/test notes, CI explanation.
- **Key content:** COM binding via shared libraries (no cgo); CI split Linux/Windows.
- **Integration role:** Describes intended runtime reality: meaningful behavior is Windows-specific.
- **Risks/study notes:** CI/docs mention old infra (Travis/AppVeyor workflows) and may not reflect present project state.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/appveyor.yml`
- **Purpose:** Windows CI pipeline for upstream package.
- **Key config:** Windows Server 2012 R2, Go 1.5 amd64, downloads/registers external COM test server, runs `go test -cover ./...`.
- **Dependencies:** Chocolatey MinGW, test-com-server release asset.
- **Risks/study notes:** Strongly pinned/legacy environment; external download dependency can break reproducibility.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/com.go`
- **Purpose:** Windows implementation of core COM/OLE API calls.
- **Key symbols:** `CoInitialize/CoInitializeEx`, `CoCreateInstance`, `CLSIDFrom*`, `GetObject`, `Variant*`, `SysAllocString*`, message pump wrappers.
- **Dependencies:** `ole32/oleaut32/kernel32/user32` via lazy DLL procs; heavy `unsafe` + `syscall`.
- **Integration role:** Primary low-level bridge all higher COM wrappers depend on.
- **Risks/study notes:** Manual memory/lifetime handling; HRESULT handling is broad (`hr != 0`), and threading/apartment misuse is easy.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/com_func.go`
- **Purpose:** Non-Windows stubs for COM API.
- **Key symbols:** Mirror signatures, mostly returning `E_NOTIMPL`.
- **Integration role:** Lets non-Windows builds compile while making runtime COM use fail fast.
- **Risks/study notes:** Some stub returns (e.g., `time.Now()` with error) can mask accidental use if caller ignores errors.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/connect.go`
- **Purpose:** Deprecated fluent helper (`Connection`/`Dispatch`) over `IUnknown`/`IDispatch`.
- **Key symbols:** `Create`, `Load`, `Dispatch`, `Call/Get/Set`, `Must*` panic helpers, `Connect`.
- **Dependencies:** `CLSIDFromProgID`, `CreateInstance`, `IDispatch.Invoke`.
- **Integration role:** Convenience layer; README says use `oleutil` instead.
- **Risks/study notes:** `Load` implementation appears broken (pre-sized `tempErrors`, append/copy into nil `errors`); panic-based `Must*` is unsafe for libraries.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/constants.go`
- **Purpose:** Central constants for COM context, dispatch flags, HRESULTs, variant types, DISPID, type kinds, SAFEARRAY flags.
- **Key symbols:** `CLSCTX_*`, `COINIT_*`, `DISPATCH_*`, `E_*`, `VT_*`.
- **Integration role:** Shared protocol constants across all wrappers/converters.
- **Risks/study notes:** Correctness-critical; mismatches silently corrupt interop.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/error.go`
- **Purpose:** COM error type wrapper.
- **Key symbols:** `OleError{hr,description,subError}`, constructors, `Code/String/Error`.
- **Dependencies:** `errstr()` platform implementation.
- **Integration role:** Normalizes HRESULT-based error reporting across package.
- **Risks/study notes:** Rich sub-error exists but callers may only inspect top-level string.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/error_func.go`
- **Purpose:** Non-Windows `errstr` fallback.
- **Key behavior:** Always returns empty string.
- **Integration role:** Keeps buildable, but poor diagnostics off Windows.
- **Risks/study notes:** Error messages can be uninformative (`""` / empty descriptions).

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/error_windows.go`
- **Purpose:** Windows error-code to message conversion via `FormatMessage`.
- **Key symbols:** `errstr(errno int)`.
- **Dependencies:** `syscall.FormatMessage`, UTF-16 decode.
- **Integration role:** Makes HRESULT errors actionable.
- **Risks/study notes:** If `FormatMessage` fails, fallback string includes that failure context.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/guid.go`
- **Purpose:** GUID type, parser/formatter, equality, and well-known/test IID/CLSID variables.
- **Key symbols:** `GUID`, `NewGUID`, `String`, `IsEqualGUID`, numerous `IID_*` constants.
- **Integration role:** Core identity type used by all COM query/activation paths.
- **Risks/study notes:** `NewGUID` returns `nil` on format/decode issues; callers must check.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpoint.go`
- **Purpose:** Interface/vtable definitions for COM connection points.
- **Key symbols:** `IConnectionPoint`, `IConnectionPointVtbl`, `VTable()`.
- **Integration role:** Event sink subscription plumbing (`Advise`/`Unadvise`) on Windows.
- **Risks/study notes:** Pure unsafe vtable mapping; ABI layout must remain exact.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpoint_func.go`
- **Purpose:** Non-Windows stubs for connection point methods.
- **Key behavior:** Mostly `E_NOTIMPL`.
- **Integration role:** Compile-time compatibility off Windows.
- **Risks/study notes:** `GetConnectionInterface` returns `0` without error object, easy to misuse.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpoint_windows.go`
- **Purpose:** Windows syscall-backed connection point methods.
- **Key symbols:** `Advise`, `Unadvise`; `EnumConnections` not implemented.
- **Integration role:** Enables event subscription on COM objects supporting connection points.
- **Risks/study notes:** `GetConnectionInterface` implementation looks incorrect (calls `release`), flagged in comment.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer.go`
- **Purpose:** Interface/vtable definition for `IConnectionPointContainer`.
- **Key symbols:** `FindConnectionPoint`.
- **Integration role:** Entry point to locate specific connection points by IID.
- **Risks/study notes:** Unsafe ABI dependency.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer_func.go`
- **Purpose:** Non-Windows stubs.
- **Key behavior:** Always `E_NOTIMPL`.
- **Integration role:** Cross-platform build shim.
- **Risks/study notes:** No-op behavior; callers must branch on OS/errors.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer_windows.go`
- **Purpose:** Windows implementation for `FindConnectionPoint`.
- **Key symbols:** `syscall.Syscall` into vtable.
- **Integration role:** Required to wire event sinks.
- **Risks/study notes:** `EnumConnectionPoints` still unimplemented (`E_NOTIMPL`).

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/idispatch.go`
- **Purpose:** High-level wrapper methods over `IDispatch`.
- **Key symbols:** `GetIDsOfName`, `Invoke`, `CallMethod`, `GetProperty`, `PutProperty`, helper `InvokeWithOptionalArgs`.
- **Integration role:** Main automation interface used by consumers for late-bound COM calls.
- **Risks/study notes:** Convenience helpers assume at least one DISPIDs result; panic possible if upstream returns empty unexpectedly.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/idispatch_func.go`
- **Purpose:** Non-Windows stubs for dispatch operations.
- **Key behavior:** returns `E_NOTIMPL`.
- **Integration role:** Allows code to compile on non-Windows.
- **Risks/study notes:** Off-Windows COM automation cannot function by design.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/idispatch_windows.go`
- **Purpose:** Core Windows implementation of `IDispatch` name resolution and invocation.
- **Key symbols:** `getIDsOfName`, `invoke`, argument marshaling into `VARIANT`/`DISPPARAMS`, `EXCEPINFO` handling.
- **Dependencies:** `syscall`, `unsafe`, `math/big`, `time`, SAFEARRAY helpers.
- **Integration role:** Most complex marshaling path in package; central to method/property calls.
- **Risks/study notes:** Type-switch has panic on unknown type; memory lifetime rules are delicate; some pointer cases look suspect (e.g., `*int8` path casts via `*uint8`).

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/ienumvariant.go`
- **Purpose:** `IEnumVARIANT` type/vtable declarations.
- **Key symbols:** `Next/Skip/Reset/Clone`.
- **Integration role:** Supports COM collection enumeration.
- **Risks/study notes:** ABI correctness required; behavior provided in platform files.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/ienumvariant_func.go`
- **Purpose:** Non-Windows enumeration stubs.
- **Key behavior:** `E_NOTIMPL`.
- **Integration role:** Compile shim.
- **Risks/study notes:** Returns placeholder `VARIANT` + error; easy to misuse if errors ignored.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/ienumvariant_windows.go`
- **Purpose:** Windows syscall wrappers for enumeration methods.
- **Key symbols:** `Clone`, `Reset`, `Skip`, `Next`.
- **Integration role:** Enables iterating COM variant collections.
- **Risks/study notes:** Caller must manage returned VARIANT cleanup where needed.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iinspectable.go`
- **Purpose:** WinRT `IInspectable` type/vtable declarations.
- **Key symbols:** `GetIIds`, `GetRuntimeClassName`, `GetTrustLevel`.
- **Integration role:** WinRT support layer in same package.
- **Risks/study notes:** Low-level ABI mapping via unsafe.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iinspectable_func.go`
- **Purpose:** Non-Windows stubs for `IInspectable`.
- **Key behavior:** `E_NOTIMPL`.
- **Integration role:** Build portability.
- **Risks/study notes:** Empty returns can hide mistakes if error ignored.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iinspectable_windows.go`
- **Purpose:** Windows implementations of WinRT `IInspectable` methods.
- **Key symbols:** GUID array decoding, HSTRING conversion, trust level retrieval.
- **Dependencies:** `syscall`, `reflect`, `encoding/binary`, `CoTaskMemFree`.
- **Integration role:** Bridges WinRT metadata and runtime class info.
- **Risks/study notes:** Manual slice-header construction and binary reads require strict pointer safety.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iprovideclassinfo.go`
- **Purpose:** `IProvideClassInfo` interface declaration and method wrapper.
- **Key symbols:** `GetClassInfo`.
- **Integration role:** Access type metadata for COM classes.
- **Risks/study notes:** Depends on correct vtable and typeinfo lifecycle handling.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iprovideclassinfo_func.go`
- **Purpose:** Non-Windows stub for `getClassInfo`.
- **Key behavior:** `E_NOTIMPL`.
- **Integration role:** Portability shim.
- **Risks/study notes:** None beyond expected no-op behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iprovideclassinfo_windows.go`
- **Purpose:** Windows syscall wrapper for class info retrieval.
- **Key symbols:** `getClassInfo`.
- **Integration role:** Feeds metadata introspection scenarios.
- **Risks/study notes:** HRESULT-only error signal; caller must manage returned `ITypeInfo`.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/itypeinfo.go`
- **Purpose:** `ITypeInfo` type and full vtable layout.
- **Key symbols:** many `Get*`, `Invoke`, `Release*` entries.
- **Integration role:** Foundation for COM type introspection.
- **Risks/study notes:** Layout accuracy is critical; most methods not wrapped directly here.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/itypeinfo_func.go`
- **Purpose:** Non-Windows stub for `GetTypeAttr`.
- **Key behavior:** `E_NOTIMPL`.
- **Integration role:** Build support.
- **Risks/study notes:** None beyond intentional unsupported behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/itypeinfo_windows.go`
- **Purpose:** Windows wrapper for `ITypeInfo.GetTypeAttr`.
- **Key symbols:** syscall call through vtable.
- **Integration role:** Exposes core type-attribute retrieval.
- **Risks/study notes:** Returned pointer lifetime/release responsibilities are not handled here.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iunknown.go`
- **Purpose:** Base COM interface abstraction and helpers.
- **Key symbols:** `IUnknown`, `IUnknownVtbl`, `QueryInterface/AddRef/Release`, typed helpers (`IDispatch`, `IEnumVARIANT`).
- **Integration role:** Root abstraction every COM interface wrapper embeds.
- **Risks/study notes:** `PutQueryInterface` uses reflection-based pointer mutation; brittle if misused.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iunknown_func.go`
- **Purpose:** Non-Windows stubs for `IUnknown` operations.
- **Key behavior:** query methods return `E_NOTIMPL`; refcount ops return zero.
- **Integration role:** Cross-platform compile shim.
- **Risks/study notes:** Silent zero refcount can obscure misuse in tests.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/iunknown_windows.go`
- **Purpose:** Windows implementations of COM base operations.
- **Key symbols:** `reflectQueryInterface`, `queryInterface`, `addRef`, `release`.
- **Dependencies:** `syscall`, `reflect`, `unsafe`.
- **Integration role:** Core reference counting and interface casting behavior.
- **Risks/study notes:** Reflection/unsafe address handling is fragile and assumes pointer-kind inputs.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/ole.go`
- **Purpose:** Core COM struct definitions (`DISPPARAMS`, `EXCEPINFO`, type metadata structs, message structs).
- **Key symbols:** `EXCEPINFO.renderStrings/Clear/Error`, `TYPEATTR`, `INTERFACEDATA`.
- **Integration role:** Data-structure backbone used by invoke/type-info APIs.
- **Risks/study notes:** Correct field ordering is ABI-critical; `EXCEPINFO` BSTR cleanup must be called on error paths.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/safearray.go`
- **Purpose:** SAFEARRAY struct and compatibility aliases.
- **Key symbols:** `SafeArray`, `SafeArrayBound`.
- **Integration role:** Shared array representation for variant array interop.
- **Risks/study notes:** Struct layout must match Windows definition; static `Bounds [16]byte` is a compact representation trick.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/safearray_func.go`
- **Purpose:** Non-Windows SAFEARRAY API stubs.
- **Key behavior:** Almost all functions return `E_NOTIMPL`.
- **Integration role:** Keeps API surface available off Windows.
- **Risks/study notes:** Many placeholder zero values; callers must not ignore errors.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/safearray_windows.go`
- **Purpose:** Windows wrappers around OLEAUT32 SAFEARRAY functions.
- **Key symbols:** creation/copy/destroy/get/set/lock APIs and proc bindings.
- **Integration role:** Required for array marshaling in `VARIANT` and `IDispatch.invoke`.
- **Risks/study notes:** Several pointer/value conversions appear risky (e.g., returning pointers from scalar return values, `safeArrayCreate` using `&sa`); correctness should be verified before heavy use.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/safearrayconversion.go`
- **Purpose:** Helper to convert SAFEARRAY to Go slices (`[]string`, `[]byte`, `[]interface{}`).
- **Key symbols:** `SafeArrayConversion`, `ToValueArray`, `TotalElements`, `Release`.
- **Dependencies:** SAFEARRAY get-bound/get-element APIs; VARIANT conversion.
- **Integration role:** High-level convenience for consuming COM array outputs.
- **Risks/study notes:** Error returns from element reads are mostly ignored; multidimensional arrays not fully handled.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/safearrayslices.go`
- **Purpose:** Windows helpers to build SAFEARRAY from Go `[]byte` / `[]string`.
- **Key symbols:** `safeArrayFromByteSlice`, `safeArrayFromStringSlice`.
- **Integration role:** Used by `IDispatch.invoke` for slice arguments.
- **Risks/study notes:** Panics on create failure; BSTR elements allocated per string with ownership implications.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/utility.go`
- **Purpose:** Utility conversions and HRESULT helper.
- **Key symbols:** `ClassIDFrom`, `LpOleStrToString`, `BstrToString`, `convertHresultToError`.
- **Integration role:** Shared helper layer across COM activation and string handling.
- **Risks/study notes:** `BytePtrToString` uses fixed `[10000]` scan window; not safe for arbitrary unbounded memory.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variables.go`
- **Purpose:** Windows lazy DLL handles.
- **Key symbols:** `modcombase`, `modkernel32`, `modole32`, `modoleaut32`, `moduser32`.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Central dynamic-link dependency used by all Windows syscall wrappers.
- **Risks/study notes:** Missing DLL/proc resolution failures surface at call time.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant.go`
- **Purpose:** VARIANT helpers for construction, conversion, and cleanup.
- **Key symbols:** `NewVariant`, `ToIUnknown/ToIDispatch/ToArray/ToString`, `Value`.
- **Integration role:** Core type bridge between COM dynamic values and Go values.
- **Risks/study notes:** `Value()` covers many but not all VT types; unsupported types return `nil`, and date conversion degrades to float on error.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_386.go`
- **Purpose:** 32-bit (`386`) VARIANT struct layout.
- **Integration role:** ABI-correct memory layout for architecture-specific interop.
- **Risks/study notes:** Layout must stay synchronized with Windows ABI; no behavior here.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_amd64.go`
- **Purpose:** amd64 VARIANT struct layout (includes padding field).
- **Integration role:** ABI correctness for 64-bit Windows calls.
- **Risks/study notes:** Padding field indicates alignment sensitivity.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_arm.go`
- **Purpose:** ARM VARIANT struct layout.
- **Integration role:** Architecture support.
- **Risks/study notes:** Same ABI caution as other variant layout files.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_arm64.go`
- **Purpose:** ARM64 VARIANT layout with modern and legacy build tags.
- **Integration role:** ARM64 compatibility.
- **Risks/study notes:** Dual build tags indicate transition-era Go compatibility requirements.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_date_386.go`
- **Purpose:** 32-bit Windows `VT_DATE` conversion via `VariantTimeToSystemTime`.
- **Key behavior:** splits 64-bit value into two 32-bit syscall args.
- **Integration role:** Powers `VARIANT.Value()` date handling on 386.
- **Risks/study notes:** On failure returns `time.Now()` plus error; dangerous if caller ignores error.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_date_amd64.go`
- **Purpose:** amd64 Windows `VT_DATE` conversion.
- **Integration role:** Date conversion path for common 64-bit Windows.
- **Risks/study notes:** Same fallback-to-now behavior on conversion failure.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_date_arm.go`
- **Purpose:** ARM Windows `VT_DATE` conversion (split args variant).
- **Integration role:** Architecture-specific date support.
- **Risks/study notes:** Same failure fallback semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_date_arm64.go`
- **Purpose:** ARM64 Windows `VT_DATE` conversion.
- **Integration role:** ARM64 date support.
- **Risks/study notes:** Also returns current time on failure with error; callers must check.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_ppc64le.go`
- **Purpose:** ppc64le VARIANT layout definition.
- **Integration role:** Cross-arch compile compatibility.
- **Risks/study notes:** May be mostly theoretical for COM runtime usage, but layout still must match expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/variant_s390x.go`
- **Purpose:** s390x VARIANT layout definition.
- **Integration role:** Cross-arch compatibility.
- **Risks/study notes:** Same ABI/layout sensitivity.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/vt_string.go`
- **Purpose:** Generated `String()` method for `VT` enum via `stringer`.
- **Key symbols:** compact name/index tables and switch-based formatter.
- **Integration role:** Debugging/log readability for variant types.
- **Risks/study notes:** Generated file should be regenerated (not hand-edited) when constants change.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/winrt.go`
- **Purpose:** Windows Runtime (WinRT) activation/string APIs.
- **Key symbols:** `RoInitialize`, `RoActivateInstance`, `RoGetActivationFactory`, `HString` lifecycle.
- **Dependencies:** `combase.dll` procedures, UTF-16/UTF-8 conversions, unsafe slice headers.
- **Integration role:** Extends package beyond classic COM to WinRT object activation.
- **Risks/study notes:** HSTRING lifecycle correctness is critical; unsafe buffer-to-slice conversion must remain exact.

### `sources/virtualization-containers/containerd/vendor/github.com/go-ole/go-ole/winrt_doc.go`
- **Purpose:** Non-Windows WinRT stubs mirroring API.
- **Key behavior:** returns `E_NOTIMPL` or empty values.
- **Integration role:** Cross-platform compile compatibility.
- **Risks/study notes:** Stub `HString.String()` returns empty; error checks are mandatory to avoid silent misuse.

