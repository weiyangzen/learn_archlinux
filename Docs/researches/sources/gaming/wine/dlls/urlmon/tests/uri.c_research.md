# Research: sources/gaming/wine/dlls/urlmon/tests/uri.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/urlmon/tests/uri.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/urlmon/tests/uri.c/chunk-0730a7bd5ef7-00001-of-00002_research.md` |
| 2 | 262144-472063 | `Docs/researches/chunks/sources/gaming/wine/dlls/urlmon/tests/uri.c/chunk-0730a7bd5ef7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0730a7bd5ef7-00001-of-00002`

### `sources/gaming/wine/dlls/urlmon/tests/uri.c` (chunk `00001/00002`)
- **Purpose:** Large, data-driven conformance test corpus for `urlmon` `IUri` behavior in Wine, focused on parsing/canonicalization/property extraction/combining/builder operations across many URI schemes and edge cases.
- **Important symbols/config:**
  - `DEFINE_EXPECT`/`SET_EXPECT`/`CHECK_EXPECT` macros: call-expectation harness for callback-style tests (`CombineUrl`, `ParseUrl`).
  - Function pointers to URLMON entry points: `pCreateUri`, `pCreateUriWithFragment`, `pCreateIUriBuilder`, `pCoInternetCombineIUri`, `pCoInternetParseIUri`, etc.
  - Core test schemas: `uri_properties`, `invalid_uri`, `uri_equality`, `uri_with_fragment`, `uri_builder_test`, `uri_builder_remove_test`, `uri_combine_test`.
  - Massive static vectors (`uri_tests`, `invalid_uri_tests`, `equality_tests`, etc.) encode expected string/dword properties and HRESULTs.
  - Flag-heavy coverage: `Uri_CREATE_*`, display flags like `Uri_DISPLAY_NO_FRAGMENT`, IDN flags (`Uri_PUNYCODE_IDN_HOST`, `Uri_DISPLAY_IDN_HOST`), combine flags (`URL_DONT_SIMPLIFY`, `URL_FILE_USE_PATHURL`, etc.).
- **Dependencies:**
  - Wine test framework: `wine/test.h` (`ok`, `todo`, etc.).
  - Windows URL/COM headers: `urlmon.h`, `wininet.h`, `shlwapi.h`, plus COM GUID support (`initguid.h`, `DEFINE_GUID(CLSID_CUri, ...)`).
- **Integration role:** Acts as a specification-by-tests layer for Wine URLMON compatibility with Windows behavior, including many “quirk” cases (known vs unknown schemes, DOS/file semantics, Unicode/IDN, port normalization, userinfo parsing).
- **Risks/maintenance concerns:**
  - Extremely large static tables are hard to audit; small behavior changes can produce broad regressions.
  - Cross-version variance is baked in via `todo`/`broken_value` fields; easy to misinterpret expected behavior if not tracking target Windows baseline.
  - Chunk ends mid-entry, so execution flow/helpers that consume these tables are not visible here; avoid drawing conclusions about test orchestration from this chunk alone.
- **Study notes:**
  - Read as “behavior matrix”: each row is input URI + flags + per-property expectations.
  - Useful clustering axes: scheme class (known/unknown/opaque/file), canonicalization flags, encoding/decoding flags, IDN/Unicode, builder mutation semantics.
  - Many comments document subtle Windows rules; those comments are high-value anchors when implementing parser/canonicalizer fixes.

### Chunk 2: `chunk-0730a7bd5ef7-00002-of-00002`

## `sources/gaming/wine/dlls/urlmon/tests/uri.c` (chunk `chunk-0730a7bd5ef7-00002-of-00002`)

### Purpose
This chunk is the core conformance suite for URLMON URI behavior in Wine, covering `IUri`, `IUriBuilder`, URI combine/parse helpers, URL moniker creation, protocol extensibility hooks, and URI persistence/marshaling. It verifies Windows-compatible HRESULTs, canonicalization, property presence/value semantics, and edge-case handling.

### Important Symbols and Configuration
- Test data tables:
  - `uri_parse_tests[]`: expected outputs for `CoInternetParseIUri` across `PARSE_*` actions and flags.
  - `create_urlmon_tests[]`: expected display names for `CreateURLMoniker*` modes (`LEGACY`, `UNIFORM`, `NO_CANONICALIZE`).
- Key helpers:
  - `a2w`, `strcmp_aw`, `get_refcnt`, `compute_expected_props`, `add_default_flags`.
- Main test groups:
  - `test_IUri_*` (property getters, lengths, flags, equality).
  - `test_IUriBuilder_*` (set/get/modified-state/create/remove/invalid-arg behavior).
  - `test_CoInternetCombineIUri`, `test_CoInternetCombineUrlEx`, `test_CoInternetParseIUri` (+ pluggable protocol variants).
  - `test_CreateURLMoniker`, `test_IPersistStream`, `test_UninitializedUri`.
- COM/vtable fixtures:
  - `custom_uri` wrapper implementing `IUriVtbl`.
  - fake `IInternetProtocolInfo` + `IClassFactory` used via `register_protocols()` for `winetest:` pluggable-protocol callbacks.
- Runtime binding:
  - `START_TEST(uri)` resolves URLMON exports dynamically (`GetProcAddress`) and gates on `CreateUri` availability.

### Dependencies
- Windows URLMON/COM APIs: `CreateUri`, `CreateIUriBuilder`, `CoInternet*`, `CreateURLMoniker*`, `IPersistStream`, `IMarshal`, `IInternetSession`.
- Wine test framework macros: `ok`, `todo_wine_if`, `broken`, `win_skip`, `trace`, `SET_EXPECT/CHECK_CALLED`.
- URI-related enums/flags: `Uri_CREATE_*`, `Uri_PROPERTY_*`, `Uri_HAS_*`, `PARSEACTION`, URL combine/parse flags.

### Integration Role
This file acts as a behavioral contract for Wine’s URLMON URI implementation. It locks expected interoperability with native Windows across:
- URI parsing/canonicalization and property surfaces.
- Builder mutation semantics and object identity/refcount behavior.
- Protocol extensibility path (namespace registration + callback dispatch).
- Serialization/marshaling stability (`IPersistStream`/`IMarshal`).

### Risks and Fragile Areas
- Heavy version-compat logic (`todo_wine_if`, `broken(...)`) can hide regressions or make failures environment-dependent.
- Many assertions rely on exact HRESULT/value pairs and buffer-length behavior; minor implementation shifts can break large test swaths.
- Pluggable protocol tests depend on global protocol registration lifecycle; leak/order issues can affect unrelated tests.
- Persistence/marshal format checks are strict and low-level (field ordering/size), making them sensitive to structural changes.
- Custom `IUri` wrapper forwards many getters to `GetAbsoluteUri` intentionally; useful for robustness checks but easy to misread as functional behavior.

### Study Notes
- `S_FALSE` is frequently used to mean “property absent/empty,” with output pointers/lengths still validated.
- Builder semantics are nuanced:
  - setting base `IUri` can reset modification state,
  - creating URI may return original object when unmodified and flags match defaults.
- Buffer-size behavior is explicitly tested for `CoInternetParseIUri` (including historical Windows quirks).
- `START_TEST(uri)` provides the execution map; reading it top-down is the fastest way to understand coverage ordering.
