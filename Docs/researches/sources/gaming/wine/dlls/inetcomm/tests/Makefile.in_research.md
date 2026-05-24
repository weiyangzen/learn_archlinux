# Research: sources/gaming/wine/dlls/inetcomm/tests/Makefile.in

Source group: `group-018911-b4fcc2ed7f76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/inetcomm/tests/Makefile.in`
- **Purpose:** Declares Wine test build inputs for `inetcomm.dll` coverage.
- **Important config:** `TESTDLL = inetcomm.dll`; `IMPORTS = inetcomm urlmon oleaut32 ole32`; `SOURCES = mimeintl.c mimeole.c`.
- **Dependencies:** Links tests against inetcomm plus URL moniker/protocol and OLE/automation libraries needed by COM-heavy MIME and MHTML tests.
- **Integration role:** Registers this test pair into Wine’s dll test harness so both charset/convert tests and MIME/OLE/protocol tests run together.
- **Risk note:** Tight import list means regressions in `urlmon`/`ole*` behavior can fail inetcomm tests even when inetcomm code is unchanged.

## `sources/gaming/wine/dlls/inetcomm/tests/mimeintl.c`
- **Purpose:** Validates `IMimeInternational` behavior: object creation/lifetime, charset lookup/defaulting, and string/buffer conversion semantics.
- **Important symbols:** `test_create`, `test_charset`, `test_defaultcharset`, `test_convert`; helper COM bridges `get_mlang`, `mlang_getcsetinfo`, `mlang_getcodepageinfo`, `mlang_getcsetinfo_from_cp`.
- **Key checks:**  
  - `MimeOleGetInternat` may be singleton or per-call object (OS-dependent branch handled).  
  - Charset name lookup is case-insensitive and stable by handle.  
  - `GetCharsetInfo`/`GetCodePageCharset` results are cross-checked with `IMultiLanguage`.  
  - Default charset initially tracks `GetACP()`, can be set/reset.  
  - `ConvertString` special cases: `VT_LPWSTR` ignores `cpiSrc`; `VT_LPSTR + CP_UNICODE` source fallback behavior is asserted.
- **Dependencies:** COM/OLE init (`OleInitialize`), inetcomm (`mimeole.h`), MLang (`mlang.h`, `CLSID_CMultiLanguage`), PROPVARIANT cleanup.
- **Integration role:** Acts as compatibility oracle between inetcomm charset APIs and Windows MLang behavior.
- **Risks:** Locale/ACP dependence and Windows-version-specific lifetime semantics can make failures environment-sensitive; false negatives possible across old/new native behaviors.
- **Study notes:** This file is a compact map of expected charset/codepage contracts and edge-case conversion rules.

## `sources/gaming/wine/dlls/inetcomm/tests/mimeole.c`
- **Purpose:** Broad conformance suite for inetcomm MIME object model and MHTML protocol handling (`IMimeBody`, `IMimeMessage`, allocator/schema APIs, URLMON protocol plumbing).
- **Important symbols/configuration:**  
  - Fixture messages: `msg1` (multipart MIME), `mhtml_page1` (multipart/related with QP+base64).  
  - Mock/expect framework macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`.  
  - Custom stream impl `TestStream` + full `IStreamVtbl` to verify seek/read contract.  
  - Protocol mocks: `IInternetBindInfo`, `IInternetProtocolSink`, `IServiceProvider`; binding vectors `binding_tests`; URL combine vectors `combine_tests`.
- **Key coverage areas:**  
  - Object creation APIs (`MimeOleCreateVirtualStream`, `MimeOleCreateSecurity`, `MimeOleCreateMessage`, `MimeOleGetAllocator`, `MimeOleGetPropertySchema`).  
  - MIME parsing/body traversal: count/find/bind bodies, offsets, handles, attachment enumeration, transfer-encoding detection.  
  - Data-path behavior: `SetData`/`GetData` with binary/base64/quoted-printable decode behavior and stream reuse semantics.  
  - Header/property model: set/get/delete by name and PID, type conversion (`VT_LPSTR`/`VT_LPWSTR`), property metadata (`GetPropInfo`), options (`SetOption`/`GetOption`).  
  - MHTML protocol: class factory/aggregation behavior, `CombineUrl`, moniker conversion (`MimeOleObjectFromMoniker`), bind callbacks/progress/data/result sequencing.
- **Dependencies:** OLE/COM, inetcomm headers, `wininet.h` URL constants/statuses, Wine test macros, file I/O for temporary `.mht`.
- **Integration role:** End-to-end contract test joining MIME parser state, message/body API surface, and URLMON protocol interoperability.
- **Risks:**  
  - Numerous `todo_wine` and `broken(...)` branches indicate known divergence from native behavior and version-specific fragility.  
  - Hard-coded offsets/content expectations depend on exact parser behavior and line endings.  
  - Stateful global expectations (`current_binding_protocol`, flags) can make failures cascade if an earlier callback order changes.
- **Study notes:** Prioritize this file to understand real Windows behavioral targets; the expectation macros and mock protocol sink reveal required call order and data semantics most clearly.

