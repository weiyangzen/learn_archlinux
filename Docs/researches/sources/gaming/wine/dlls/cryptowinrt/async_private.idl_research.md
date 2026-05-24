# Research: sources/gaming/wine/dlls/cryptowinrt/async_private.idl

Source group: `group-018583-cea7247ec50c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptowinrt/Makefile.in`
- Purpose: Build definition for `cryptowinrt.dll` in Wine’s WinRT crypto area.
- Important config: `MODULE = cryptowinrt.dll`, `IMPORTS = combase bcrypt uuid`, `DELAYIMPORTS = crypt32`.
- Source composition: `async.c`, `async_private.idl`, `classes.idl`, `credentials.c`, `main.c`.
- Integration role: Pulls together activation factories + async plumbing into one DLL exposed via WinRT activation.
- Risk/study notes: Delay-loading `crypt32` implies base64/crypto string paths can fail later at call-time; worth checking fallback/error mapping coverage.

## `sources/gaming/wine/dlls/cryptowinrt/async.c`
- Purpose: Internal WinRT async framework used to implement `IAsyncOperation<T>` behavior (currently wrapped for `boolean`).
- Important symbols: `struct async_info`, `IAsyncInfoImpl` vtbl (`Completed`, `Result`, `Start`), `async_info_complete()`, `async_operation_boolean_create()`, `HANDLER_NOT_SET`, `Closed` sentinel.
- Concurrency/lifecycle: Uses `CRITICAL_SECTION`, `TP_WORK` threadpool work item, explicit ref-hold in `Start`, callback invocation outside lock to avoid deadlock/reentrancy.
- Status model: Starts in `Started`; transitions to `Completed`/`Error` based on callback HRESULT; supports `Canceled` flag and `Closed` terminal state checks.
- Dependencies: COM/WinRT (`IInspectable`, `IAsyncInfo`), `PROPVARIANT`, threadpool APIs, Wine helper macros from `private.h`.
- Integration role: Shared async substrate consumed by credentials APIs (`IsSupportedAsync`) and potentially future crypto WinRT async methods.
- Risks: `GetIids`/`GetTrustLevel` stubs on wrapper object; `IAsyncInfo::Id` hardcoded to `1`; cancellation is state-only (no cooperative cancel callback); HRESULT/`STATUS_PENDING` contract is custom and must be followed by callers.

## `sources/gaming/wine/dlls/cryptowinrt/async_private.idl`
- Purpose: Defines internal (Wine-specific) async interface contract to avoid full generic WinRT delegate complexity.
- Important symbols: `Wine.Internal.AsyncOperationCompletedHandlerImpl`, `interface IAsyncInfoImpl` (UUID `d81ab70d-82e0-481c-983d-401225d98a2c`), `async_operation_callback` typedef.
- Dependencies: `propidl.idl`, `inspectable.idl`, `asyncinfo.idl`, `windowscontracts.idl`.
- Integration role: ABI bridge between IDL-generated interfaces and `async.c` runtime implementation.
- Risks/study notes: Internal namespace/type-pruning is pragmatic but non-public; keep compatible with generated headers used by `private.h`.

## `sources/gaming/wine/dlls/cryptowinrt/classes.idl`
- Purpose: Declares WinRT runtime classes exposed by this DLL for registration/activation.
- Important symbols: `Windows.Security.Cryptography.CryptographicBuffer`, `Windows.Security.Credentials.KeyCredentialManager`.
- Dependencies: `windows.security.cryptography.idl`, `windows.security.credentials.idl`.
- Integration role: Aligns WinRT class metadata with `DllGetActivationFactory` class-name dispatch in `main.c`.
- Risks/study notes: Any class-name mismatch between IDL-generated runtime constants and dispatch strings breaks activation.

## `sources/gaming/wine/dlls/cryptowinrt/credentials.c`
- Purpose: Implements activation factory + static interface for `KeyCredentialManager`.
- Important symbols: `struct credentials_statics`, `credentials_activation_factory`, `credentials_statics_IsSupportedAsync()`, `is_supported_async()`.
- Implemented behavior: `IsSupportedAsync` only; returns async boolean `FALSE` (via shared async framework).
- Stubbed behavior: `RenewAttestationAsync`, `RequestCreateAsync`, `OpenAsync`, `DeleteAsync`, plus several `IInspectable` factory methods return `E_NOTIMPL`.
- Dependencies: `private.h`, Wine debug macros, async helper `async_operation_boolean_create`.
- Integration role: Provides minimal API surface needed by callers checking support capability.
- Risks: Functional gap is large for real credential workflows; callers relying on key creation/open/delete will fail fast with `E_NOTIMPL`.

## `sources/gaming/wine/dlls/cryptowinrt/cryptowinrt.spec`
- Purpose: Export map for DLL entry points.
- Important symbols: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject` (all marked `-private`).
- Integration role: Connects Wine loader/COM machinery to this module’s activation/class-object implementation.
- Risks/study notes: `DllCanUnloadNow` is exported but implementation is not shown in provided files; verify it exists elsewhere in build outputs.

## `sources/gaming/wine/dlls/cryptowinrt/main.c`
- Purpose: Core module entry implementation for WinRT crypto class activation and `CryptographicBuffer` statics.
- Important symbols: `struct cryptobuffer_factory`, `cryptobuffer_activation_factory`, `DllGetActivationFactory()`, `DllGetClassObject()`.
- Implemented methods: `GenerateRandomNumber` (uses `BCryptGenRandom`), `EncodeToBase64String` (uses `IBufferByteAccess` + `CryptBinaryToStringW` + HSTRING buffer APIs).
- Stubbed methods: Most `ICryptographicBufferStatics` methods (`Compare`, random buffer creation, hex/base64 decode, conversion APIs) and most factory `IInspectable` helpers.
- Dependencies: `bcrypt.h`, `wincrypt.h`, WinRT headers (`windows.security.cryptography.h`, `robuffer.h`), external `credentials_activation_factory`.
- Integration role: Activation router for two runtime classes: `CryptographicBuffer` and `KeyCredentialManager`.
- Risks: `GenerateRandomNumber` ignores `BCryptGenRandom` return status and always returns `S_OK`; broad `E_NOTIMPL` coverage may break apps expecting fuller WinRT crypto behavior.

## `sources/gaming/wine/dlls/cryptowinrt/private.h`
- Purpose: Internal shared header wiring WinRT/COM includes, async declarations, and interface-forwarding helper macros.
- Important symbols: `async_operation_boolean_create` declaration, `credentials_activation_factory` extern, `DEFINE_IINSPECTABLE`, `DEFINE_IINSPECTABLE_OUTER`.
- Dependencies: Base Win32 headers, WinRT headers (`windows.foundation`, `windows.storage.streams`, `windows.security.credentials`), generated `async_private.h`.
- Integration role: Reduces boilerplate for COM/WinRT interface forwarding and centralizes module-private contracts.
- Risks/study notes: Macro-heavy forwarding can obscure ownership paths; useful to trace `expr` argument carefully when debugging refcount/outer-interface behavior.

