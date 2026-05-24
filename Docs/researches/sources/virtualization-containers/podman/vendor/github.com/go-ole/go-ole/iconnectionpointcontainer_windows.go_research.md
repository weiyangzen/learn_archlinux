# Research: sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer_windows.go

Source group: `group-035255-6bebea3fa302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/.travis.yml`
- Purpose: Linux-side CI config to verify the module still builds across Go versions.
- Key symbols/config: `language: go`, versions `1.9.x`, `1.10.x`, `1.11.x`, `tip`, `sudo: false`.
- Dependencies: Travis CI environment.
- Integration role: Complements Windows AppVeyor by checking cross-platform compile viability.
- Risks: Very old Go matrix; `tip` may fail unpredictably; no functional COM tests on Linux.
- Study notes: Signals the project’s “compile everywhere, function on Windows” strategy.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/ChangeLog.md`
- Purpose: Human changelog for release evolution and compatibility policy.
- Key symbols/config: Milestones around `1.1.0` cross-platform NOOP behavior and `1.2.0-alphaX` test/IDispatch/VARIANT improvements.
- Dependencies: Release discipline, CI setup references.
- Integration role: Explains why many non-Windows files return `E_NOTIMPL`.
- Risks: “Alpha” and historical entries may not reflect exact vendor snapshot behavior.
- Study notes: Use to map API additions (e.g., `IEnumVARIANT`, `time.Time` support) to code areas.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/LICENSE`
- Purpose: Legal terms (MIT) for redistribution and modification.
- Key symbols/config: MIT warranty disclaimer and permission grant.
- Dependencies: None (legal metadata).
- Integration role: Governs vendoring in Podman source tree.
- Risks: Ensure copyright notice remains preserved.
- Study notes: Low technical impact, high compliance relevance.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/README.md`
- Purpose: Project overview, installation, CI rationale, semver expectations.
- Key symbols/config: “Go bindings for Windows COM without cgo”; Travis + AppVeyor roles.
- Dependencies: Go toolchain, Windows COM for runtime behavior.
- Integration role: Confirms intended usage boundaries and testing model.
- Risks: Some instructions/tooling references are dated.
- Study notes: Read alongside build-tagged stubs to understand non-Windows behavior.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/SECURITY.md`
- Purpose: Vulnerability disclosure policy.
- Key symbols/config: Private reporting via GitHub Security Advisories; latest release-only security updates; 90-day expectation.
- Dependencies: GitHub advisory workflow.
- Integration role: Defines responsible disclosure path for this vendored component.
- Risks: Vendor copy may lag upstream policy changes.
- Study notes: Operationally relevant for dependency risk triage.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/appveyor.yml`
- Purpose: Windows CI pipeline with COM test server setup.
- Key symbols/config: Downloads `test-com-server`, registers assembly, runs `go test -v -cover ./...`; matrix across x86/x64 and Go installs.
- Dependencies: AppVeyor, PowerShell, 7zip, Windows COM registration script.
- Integration role: Primary functional validation path for COM APIs.
- Risks: External artifact download and legacy branch filters can cause brittle CI.
- Study notes: Useful reference for reproducing Windows integration tests locally.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/com.go`
- Purpose: Windows COM syscall bindings and core OLE helpers.
- Key symbols/config: `CoInitialize*`, `CoCreateInstance`, `CLSID/IID` converters, `Variant*`, `SysAllocString*`, `GetMessage/DispatchMessage`, `BindOpts`.
- Dependencies: `ole32`, `oleaut32`, `kernel32`, `user32`, unsafe/syscall bridging.
- Integration role: Central runtime bridge used by higher-level wrappers (`IUnknown`, `IDispatch`, variant/safearray helpers).
- Risks: Global `bSecurityInit` is process-wide mutable state; heavy `unsafe` use; HRESULT handling assumes `hr!=0` as failure; COM threading model pitfalls.
- Study notes: Start here to understand lifecycle, allocation, and object activation semantics.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/com_func.go`
- Purpose: Non-Windows stub implementations for COM API surface.
- Key symbols/config: Mostly returns `NewError(E_NOTIMPL)` or benign no-op placeholders.
- Dependencies: shared constants/error types.
- Integration role: Allows cross-platform builds while disabling COM behavior.
- Risks: Callers that ignore errors may proceed with zero-values and fail later.
- Study notes: Important for portability tests in Linux-based projects.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/connect.go`
- Purpose: Deprecated fluent wrapper around COM connection + `IDispatch`.
- Key symbols/config: `Connection`, `Dispatch`, `Connect`, `Create`, `Load`, `Call/Get/Set/Must*`.
- Dependencies: `CLSIDFromProgID`, `CreateInstance`, `IUnknown.QueryInterface`, dispatch invoke APIs.
- Integration role: Legacy convenience layer; README points users toward `oleutil` instead.
- Risks: `Load` error slice handling is flawed (`copy` into nil destination); `Release` can panic if `Object` nil; `Must*` panics.
- Study notes: Useful for understanding historical API ergonomics, but avoid for new code.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/constants.go`
- Purpose: COM/OLE constants and type identifiers.
- Key symbols/config: `CLSCTX_*`, `COINIT_*`, `DISPATCH_*`, HRESULT codes, `VT` enum, `DISPID_*`, SAFEARRAY flags.
- Dependencies: Used throughout syscall wrappers and VARIANT conversion.
- Integration role: Shared protocol vocabulary across the package.
- Risks: Misuse of bit flags or wrong `VT` type causes subtle marshaling bugs.
- Study notes: Keep open while reviewing `invoke` and `VARIANT.Value()` paths.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/error.go`
- Purpose: COM error model wrapper (`OleError`).
- Key symbols/config: `NewError*`, `Code`, `String`, `Description`, `SubError`.
- Dependencies: `errstr` platform function.
- Integration role: Standard error transport for HRESULT failures.
- Risks: Output quality depends on OS-specific `errstr`; sparse details on non-Windows.
- Study notes: `subError` is key for preserving `EXCEPINFO` detail from `IDispatch::Invoke`.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/error_func.go`
- Purpose: Non-Windows fallback for error string conversion.
- Key symbols/config: `errstr(errno int) string { return "" }`.
- Dependencies: None.
- Integration role: Keeps build compatibility with minimal behavior.
- Risks: Error messages become opaque on non-Windows.
- Study notes: Expect low observability when debugging COM calls off Windows.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/error_windows.go`
- Purpose: Windows HRESULT-to-string translation using `FormatMessage`.
- Key symbols/config: `errstr`, flags `FORMAT_MESSAGE_FROM_SYSTEM|...`.
- Dependencies: `syscall`, UTF-16 decoding.
- Integration role: Improves diagnostics in `OleError.String()`.
- Risks: Message availability depends on system catalogs; trims CR/LF only.
- Study notes: Good first stop for interpreting HRESULTs in logs.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/guid.go`
- Purpose: GUID type, parsing, formatting, comparison, and predefined interface/class IDs.
- Key symbols/config: `GUID`, `NewGUID`, `String`, `IsEqualGUID`, many `IID_*`/test CLSIDs.
- Dependencies: Internal hex decode/encode helpers.
- Integration role: Fundamental identity type for COM interface querying/activation.
- Risks: `NewGUID` returns `nil` on malformed input; global vars assume valid literals.
- Study notes: Parsing accepts 32/36/38-char forms; useful for interop input sanitation.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpoint.go`
- Purpose: Struct/vtable definitions for COM `IConnectionPoint`.
- Key symbols/config: `IConnectionPoint`, `IConnectionPointVtbl`, `VTable()`.
- Dependencies: `IUnknown` base layout, `unsafe`.
- Integration role: Event subscription plumbing interface surface.
- Risks: Correct vtable layout is critical; any mismatch causes crashy syscalls.
- Study notes: Behavior implemented in platform-specific files.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpoint_func.go`
- Purpose: Non-Windows stubs for `IConnectionPoint`.
- Key symbols/config: `GetConnectionInterface`, `Advise`, `Unadvise`, `EnumConnections`.
- Dependencies: `E_NOTIMPL`.
- Integration role: Compile-time compatibility.
- Risks: Silent zero return from `GetConnectionInterface` may mislead callers.
- Study notes: Treat as unsupported on non-Windows.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpoint_windows.go`
- Purpose: Windows syscalls for connection-point subscription APIs.
- Key symbols/config: `Advise`, `Unadvise`; `GetConnectionInterface` marked questionable in comment.
- Dependencies: `syscall.Syscall`, unsafe pointers.
- Integration role: Supports COM event sink hookups.
- Risks: `GetConnectionInterface` implementation appears incorrect (`release(...)`); `EnumConnections` not implemented.
- Study notes: High-risk area if eventing is required.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer.go`
- Purpose: Definitions for `IConnectionPointContainer`.
- Key symbols/config: vtable with `EnumConnectionPoints`, `FindConnectionPoint`.
- Dependencies: `IUnknown` embedding.
- Integration role: Discovery entrypoint for event connection points.
- Risks: Structural misuse can invalidate all event integrations.
- Study notes: Functional method coverage is partial.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer_func.go`
- Purpose: Non-Windows stubs for container methods.
- Key symbols/config: both methods return `E_NOTIMPL`.
- Dependencies: error constants.
- Integration role: API completeness for build portability.
- Risks: No runtime support outside Windows.
- Study notes: Expected behavior for this package pattern.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iconnectionpointcontainer_windows.go`
- Purpose: Windows implementation of `FindConnectionPoint`.
- Key symbols/config: `FindConnectionPoint` syscall; `EnumConnectionPoints` still `E_NOTIMPL`.
- Dependencies: vtable/syscall/unsafe.
- Integration role: Enables targeted lookup by IID.
- Risks: Incomplete interface coverage limits advanced event enumeration.
- Study notes: Sufficient for direct IID-based subscription flows.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/idispatch.go`
- Purpose: High-level wrapper around COM `IDispatch`.
- Key symbols/config: `GetIDsOfName`, `Invoke`, `InvokeWithOptionalArgs`, `CallMethod`, `GetProperty`, `PutProperty`.
- Dependencies: platform-specific helpers (`getIDsOfName`, `invoke`, etc.).
- Integration role: Core late-binding automation path for COM scripting-style access.
- Risks: Assumes first returned DISPID exists; optional-args workaround can hide API misuse.
- Study notes: Primary entry for most dynamic COM interactions.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/idispatch_func.go`
- Purpose: Non-Windows stubs for dispatch helpers.
- Key symbols/config: all helpers return `E_NOTIMPL`.
- Dependencies: shared errors.
- Integration role: Compile compatibility.
- Risks: Consumers may only fail at runtime if platform assumptions are wrong.
- Study notes: Consistent with package’s NOOP portability approach.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/idispatch_windows.go`
- Purpose: Full Windows `IDispatch` implementation including argument marshaling to `VARIANT`.
- Key symbols/config: `getIDsOfName`, `getTypeInfo*`, `invoke`; massive type-switch over Go types.
- Dependencies: `syscall`, `unsafe`, `math/big`, `time`, SAFEARRAY helpers, `EXCEPINFO`.
- Integration role: Critical conversion boundary between Go values and COM invocation ABI.
- Risks: `default: panic("unknown type")`; unsafe pointer/byref handling; memory lifecycle around BSTR/SafeArray must remain exact.
- Study notes: Most complex file; key for debugging invocation/type conversion bugs.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/ienumvariant.go`
- Purpose: Definitions for COM `IEnumVARIANT`.
- Key symbols/config: vtable methods `Next/Skip/Reset/Clone`.
- Dependencies: `IUnknown`.
- Integration role: Supports COM collection enumeration patterns.
- Risks: ABI layout sensitivity.
- Study notes: Actual behavior in platform-specific files.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/ienumvariant_func.go`
- Purpose: Non-Windows stubs for enumerator methods.
- Key symbols/config: returns `E_NOTIMPL`, null variant.
- Dependencies: variant constructors.
- Integration role: Build portability.
- Risks: No functional enumeration cross-platform.
- Study notes: Expected for COM-bound functionality.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/ienumvariant_windows.go`
- Purpose: Windows syscall wrappers for `IEnumVARIANT`.
- Key symbols/config: `Clone`, `Reset`, `Skip`, `Next`.
- Dependencies: `syscall`, `unsafe`, HRESULT translation.
- Integration role: Enables COM collection iteration from Go.
- Risks: Caller must clear/release returned VARIANT/resources appropriately.
- Study notes: Pair with `variant.go` and `safearrayconversion.go`.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iinspectable.go`
- Purpose: Definitions for WinRT `IInspectable`.
- Key symbols/config: methods `GetIIds`, `GetRuntimeClassName`, `GetTrustLevel`.
- Dependencies: `IUnknown`.
- Integration role: Base interface for WinRT object inspection.
- Risks: WinRT-specific; non-Windows path unsupported.
- Study notes: Used by `winrt.go` activation helpers.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iinspectable_func.go`
- Purpose: Non-Windows stubs for `IInspectable`.
- Key symbols/config: all return `E_NOTIMPL`.
- Dependencies: shared error model.
- Integration role: API presence without functionality.
- Risks: Runtime unsupported off Windows.
- Study notes: Straightforward fallback.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iinspectable_windows.go`
- Purpose: Windows implementations for WinRT inspection calls.
- Key symbols/config: `GetIids` (binary decode GUID array), `GetRuntimeClassName` (HString), `GetTrustLevel`.
- Dependencies: `syscall`, `bytes/binary`, `reflect`, `CoTaskMemFree`, HString helpers.
- Integration role: Introspection support after WinRT activation/factory retrieval.
- Risks: Reflect-based slice construction and memory ownership are delicate.
- Study notes: Good example of COM-allocated buffer handling in Go.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iprovideclassinfo.go`
- Purpose: Definitions and wrapper for `IProvideClassInfo`.
- Key symbols/config: `GetClassInfo` delegates to `getClassInfo`.
- Dependencies: `IUnknown`, `ITypeInfo`.
- Integration role: Enables retrieving type metadata from COM objects.
- Risks: Depends on object supporting this optional interface.
- Study notes: Useful for metadata-driven automation tooling.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iprovideclassinfo_func.go`
- Purpose: Non-Windows stub for `getClassInfo`.
- Key symbols/config: always `E_NOTIMPL`.
- Dependencies: none beyond errors.
- Integration role: compile compatibility.
- Risks: none beyond unsupported runtime.
- Study notes: standard pattern file.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iprovideclassinfo_windows.go`
- Purpose: Windows syscall for `GetClassInfo`.
- Key symbols/config: `getClassInfo` calling vtable method.
- Dependencies: `syscall`, `unsafe`.
- Integration role: bridge to `ITypeInfo` for reflection-like COM access.
- Risks: caller must manage returned interface lifetime.
- Study notes: compact, low abstraction layer.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/itypeinfo.go`
- Purpose: Definitions for COM `ITypeInfo` and full vtable layout.
- Key symbols/config: many metadata/query methods listed; `VTable()`.
- Dependencies: `IUnknown`.
- Integration role: foundational for COM type library introspection.
- Risks: layout must match ABI exactly.
- Study notes: only a subset implemented in this repo snapshot.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/itypeinfo_func.go`
- Purpose: Non-Windows stub for `GetTypeAttr`.
- Key symbols/config: returns `E_NOTIMPL`.
- Dependencies: none.
- Integration role: API presence for compilation.
- Risks: runtime no-op behavior.
- Study notes: incomplete outside Windows by design.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/itypeinfo_windows.go`
- Purpose: Windows syscall wrapper for `ITypeInfo.GetTypeAttr`.
- Key symbols/config: `GetTypeAttr` returns `*TYPEATTR`.
- Dependencies: `syscall`, `unsafe`.
- Integration role: first step into COM type metadata.
- Risks: likely requires corresponding release call (`ReleaseTypeAttr`) not shown here.
- Study notes: memory ownership needs careful follow-up in callers.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iunknown.go`
- Purpose: Core COM base interface model and generic operations.
- Key symbols/config: `IUnknown`, `IUnknownVtbl`, `QueryInterface`, `AddRef`, `Release`, helper interface casts.
- Dependencies: reflection-based helper + platform implementations.
- Integration role: root primitive underpinning all COM interface types.
- Risks: Incorrect reference counting causes leaks or use-after-free.
- Study notes: Understand this before auditing any higher-level interface file.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iunknown_func.go`
- Purpose: Non-Windows stubs for IUnknown operations.
- Key symbols/config: query methods return `E_NOTIMPL`, refcount ops return `0`.
- Dependencies: shared error constants.
- Integration role: cross-platform compile.
- Risks: zero refcount semantics may hide lifecycle misuse in tests.
- Study notes: do not treat as behavioral equivalent.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/iunknown_windows.go`
- Purpose: Windows syscall/reflection implementation of `IUnknown` methods.
- Key symbols/config: `reflectQueryInterface`, `queryInterface`, `addRef`, `release`.
- Dependencies: `syscall`, `reflect`, `unsafe`.
- Integration role: execution path for nearly every COM call chain.
- Risks: reflection/unsafe pointer math is brittle; wrong pointer target can crash process.
- Study notes: critical for debugging interface cast failures.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/ole.go`
- Purpose: Core COM struct definitions (`DISPPARAMS`, `EXCEPINFO`, metadata structs, message structs).
- Key symbols/config: `EXCEPINFO.renderStrings/Clear/Error`, `TYPEATTR`, `METHODDATA`, `INTERFACEDATA`.
- Dependencies: string utilities and BSTR memory APIs.
- Integration role: shared ABI-compatible struct layer used by invocation/typeinfo code.
- Risks: field ordering/layout must remain exact; mixed “Go-specific part” in `EXCEPINFO` requires care.
- Study notes: `EXCEPINFO` lifecycle handling is key to safe error reporting.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/safearray.go`
- Purpose: SAFEARRAY data structure definitions and backward-compat aliases.
- Key symbols/config: `SafeArray`, `SafeArrayBound`, aliases `SAFEARRAY*`.
- Dependencies: used by variant/conversion/helpers.
- Integration role: baseline struct model for COM array interop.
- Risks: `Data` and `Bounds` fields are low-level and architecture-sensitive.
- Study notes: functional operations are in `_windows`/`_func` files.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/safearray_func.go`
- Purpose: Non-Windows stubs for the full SAFEARRAY API surface.
- Key symbols/config: extensive `safeArray*` methods all returning `E_NOTIMPL`.
- Dependencies: `unsafe` and error model.
- Integration role: keeps API compile-complete.
- Risks: callers may not check errors and mis-handle dummy values.
- Study notes: broad method list doubles as map of intended Windows coverage.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/safearray_windows.go`
- Purpose: Windows bindings for SAFEARRAY allocation/access/copy/destroy and metadata queries.
- Key symbols/config: `procSafeArray*` DLL procs; `safeArrayCreate*`, `safeArrayGet*`, `safeArrayPutElement`.
- Dependencies: `oleaut32`, unsafe pointer conversions, HRESULT helper.
- Integration role: backing layer for array marshaling in dispatch invoke and conversion helpers.
- Risks: pointer conversions in `safeArrayCreate`/`GetDim`/`GetElementSize` are subtle; leaks possible without explicit destroy.
- Study notes: inspect with `safearrayconversion.go` to trace end-to-end array flow.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/safearrayconversion.go`
- Purpose: High-level conversion helper from `SafeArray` to Go slices/values.
- Key symbols/config: `ToStringArray`, `ToByteArray`, `ToValueArray`, `TotalElements`, `Release`.
- Dependencies: `safeArrayGet*` APIs, `VARIANT.Value()`.
- Integration role: convenience layer for COM return values containing arrays.
- Risks: ignores many returned errors; only dimension index `1` effectively used; unsupported VT types silently dropped.
- Study notes: useful but not robust for strict/error-sensitive code.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/safearrayslices.go`
- Purpose: Convert Go slices to SAFEARRAYs (Windows only).
- Key symbols/config: `safeArrayFromByteSlice`, `safeArrayFromStringSlice`.
- Dependencies: `safeArrayCreateVector`, `safeArrayPutElement`, `SysAllocStringLen`.
- Integration role: supports `[]byte`/`[]string` argument marshaling in dispatch invoke.
- Risks: panic on allocation failure; BSTR lifetime relies on SAFEARRAY cleanup path.
- Study notes: important companion to `IDispatch` parameter conversion.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/utility.go`
- Purpose: Utility conversions and HRESULT helper.
- Key symbols/config: `ClassIDFrom`, `LpOleStrToString`, `BstrToString`, `convertHresultToError`.
- Dependencies: UTF-16 decoding, low-level string length functions.
- Integration role: common conversion glue used across COM/WinRT/error paths.
- Risks: `BytePtrToString` uses fixed `[10000]` bound and can overrun assumptions if malformed pointer.
- Study notes: conversion helpers are hot-path for user-visible values/errors.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variables.go`
- Purpose: Windows lazy DLL handles.
- Key symbols/config: `modcombase`, `modkernel32`, `modole32`, `modoleaut32`, `moduser32`.
- Dependencies: `golang.org/x/sys/windows`.
- Integration role: shared proc loader state for syscall wrappers.
- Risks: load/runtime failures surface at call time; Windows-only compile gate required.
- Study notes: starting point for locating external API dependencies.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant.go`
- Purpose: VARIANT constructors, converters, and generic value extraction.
- Key symbols/config: `NewVariant`, `ToIUnknown`, `ToIDispatch`, `ToArray`, `ToString`, `Value`.
- Dependencies: `VariantClear`, date conversion, SAFEARRAY helper, unsafe casts.
- Integration role: central type bridge for COM return/argument handling.
- Risks: `Value()` supports subset; unsupported `VT`s return `nil`; pointer-based conversions require valid ownership.
- Study notes: map `VT` constants to expected Go output here.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_386.go`
- Purpose: 32-bit VARIANT struct layout.
- Key symbols/config: `VARIANT` field order and sizes for `386`.
- Dependencies: architecture build tags.
- Integration role: ABI correctness for syscall marshaling.
- Risks: Any layout drift breaks COM interop silently/crashingly.
- Study notes: compare with other arch files for padding differences.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_amd64.go`
- Purpose: amd64 VARIANT layout with extra padding.
- Key symbols/config: trailing `_ [8]byte` alignment.
- Dependencies: architecture tag.
- Integration role: correct 64-bit ABI struct alignment.
- Risks: wrong padding would corrupt calls/results.
- Study notes: explains architecture-specific file split.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_arm.go`
- Purpose: ARM VARIANT layout.
- Key symbols/config: compact 16-byte representation similar to 386.
- Dependencies: arch tag.
- Integration role: ARM COM ABI compatibility.
- Risks: alignment assumptions must match Windows ARM ABI.
- Study notes: one of several per-arch ABI declarations.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_arm64.go`
- Purpose: ARM64 VARIANT layout with 8-byte padding.
- Key symbols/config: `//go:build arm64` + legacy build tag.
- Dependencies: arch tag system.
- Integration role: ARM64 ABI compliance.
- Risks: dual build tags must stay consistent with toolchain expectations.
- Study notes: mirrors amd64 padding pattern.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_date_386.go`
- Purpose: Convert COM `VT_DATE` to `time.Time` on windows/386.
- Key symbols/config: split `uint64` into two `uint32` args for syscall.
- Dependencies: `procVariantTimeToSystemTime`, `syscall.Systemtime`.
- Integration role: used by `VARIANT.Value()` for date decoding.
- Risks: on failure returns `time.Now()` plus error; callers ignoring error get misleading timestamps.
- Study notes: architecture-specific syscall signature handling.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_date_amd64.go`
- Purpose: `VT_DATE` conversion for windows/amd64.
- Key symbols/config: passes 64-bit value directly to proc call.
- Dependencies: same conversion proc/systemtime.
- Integration role: date decoding path for 64-bit Windows.
- Risks: same “fallback to now” ambiguity on failure.
- Study notes: compare with 32-bit forms to understand calling convention differences.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_date_arm.go`
- Purpose: `VT_DATE` conversion for windows/arm.
- Key symbols/config: split high/low words like 386.
- Dependencies: variant time proc.
- Integration role: ARM date handling in `VARIANT.Value`.
- Risks: fallback behavior may hide conversion failures.
- Study notes: repeated logic suggests potential refactor opportunity.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_date_arm64.go`
- Purpose: `VT_DATE` conversion for windows/arm64.
- Key symbols/config: uses split words even on arm64.
- Dependencies: syscall/systemtime.
- Integration role: arm64 date extraction path.
- Risks: same fallback semantics and error ambiguity.
- Study notes: build tags include both new and old syntax.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_ppc64le.go`
- Purpose: ppc64le VARIANT layout definition.
- Key symbols/config: includes trailing padding field.
- Dependencies: arch build tag.
- Integration role: compile/ABI support for that architecture.
- Risks: niche architecture likely less runtime-tested.
- Study notes: layout mirrors amd64/arm64 shape.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/variant_s390x.go`
- Purpose: s390x VARIANT layout definition.
- Key symbols/config: same padded structure pattern.
- Dependencies: arch build tag.
- Integration role: enables cross-arch compilation.
- Risks: likely minimal CI coverage for COM runtime on this arch.
- Study notes: mostly ABI housekeeping.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/vt_string.go`
- Purpose: generated `String()` method for `VT` enum.
- Key symbols/config: compressed name/index tables, fallback `fmt.Sprintf("VT(%d)")`.
- Dependencies: `stringer` generation.
- Integration role: improves debugging/log readability for variant types.
- Risks: must be regenerated if constants change.
- Study notes: safe autogenerated file; avoid manual edits.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/winrt.go`
- Purpose: Windows Runtime activation and HSTRING utilities.
- Key symbols/config: `RoInitialize`, `RoActivateInstance`, `RoGetActivationFactory`, `HString` lifecycle helpers.
- Dependencies: `combase.dll` procs, `IInspectable`, UTF-16 conversions.
- Integration role: extends package beyond classic COM into WinRT APIs.
- Risks: HSTRING lifecycle must be balanced; activation class names/IIDs must be exact.
- Study notes: entrypoint for UWP/WinRT interop patterns.

### `sources/virtualization-containers/podman/vendor/github.com/go-ole/go-ole/winrt_doc.go`
- Purpose: Non-Windows stubs for WinRT API surface.
- Key symbols/config: all functions return `E_NOTIMPL`, empty `HString.String()`.
- Dependencies: shared error constants.
- Integration role: preserves buildability on non-Windows.
- Risks: runtime behavior intentionally unavailable.
- Study notes: consistent with package-wide portability shim design.

