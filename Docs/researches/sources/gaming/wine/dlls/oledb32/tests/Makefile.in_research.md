# Research: sources/gaming/wine/dlls/oledb32/tests/Makefile.in

Source group: `group-019310-b0415235a024`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oledb32/tests/Makefile.in`
- **Purpose:** Defines the Wine test module build for `oledb32` tests.
- **Important symbols/config:** `TESTDLL = oledb32.dll`; `IMPORTS = uuid oleaut32 ole32 user32 gdi32 advapi32`; `SOURCES = convert.c convert.idl database.c marshal.c`.
- **Dependencies:** Pulls in core COM/OLE and Win32 libs needed by OLE DB interfaces and test harness execution.
- **Integration role:** Entry point for wiring all OLE DB test sources into one test DLL in Wine’s test framework.
- **Risks:** Missing/incorrect import libs can cause link/runtime COM failures that look like product bugs but are test-environment issues.
- **Study notes:** Treat this as the authoritative manifest for test coverage scope in this folder.

## `sources/gaming/wine/dlls/oledb32/tests/convert.c`
- **Purpose:** Large conformance suite for `CLSID_OLEDB_CONVERSIONLIBRARY` (`IDataConvert`/`IDCInfo`) behavior across OLE DB `DBTYPE_*` conversions.
- **Important symbols/config:** Global `IDataConvert *convert`; `test_*` functions for each destination type and helper APIs (`CanConvert`, `DataConvert`, `GetConversionSize`, `IDCInfo_GetInfo/SetInfo`); conversion matrix `simple_convert[]`; frequent `todo_wine` and `broken()` expectations for version-specific behavior.
- **Dependencies:** COM init (`OleInitialize`), OLE DB headers (`msdadc.h`, `oledberr.h`, `msdaguid.h`), VARIANT/BSTR/SAFEARRAY APIs, Wine test macros (`ok`, `win_skip`, `todo_wine`).
- **Integration role:** Defines expected conversion semantics and edge cases for Wine’s OLE DB conversion layer, including null handling, truncation, overflow/sign mismatch, byref/string/bytes formatting, GUID/time/date/numeric specifics, and cross-version quirks.
- **Risks:** 
  - Extremely broad surface means regressions can be subtle and type-specific.
  - Heavy dependence on historical Windows behavior; wrong assumptions can “fix” Wine away from compatibility.
  - Some duplicated checks and legacy paths (e.g., Win98 branches) increase maintenance noise.
- **Study notes:** Focus on patterns, not individual assertions: status code contract (`HRESULT` + `DBSTATUS` + `dst_len`) is the core invariant.

## `sources/gaming/wine/dlls/oledb32/tests/convert.idl`
- **Purpose:** Minimal IDL include bridge for conversion test type definitions.
- **Important symbols/config:** `#include "msdadc.idl"` with `#pragma makedep ident`.
- **Dependencies:** IDL-generated interfaces/types from OLE DB conversion definitions.
- **Integration role:** Ensures required COM/OLE DB declarations are available to the test build.
- **Risks:** Low; mostly build plumbing.
- **Study notes:** Useful to confirm where interface/type metadata is sourced when tracing generated headers.

## `sources/gaming/wine/dlls/oledb32/tests/database.c`
- **Purpose:** Tests OLE DB initialization/data-source parsing, error-record behavior, DataLinks locator behavior, row-position library behavior, and ODBC enumerator basics.
- **Important symbols/config:** 
  - `EXPECT_REF` helper for COM refcount checks.
  - Stub COM objects for deterministic parsing/property tests (`IDBProperties`, `IPersist`, `IDBInitialize` stubs).
  - `test_GetDataSource*`, `test_initializationstring`, `test_errorinfo`, `test_dslocator`, `test_rowposition*`, `test_odbc_enumerator`.
  - Connection-string cases (provider casing, duplicate keys, mode parsing, quoted semicolons, skipped properties).
- **Dependencies:** `msdadc`, `msdasc`, `oledb`, `msdasql`, COM error interfaces (`IErrorInfo`, `IErrorRecords`), connection points/event sinks.
- **Integration role:** Validates higher-level OLE DB orchestration beyond scalar conversions: provider selection, property mapping, error stack semantics, and row position event contract.
- **Risks:** 
  - Refcount-sensitive assertions can fail with implementation changes that are semantically valid but lifetime-different.
  - Some tests rely on provider availability/interactive environment and may be flaky outside expected setup.
  - `todo_wine` marks known divergence; changing behavior requires careful Windows parity validation.
- **Study notes:** This file is key for behavioral compatibility at API integration boundaries, not just pure data transforms.

## `sources/gaming/wine/dlls/oledb32/tests/marshal.c`
- **Purpose:** Verifies COM marshaling/unmarshaling of OLE DB interfaces (`IDBProperties`) across apartment/thread boundaries.
- **Important symbols/config:** 
  - Host-thread marshaling harness (`host_object_proc`, `start_host_object*`, `end_host_object`), custom message `RELEASEMARSHALDATA`.
  - Test stub `Test_DBProperties` returns a populated `DBPROPSET` with GUID/name/BSTR payload.
  - `test_IDBProperties` unmarshals proxy and validates marshaled property data integrity.
- **Dependencies:** COM stream marshaling APIs (`CoMarshalInterface`, `CoUnmarshalInterface`, `CreateStreamOnHGlobal`), apartment threading, OLE DB property structs, Wine test macros.
- **Integration role:** Ensures OLE DB proxy/stub marshalling preserves structured property payloads and is usable through interface proxies.
- **Risks:** Thread/message timing and marshal lifetime handling are easy failure points; race issues can appear as intermittent test failures.
- **Study notes:** The harness design (event + message loop + explicit thread shutdown) is reusable for other COM marshalling tests.

