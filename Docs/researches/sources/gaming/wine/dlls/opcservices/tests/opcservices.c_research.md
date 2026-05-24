# Research: sources/gaming/wine/dlls/opcservices/tests/opcservices.c

Source group: `group-019318-6e011252a2b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/opcservices/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `opcservices.dll` and includes one test source file.

**Important symbols/configuration**
- `TESTDLL = opcservices.dll`: binds this test binary to the OPC services DLL target.
- `IMPORTS = ole32 urlmon oleaut32`: explicit runtime link dependencies for COM, URI handling, and automation/BSTR support used by tests.
- `SOURCES = opcservices.c`: single test translation unit.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Windows/COM-related import libraries exposed through Wine.

**Integration role**
- Build glue that ensures `opcservices.c` is compiled and executed in Wine’s DLL test harness with required imports.

**Risks**
- Missing import entries would cause unresolved symbols at link/runtime.
- Single-file source list means all coverage is centralized; breakage in this file removes all opcservices tests.

**Study notes**
- This file is minimal but authoritative for what external subsystems the tests exercise (`ole32`, `urlmon`, `oleaut32`).

---

## FILE: `sources/gaming/wine/dlls/opcservices/tests/opcservices.c`

**Purpose**
- Comprehensive conformance/regression tests for Wine’s `msopc` (`IOpcFactory` and related OPC package/part/relationship APIs), including COM semantics, stream behavior, URI normalization, and enumeration contracts.

**Important symbols/configuration**
- `create_factory()`: helper around `CoCreateInstance(CLSID_OpcFactory, IID_IOpcFactory)`.
- Test groups:
- `test_package()`: package/part creation, duplicate detection, part content streams, relationship set identity, root URI behavior.
- `test_stream_stat_()` + macro `test_stream_stat`: validates `IStream::Stat` invariants.
- `test_file_stream()`: `CreateStreamOnFile` behavior for read/write modes and invalid arguments.
- `test_relationship()`: relationship creation/ID uniqueness/exists/get/source-target semantics.
- `test_rel_part_uri()`: relationship-part URI derivation and recognition (`GetRelationshipsPartUri`, `IsRelationshipsPartUri`).
- `test_part_enumerator()` / `test_rels_enumerator()`: enumerator lifecycle, invalid position behavior, collection-changed invalidation, clone behavior.
- `test_relative_uri()`, `test_combine_uri()`, `test_create_part_uri()`: URI normalization and relative/combined path rules.
- `test_write_package()`: `WritePackageToStream` pointer validation and error propagation via custom `IOpcPackage` vtable.
- `test_read_package()`: round-trip package serialization/deserialization, content type/compression/content integrity.
- `START_TEST(opcservices)`: initializes COM, pre-checks factory existence, runs all suites, uninitializes COM.
- `todo_wine` / `todo_wine_if`: documents known Wine-vs-Windows behavioral gaps.

**Dependencies**
- Headers: `windows.h`, `initguid.h`, `msopc.h`, `urlmon.h`, `wine/test.h`.
- COM/Win32 APIs: `CoInitialize`, `CoCreateInstance`, `CreateUri`, `CreateStreamOnHGlobal`, `GetTempPathW`, `DeleteFileW`, `SysFreeString`, `CoTaskMemFree`.
- Interfaces: `IOpcFactory`, `IOpcPackage`, `IOpcPartSet`, `IOpcPart`, `IOpcRelationshipSet`, `IOpcRelationship`, `IOpcUri`, `IOpcPartUri`, enumerators, `IStream`, `IUri`.

**Integration role**
- Acts as behavioral spec for Wine’s OPC implementation (`dlls/opcservices`/`msopc` path), especially error codes (`E_POINTER`, `E_INVALIDARG`, OPC-specific errors), object identity guarantees, and stream/URI edge cases.
- Guards compatibility with expected Windows COM/API behavior and tracks intentional/known divergences via TODO markers.

**Risks**
- Heavy pointer/value sentinel checks (`0xdeadbeef`, magic `ret=123`) are precise but brittle if implementation changes “out param reset” policy.
- Some assertions depend on exact HRESULT identity and normalization details; platform/runtime differences can cause flaky expectations.
- `todo_wine` areas indicate incomplete compatibility; future changes may silently regress if TODOs are not revisited.
- Round-trip read/write test covers many cases but still uses fixed small datasets and may miss large/complex ZIP/package edge conditions.

**Study notes**
- This file is best read as a contract catalog: each API call is exercised for null/out-param safety, success path, and state transitions.
- Enumerator tests are especially valuable for understanding invalidation semantics after collection mutation.
- URI tests reveal normalization expectations (`../` collapsing, root behavior, relationship-part naming) and where Wine still diverges.
- Custom `IOpcPackage` vtable test demonstrates expected propagation of callee failure through `WritePackageToStream`.

