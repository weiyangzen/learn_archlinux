# Research: sources/gaming/wine/dlls/rometadata/tests/test-simple.idl

Source group: `group-019382-74ad8b182689`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rometadata/tests/Makefile.in`
- **Purpose**: Defines the Wine test module build inputs for `rometadata` tests.
- **Important symbols/config**:
  - `TESTDLL = rometadata.dll`: test binary target.
  - `IMPORTS = combase rometadata`: links COM base + `rometadata` implementation under test.
  - `SOURCES`: includes C test driver, resource script, and two IDL sources.
- **Dependencies**: Wine build system, `combase`, `rometadata`, WIDL-generated artifacts from `test-simple.idl` and `test-enum.idl`.
- **Integration role**: Wires together metadata fixtures (`.winmd` via resource script) and runtime assertions in `rometadata.c`.
- **Risks**: Missing/renamed source entries or import mismatch will break compilation/linking or silently omit test coverage.
- **Study notes**: This file is the canonical map of what this test suite actually compiles; use it first when tracing generated artifacts.

## `sources/gaming/wine/dlls/rometadata/tests/rometadata.c`
- **Purpose**: End-to-end conformance tests for `rometadata`/COM metadata APIs against embedded WinMD fixtures.
- **Important symbols/config**:
  - Core test entry points: `test_MetaDataGetDispenser`, `test_MetaDataDispenser_OpenScope`, `test_IMetaDataImport`.
  - Fixture helpers: `load_resource_data`, `load_resource` (resource-to-temp-file path for `OpenScope`).
  - Metadata layout models: `row_*` structs, `table` enum (`TABLE_*`), `table_info`, `column_info`, `type_info`.
  - Token/debug helpers: `debugstr_CorTokenType`, `debugstr_mdToken`, `test_token`.
  - Attribute/property validators: `test_contract_value`, `test_prop_method_token`.
  - `todo_wine` marks known Wine behavior gaps vs expected Windows behavior.
- **Dependencies**:
  - Windows/Wine COM and metadata headers: `cor.h`, `corhdr.h`, `rometadata.h`, `rometadataapi.h`, `roapi.h`.
  - Winetest framework (`ok`, `todo_wine`, context push/pop).
  - Generated IDs from `test-simple.h` / `test-enum.h` (from IDL).
  - Embedded resources `test-simple.winmd`, `test-enum.winmd`.
- **Integration role**:
  - Validates dispenser creation/error paths.
  - Validates metadata table heap sizes, per-table schema, rows/columns, token parsing, and custom attribute blobs.
  - Validates `IMetaDataImport` enumeration/search APIs for typedefs, methods, fields, properties, and custom attributes.
- **Risks**:
  - **Brittle constants**: hardcoded expected heap sizes/row counts/signature blobs can fail after harmless IDL or WIDL emission changes.
  - **Layout assumptions**: coded-index bit math and packed row structs assume current metadata encoding; regressions if encoding rules evolve.
  - **Resource/temp I/O coupling**: relies on temp path write success and resource presence.
  - **Known incomplete behavior**: `todo_wine` segments identify still-failing API parity areas.
- **Study notes**:
  - Read alongside the two IDL files to map expected metadata back to source declarations.
  - Use `test_MetaDataDispenser_OpenScope` as the table-schema oracle; use `test_IMetaDataImport` as API-behavior oracle.

## `sources/gaming/wine/dlls/rometadata/tests/rsrc.rc`
- **Purpose**: Embeds WinMD fixture files as `RCDATA` resources in the test binary.
- **Important symbols/config**:
  - `test-simple.winmd RCDATA "test-simple.winmd"`
  - `test-enum.winmd RCDATA "test-enum.winmd"`
  - `@makedep` comments declare build dependencies.
- **Dependencies**: Generated WinMD files from corresponding IDL sources must exist at build time.
- **Integration role**: Supplies deterministic binary metadata payloads consumed by `FindResourceW` in `rometadata.c`.
- **Risks**: If WinMD generation path/names change, tests fail at resource lookup rather than metadata assertions.
- **Study notes**: This is the fixture handoff point between WIDL output and runtime tests.

## `sources/gaming/wine/dlls/rometadata/tests/test-enum.idl`
- **Purpose**: Defines a richer WinRT metadata fixture (enum, struct, interfaces, runtimeclass, properties) for import/enumeration tests.
- **Important symbols/config**:
  - WIDL directives: `#pragma makedep header winmd`, `#pragma winrt ns_prefix`.
  - Namespace `Wine.Test`.
  - Types:
    - `enum TestEnum1` with per-member `contract` attributes (`1.0/2.0/3.0` progression).
    - `struct TestStruct1`.
    - `interface ITest2` (`uuid ...0002`, `exclusiveto(Test2)`, methods using enum params).
    - `runtimeclass Test2` with default interface `ITest2`.
    - `interface ITest3` (`uuid ...0003`) with `propget`/`propput` patterns and mixed return types.
- **Dependencies**: `inspectable.idl`, `windowscontracts.idl`; WIDL WinRT attribute handling.
- **Integration role**: Produces `test-enum.winmd` and generated headers used for GUID/token assertions in `rometadata.c`.
- **Risks**:
  - Attribute edits (contract versions, exclusiveto, marshaling) directly shift expected blobs/tokens in tests.
  - Method/property signature changes invalidate hardcoded expected signatures.
- **Study notes**: Most `IMetaDataImport` assertions in `rometadata.c` are direct projections of this schema.

## `sources/gaming/wine/dlls/rometadata/tests/test-simple.idl`
- **Purpose**: Minimal WinRT metadata fixture for foundational table/attribute tests.
- **Important symbols/config**:
  - Same WIDL directives as above (`header winmd`, `ns_prefix`).
  - Namespace `Wine.Test`.
  - `interface ITest1` (`uuid ...0001`, `contract 1.0`, `exclusiveto(Test1)`) with single `Foo()` method.
  - `runtimeclass Test1` with default interface `ITest1`, `marshaling_behavior(agile)`.
- **Dependencies**: `inspectable.idl`, `windowscontracts.idl`; WIDL WinMD emitter.
- **Integration role**: Generates `test-simple.winmd` for metadata table-shape checks and GUID attribute validation in `test_MetaDataDispenser_OpenScope`.
- **Risks**: Even small IDL changes alter table row counts/names and can break many strict expectations in `rometadata.c`.
- **Study notes**: Use as the baseline fixture; compare with `test-enum.idl` to understand which test coverage comes from “simple” vs “complex” metadata shapes.

