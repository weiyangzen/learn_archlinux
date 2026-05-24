# Research: sources/gaming/wine/dlls/ole32/tests/moniker.c

Source group: `group-019294-56f71c25a018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ole32/tests/moniker.c`

### Purpose
Comprehensive Wine conformance test suite for `ole32` moniker behavior. It validates COM moniker implementations and helper APIs against Windows semantics, including parsing, binding, serialization, marshaling, ROT integration, comparison/equality, composition/reduction, and bind context behavior.

### Important symbols and configuration
- Compile flags/macros:
  - `_WIN32_DCOM`, `COBJMACROS`, `CONST_VTABLE` enable COM-style C calls and vtable definitions.
- Test scaffolding:
  - `check_interface`, `ok_ole_success`, `CHECK_EXPECTED_METHOD`, `TEST_MONIKER_TYPE`, `TEST_DISPLAY_NAME`.
  - `expected_method_list` drives strict call-order assertions for specific interaction paths.
- Custom test doubles:
  - `struct test_moniker` implements `IMoniker`, `IROTData`, `IOleItemContainer`, `IParseDisplayName`.
  - `struct test_factory` implements `IClassFactory` + `IExternalConnection` to verify ROT keep-alive/reference semantics.
  - `HeapUnknown` and `pm_obj` provide controlled `IUnknown` lifetimes/behavior.
- Moniker builders/helpers:
  - `create_antimoniker(level)`, `create_moniker_from_desc()` mini-DSL (`I`,`A`,`P`,`C`) for composing test moniker graphs.
  - `round_global_size()` normalizes `HGLOBAL` size comparisons.
- Large expected byte fixtures:
  - `expected_*_marshal_data`, `expected_*_saved_data`, `expected_*_comparison_data` for class/item/anti/generic-composite monikers.

### Dependencies
- Windows/COM APIs: `objbase.h`, `ocidl.h`, `olectl.h`, `comcat.h`, ROT (`IRunningObjectTable`), binding (`IBindCtx`), storage (`IStorage`), marshaling (`IMarshal`), streams (`IStream`).
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `skip`, `winetest_push_context`).
- Uses CLSIDs and moniker creation APIs:
  - `CreateFileMoniker`, `CreateItemMoniker`, `CreateAntiMoniker`, `CreatePointerMoniker`, `CreateObjrefMoniker`, `CreateGenericComposite`, `CreateClassMoniker`, `MkParseDisplayName`, etc.

### Integration role
- Acts as regression/specification guard for Wine’s `ole32` moniker stack.
- Encodes expected HRESULTs, pointer/refcount behavior, and binary persistence/marshal formats.
- Verifies cross-component interactions:
  - monikers ↔ ROT
  - monikers ↔ bind context options/deadlines
  - monikers ↔ COM class object registration (`CoRegisterClassObject`, `CoRevokeClassObject`).

### Risks and fragile areas
- High brittleness by design:
  - Byte-level stream/marshal checks can fail on implementation detail drift.
  - Environment-sensitive behavior (`ROTFLAGS_ALLOWANYCLIENT`, ACP/codepage-specific filename tests, service identity constraints).
- Many `todo_wine` expectations:
  - Known divergence zones; behavior may intentionally differ until Wine catches up.
- Refcount/lifetime sensitivity:
  - Custom interface stubs and expected addref/release patterns can mask or expose subtle leaks/UAFs if changed.
- Pointer/object identity assertions:
  - Some tests require exact pointer reuse vs cloned object semantics.

### Study notes
- Best entry points:
  - `test_moniker()` generic validator template for save/marshal/rotation/comparison assertions.
  - `test_generic_composite_moniker()` for composition simplification rules and enumerator behavior.
  - `test_MkParseDisplayName()` for precedence and parser edge cases.
- Semantics emphasized throughout:
  - strict HRESULT contracts (`E_INVALIDARG`, `MK_E_*`, `S_FALSE`, `MK_S_*`),
  - moniker type identity (`MKSYS_*`),
  - ROT comparison path preferring `IROTData` when available.
- `START_TEST(moniker)` shows execution order and overall coverage map.

