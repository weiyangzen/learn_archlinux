# Research: sources/gaming/wine/dlls/combase/tests/wine.combase.test.spec

Source group: `group-018519-c1f589608543`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/combase/tests/Makefile.in`
**Purpose**
Build definition for the `combase` test DLL and test binaries in Wine’s test harness.

**Important symbols/config**
- `TESTDLL = combase.dll`: declares target module under test.
- `IMPORTS = combase uuid user32`: links tests against COM base APIs, UUID definitions, and window/message APIs.
- `SOURCES`: includes resource, runtime activation tests, string tests, and a helper test DLL/spec.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Source files listed must stay consistent with exported spec and manifest resources.

**Integration role**
Central composition point: ties together `roapi.c`/`string.c` test executables with the helper in-proc activatable test DLL (`wine.combase.test.*`) and manifest resource.

**Risks**
- Missing/renamed source entries silently dropping test coverage.
- Import list drift (e.g., user32 needed for message pumping in threading tests).

**Study notes**
- This file tells you the test surface at a glance: WinRT activation path + HSTRING behavior + custom test activation DLL.

---

## `sources/gaming/wine/dlls/combase/tests/combase.manifest`
**Purpose**
Declares WinRT activatable classes for the helper test DLL (`wine.combase.test.dll`).

**Important symbols/config**
- Assembly identity: `name="wine.combase.test"`, wildcard architecture.
- `<file name="wine.combase.test.dll">` with three classes:
  - `Wine.Test.Missing`
  - `Wine.Test.Class`
  - `Wine.Test.Trusted`
- `threadingModel="both"` for all classes.

**Dependencies**
- Consumed by resource script (`combase.rc`) and runtime activation tests (`roapi.c`).
- Class names must match string literals used in `DllGetActivationFactory`.

**Integration role**
Provides registration metadata that Ro* APIs consult for activation factory resolution in tests.

**Risks**
- Manifest/class naming mismatch with `DllGetActivationFactory` behavior causes false negatives.
- `Wine.Test.Missing` is intentionally listed but not implemented in helper DLL; this is a deliberate negative-path probe.

**Study notes**
- Distinguishes “declared in manifest” from “implemented in DLL export behavior,” which is central to activation error-path testing.

---

## `sources/gaming/wine/dlls/combase/tests/combase.rc`
**Purpose**
Embeds the activation manifest into test resources.

**Important symbols/config**
- `1 RT_MANIFEST combase.manifest`
- `/* @makedep: combase.manifest */` tracks rebuild dependency.

**Dependencies**
- `winuser.h` for `RT_MANIFEST`.
- Manifest file content is compiled into resource section.

**Integration role**
Makes manifest discoverable by loader/resource APIs used during test setup.

**Risks**
- Resource ID/type changes would break manifest discovery at runtime.
- If resource embedding fails, activation tests may fail as class-not-registered regardless of combase correctness.

**Study notes**
- Minimal file, but essential bridge from XML metadata to runtime test behavior.

---

## `sources/gaming/wine/dlls/combase/tests/roapi.c`
**Purpose**
Comprehensive tests for WinRT/COM base runtime APIs: activation factories, implicit MTA behavior, agile references, and error-reporting flags.

**Important symbols/config**
- Helpers:
  - `EXPECT_REF` / `_expect_ref()` for COM refcount assertions.
  - `flush_events()` for message pumping around thread operations.
  - `load_resource()` extracts `wine.combase.test.dll` from `TESTDLL` resource.
- Major test blocks:
  - `test_ActivationFactories()`: `RoGetActivationFactory`, `RoActivateInstance`, manifest-driven classes.
  - `test_implicit_mta()`: apartment init semantics and cross-thread observation with `CoGetApartmentType`.
  - `test_RoGetAgileReference()`: behavior matrix across `AgileReferenceOptions`, STA/MTA transitions, agile vs non-agile objects, `INoMarshal`.
  - `test_RoGetErrorReportingFlags()`.
- Internal COM test doubles:
  - `unk_impl` + three `QueryInterface` variants (`IUnknown`, `INoMarshal`, `IAgileObject`).
- Uses `todo_wine` / `broken(...)` for known Windows/Wine divergence (including Win8/1809 notes).

**Dependencies**
- WinRT APIs: `roapi.h`, `roerrorapi.h`, `winstring.h`.
- COM apartment APIs (`CoInitializeEx`, `CoGetApartmentType`, TLS inspection through `NtCurrentTeb()->ReservedForOle`).
- Wine test framework macros (`ok`, `todo_wine`, contexts).
- Resource/Win32 file and threading APIs (`FindResourceW`, `CreateThread`, events, messages).

**Integration role**
Acts as behavioral conformance suite for combase runtime semantics and regression guard for subtle apartment/marshaling/refcount behavior.

**Risks**
- Timing/thread sensitivity: event/message waits can be flaky on slow/loaded environments.
- Refcount-based assertions are brittle if implementation strategy changes while still functionally correct.
- Test intentionally relies on internal TLS layout (`ReservedForOle`) and flags; potential fragility across platform internals.
- Known-version conditionals may mask new regressions if not revisited.

**Study notes**
- Start from `START_TEST(roapi)` to see execution order and setup/teardown (resource extraction then cleanup).
- The implicit-MTA section is the highest-value logic for COM apartment semantics.
- Agile reference tests encode expected identity vs proxy behavior across apartment boundaries.

---

## `sources/gaming/wine/dlls/combase/tests/string.c`
**Purpose**
Extensive unit coverage for HSTRING lifecycle, manipulation APIs, and RPC user-marshaling behavior.

**Important symbols/config**
- Core validator: `check_string()` verifies emptiness, embedded-null flag, raw buffer content, and null termination.
- Coverage areas:
  - Creation/deletion/reference (`WindowsCreateString`, `WindowsCreateStringReference`, `WindowsDeleteString`).
  - Duplication (`WindowsDuplicateString`) semantics for owned vs referenced strings.
  - Accessors and embedded null handling.
  - Buffer APIs (`WindowsPreallocateStringBuffer`, `WindowsPromoteStringBuffer`).
  - Substring/concat/compare/trim behaviors including null/empty edge cases.
  - Internal layout probing in `test_hstring_struct()` (flags, length, refcount assumptions).
  - RPC marshaling in `test_marshal()` via `HSTRING_UserSize/Marshal/Unmarshal/UserFree`, in-proc vs local contexts, alignment checks.
- Utility marshal setup: `init_user_marshal_cb()` with explicit `MIDL_STUB_MESSAGE`/`RPC_MESSAGE`.

**Dependencies**
- `winstring.h` API surface plus RPC/NDR marshal contracts.
- `wine/test.h` assertions/macros.
- CRT memory helpers (`calloc`, `memcmp`, etc.).

**Integration role**
Primary regression net for HSTRING correctness, especially edge conditions and ABI-level marshal format expectations.

**Risks**
- Struct-layout introspection (`hstring_private`) depends on implementation details; may fail on legitimate internal refactors.
- Marshaling tests assume exact wire shapes/alignment and context semantics.
- Null/empty aliasing expectations (`NULL` representing empty string) are strict and easy to regress.

**Study notes**
- `test_marshal()` is key if touching ABI boundaries.
- `test_hstring_struct()` is intentionally white-box; treat failures as either bug or contract drift requiring deliberate decision.

---

## `sources/gaming/wine/dlls/combase/tests/wine.combase.test.c`
**Purpose**
Implements helper test DLL exports used by activation tests to simulate activatable WinRT classes/factories.

**Important symbols/config**
- `struct factory` with `IActivationFactory` vtable, refcount, and `trusted` flag.
- `factory_QueryInterface()` supports `IUnknown`, `IInspectable`, `IAgileObject`, `IActivationFactory`.
- `factory_GetTrustLevel()` returns `BaseTrust` only for `trusted_factory`, otherwise `E_NOTIMPL`.
- Exported entry points:
  - `DllGetActivationFactory()` maps class strings:
    - `Wine.Test.Class` -> `class_factory`
    - `Wine.Test.Trusted` -> `trusted_factory`
    - else `REGDB_E_CLASSNOTREG`
  - `DllCanUnloadNow()` always `S_OK`
  - `DllGetClassObject()` stub (`CLASS_E_CLASSNOTAVAILABLE`)

**Dependencies**
- WinRT COM interfaces (`inspectable.h`, `roapi.h`, `winstring.h`).
- Debug tracing (`wine/debug.h`).

**Integration role**
Acts as controlled activation backend for `roapi.c` tests, including positive, missing, and trust-level-specific scenarios.

**Risks**
- Many interface methods are `E_NOTIMPL`; only activation-factory lookup path is intentionally implemented.
- `DllCanUnloadNow` unconditional `S_OK` is test-oriented, not production-like.
- Shared static factory instances rely on refcount discipline but never free.

**Study notes**
- This file and `combase.manifest` must stay name-synchronized.
- Trust-level test behavior is encoded via `trusted` boolean, not separate class implementation.

---

## `sources/gaming/wine/dlls/combase/tests/wine.combase.test.spec`
**Purpose**
Defines exported symbols/signatures for the helper test DLL used by activation tests.

**Important symbols/config**
- Private stdcall exports:
  - `DllCanUnloadNow()`
  - `DllGetActivationFactory(ptr ptr)`
  - `DllGetClassObject(ptr ptr ptr)`

**Dependencies**
- Must match function prototypes in `wine.combase.test.c`.
- Consumed by Wine build/export tooling for generated DLL export table.

**Integration role**
Ensures runtime can locate required COM/WinRT entry points when `roapi.c` loads/activates the test DLL.

**Risks**
- Signature mismatch between spec and C implementation can cause runtime call/ABI issues.
- Removing `DllGetActivationFactory` export breaks core activation test path.

**Study notes**
- Small but critical ABI contract file; treat changes as high-impact even if diff is tiny.

