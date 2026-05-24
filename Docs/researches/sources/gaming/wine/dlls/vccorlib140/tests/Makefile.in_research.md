# Research: sources/gaming/wine/dlls/vccorlib140/tests/Makefile.in

Source group: `group-019579-68476d9a8cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/vccorlib140/tests/Makefile.in`

**Purpose**
- Declares the Wine test DLL target for `vccorlib140` and includes the single test source file.

**Important configuration**
- `TESTDLL = vccorlib140.dll`: test module identity.
- `IMPORTS = combase ole32 oleaut32 user32 uuid`: links required COM/WinRT and utility system DLLs.
- `SOURCES = vccorlib.c`: all test coverage is in one compilation unit.

**Dependencies / integration role**
- Integrates into Wine’s `dlls/*/tests` harness; this Makefile is the entrypoint for building/running these tests in Wine CI and local test runs.

**Risks**
- Very low in this file itself; main risk is hidden coupling to runtime imports and symbol availability tested in `vccorlib.c`.

**Study notes**
- Treat this file as build wiring only; actual behavioral expectations are entirely in `vccorlib.c`.

---

## FILE: `sources/gaming/wine/dlls/vccorlib140/tests/vccorlib.c`

**Purpose**
- Comprehensive ABI/behavior test suite for `vccorlib140.dll` (C++/CX/WinRT support runtime), validating allocation, weak refs, type metadata, exception objects, object/string conversion, delegate/event source behavior, and apartment marshaling semantics.

**Important symbols / configuration**
- Dynamic imports:
  - Core pointers like `pInitializeData`, `pCreateValue`, `pCreateException`, `p_EventSource*`, RTTI helpers (`p__RTtypeid`, `p_type_info_*`).
  - `init()` resolves many decorated exports via `GetProcAddress` with architecture-specific mangled names (`arm`, `x86`, `x64` branches).
- Test scaffolding:
  - Expectation macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`.
  - x86 `thiscall` thunk (`init_thiscall_thunk`) to call C++ instance methods correctly from C tests.
- Core local models:
  - `struct control_block` (weak/strong ref bookkeeping, inline/exception flags).
  - `struct unknown_impl`, `weakref_src_impl`, `platform_exception`, `tostring_impl`, delegate/event structs.
- Exception matrix:
  - `WINRT_EXCEPTIONS` macro list drives repeated constructor/message/RTTI assertions for many WinRT exception classes.
- Entrypoint:
  - `START_TEST(vccorlib)` executes all scenario tests in a fixed order.

**Dependencies**
- COM/WinRT APIs: `CoRegisterInitializeSpy`, `RoInitialize`, `IInspectable`, `IWeakReference`, `IActivationFactory`, `IPropertyValue`, `IRestrictedErrorInfo`, HSTRING APIs.
- CRT RTTI behavior via `msvcrt` (`__RTtypeid`, `type_info::name/raw_name/op==/op!=`).
- Wine harness: `wine/test.h`, `ok/todo_wine/skip/winetest_push_context`.

**Integration role**
- Acts as a compatibility contract for Wine’s `vccorlib140` implementation versus native Windows behavior, including subtle ABI/layout details not obvious from public docs.
- Guards regressions in:
  - object lifetime and weak-ref semantics,
  - platform exception object layout/RTTI and error propagation,
  - event source copy-on-write and apartment-aware delegate marshaling.

**Risks / fragility points**
- High ABI fragility:
  - Relies on decorated C++ symbol names and calling conventions per architecture.
  - Uses internal layout assumptions (pointer back-references, `exception_inner`, RTTI tables/offsets).
- Platform variance:
  - Contains `todo_wine` and `broken(...)` cases acknowledging native-version/arch differences.
- Concurrency/apartment timing:
  - `EventSource` marshaling tests depend on COM apartment setup and message pumping (`flush_events`), which can be timing-sensitive.
- Undocumented behavior coupling:
  - Some expectations intentionally mirror observed native quirks (e.g., weak resolve output pointer handling).

**Study notes**
- Best reading path:
  1. `init()` symbol loading and architecture branches.
  2. `test_InitializeData` + `InitializeSpy` for COM init policy.
  3. Allocation/weak-ref tests (`test_Allocate*`, `test_GetWeakReference`) to learn lifetime model.
  4. Type/value/string tests (`test___abi_make_type_id`, `test_CreateValue`, `test___abi_ObjectToString`, `test_ToString`).
  5. Exception deep dive (`test_exceptions`) for layout + RTTI + restricted error info.
  6. Event/delegate tests (`test_EventSource*`) for copy-on-write and marshaling semantics.
- This file is both a behavior spec and reverse-engineered ABI map; preserving intent is more important than cosmetic refactors.

