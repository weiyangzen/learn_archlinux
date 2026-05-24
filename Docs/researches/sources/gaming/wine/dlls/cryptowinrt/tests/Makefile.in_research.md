# Research: sources/gaming/wine/dlls/cryptowinrt/tests/Makefile.in

Source group: `group-018584-25be01ab4dd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/cryptowinrt/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `cryptowinrt` and its source list.

**Important symbols/configuration**
- `TESTDLL = cryptowinrt.dll`: binds this test to the `cryptowinrt` DLL test target.
- `IMPORTS = combase`: links against COM/WinRT base APIs.
- `SOURCES = crypto.c`: single test translation unit.

**Dependencies**
- Build-time dependency on Wine test infrastructure and `combase` import library.

**Integration role**
- Entry point for Wine’s test build system to compile and run `crypto.c` under the `cryptowinrt` test suite.

**Risks**
- Minimal file-level risk; if `combase` import changes or test source list drifts, tests may fail to link/build.

**Study notes**
- This file indicates tests are intentionally WinRT-focused (`combase` + runtime class activation in source).

---

## FILE: `sources/gaming/wine/dlls/cryptowinrt/tests/crypto.c`

**Purpose**
- Validates WinRT cryptography and credential APIs exposed through Wine’s `cryptowinrt` path, with emphasis on activation, interface shape, async behavior, and concrete data encoding.

**Important symbols/configuration**
- `load_combase_functions()`: dynamically resolves `WindowsDeleteString` and `WindowsGetStringRawBuffer` from `combase.dll`; skips tests if unavailable.
- `check_interface_()`: asserts `QueryInterface` success for expected COM/WinRT interfaces.
- `check_runtimeclass_()`: checks `IInspectable::GetRuntimeClassName`.
- `check_bool_async_()`: validates `IAsyncInfo` + `IAsyncOperation<boolean>` state machine and `GetResults` semantics across statuses.
- `struct bool_async_handler` + vtable: custom completion handler capturing callback invocation, async pointer, and status.
- `test_CryptobufferStatics()`: tests `Windows.Security.Cryptography.CryptographicBuffer::EncodeToBase64String` for null, empty, and populated buffers.
- `test_Credentials_Statics()`: tests `Windows.Security.Credentials.KeyCredentialManager::IsSupportedAsync`, completion handler behavior, re-assignment rejection, cancel/close behavior.
- `START_TEST(crypto)`: `RoInitialize(RO_INIT_MULTITHREADED)` setup and teardown with `RoUninitialize()`.

**Dependencies**
- WinRT/COM headers and interfaces: `roapi.h`, `windows.foundation.h`, `windows.storage.streams.h`, `windows.security.cryptography.h`, `windows.security.credentials.h`.
- Buffer interop via `robuffer.h` and `IBufferByteAccess`.
- Wine test framework macros: `ok`, `todo_wine_if`, `broken`, `win_skip`, `trace`.

**Integration role**
- Acts as conformance/regression coverage for Wine’s WinRT implementation behavior against Windows expectations, including tolerated divergence markers (`broken`, `todo_wine_if`).

**Risks**
- Timing sensitivity: async completion waits with fixed 1000 ms timeout may be flaky on slow environments.
- Platform variance: runtime class registration checks can skip major portions (`REGDB_E_CLASSNOTREG`), reducing effective coverage.
- Intentional compatibility allowances (`broken`, `todo_wine_if`) may hide regressions if overused.
- Reference count assertions (`Release` expected values) can be brittle across implementation changes.

**Study notes**
- Good example of Wine’s compatibility-testing style: strict assertions plus explicit tolerated Windows/Wine differences.
- The async checks document expected lifecycle contracts (`Started/Completed/Error/Canceled/Closed`) and illegal-call behavior after close.
- Base64 fixture `AAECAwQFBgcICQoLDA0ODw==` confirms byte-order/content for `0..15` input sequence.

