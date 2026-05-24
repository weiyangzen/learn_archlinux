# Research: sources/gaming/wine/dlls/msxml3/tests/saxreader.c

Source group: `group-019205-440d0e229bb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msxml3/tests/saxreader.c`

**Purpose**  
Comprehensive Wine conformance test suite for MSXML SAX components: `SAXXMLReader`/`IVBSAXXMLReader`, `MXXMLWriter`/`IMXWriter`, and `SAXAttributes`/`IMXAttributes`. It validates COM interface shape, callback sequencing, parser features/properties, encoding behavior, error propagation, and writer output semantics against expected Windows behavior.

**Important symbols and configuration**  
- `struct call_entry`, `struct call_sequence`, `CH` enum: event-capture framework for SAX callback trace comparison (`ok_sequence_`).
- `contentHandler`, `errorHandler`, `lexicalhandler`, `declhandler`: test callback implementations that record parser events and return scripted HRESULTs via `expectCall/get_expected_ret`.
- `test_*_seq` static arrays: canonical expected event traces for many scenarios (CDATA, PI, attributes, line breaks, encodings, etc.).
- `reader_support_data`, `mxwriter_support_data`, `mxattributes_support_data`: runtime class capability detection via `get_class_support_data`.
- Feature/property strings under test include:
  - `http://xml.org/sax/features/namespaces`
  - `http://xml.org/sax/features/namespace-prefixes`
  - `normalize-line-breaks`
  - `exhaustive-errors`
  - `max-xml-size`
  - `max-element-depth`
  - `http://xml.org/sax/properties/lexical-handler`
  - `http://xml.org/sax/properties/declaration-handler`

**Dependencies**  
- Windows/COM APIs: `CoCreateInstance`, `IUnknown`, `IDispatch`, `IDispatchEx`, `IStream`, `SAFEARRAY`, `BSTR`, file APIs.
- MSXML interfaces from `msxml2.h`/`msxml2did.h`: SAX reader/writer, VB SAX variants, DOM document, attributes.
- Wine test harness (`wine/test.h`): `ok`, `todo_wine`, `win_skip`, context helpers.

**Integration role in repo/test system**  
- Registered by `START_TEST(saxreader)`.
- Initializes COM, probes class support, then runs grouped test blocks:
  - SAX reader behavior (`test_saxreader*` family),
  - MX writer behavior (`test_mxwriter*` family),
  - SAX attributes behavior (`test_mxattr*` family).
- Acts as regression guard for parser/writer compatibility and interface correctness in Wine’s `msxml3` implementation.

**Key risks / fragility points**  
- Heavy global mutable state (`expectCall`, `locator`, `g_reader`, sequence buffers, BSTR pool) makes ordering assumptions strict and non-reentrant.
- Many assertions depend on exact line/column and callback segmentation; small parser normalization changes can break tests.
- Manual allocation/free paths (`SysAllocStringLen`, `calloc/realloc`, explicit flush) are error-prone if future edits miss cleanup.
- File-based tests use fixed `test.xml`; parallel execution could conflict.
- Numerous `todo_wine` expectations intentionally track current Wine-vs-Windows mismatches; behavior shifts require careful baseline updates.

**Study notes**  
- Read flow in this order: event framework (`call_entry` + `ok_sequence_`) → handlers → `test_saxreader()` core parse/input variants → focused feature/property tests → writer tests → attributes tests.
- Treat this file as executable spec: expected sequence tables encode normative behavior more clearly than prose.
- Pay attention to mixed C SAX and VB SAX coverage; both APIs are validated for subtle argument/refcount semantics.

