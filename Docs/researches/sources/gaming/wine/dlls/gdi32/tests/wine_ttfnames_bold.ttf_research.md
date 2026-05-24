# Research: sources/gaming/wine/dlls/gdi32/tests/wine_ttfnames_bold.ttf

Source group: `group-018846-bc9e751118d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gdi32/tests/gdiobj.c`
- **Purpose:** Validates GDI object semantics (null/invalid args, object lifetime, thread interaction, handle typing, shared handle table behavior).
- **Key symbols/config:** `test_gdi_objects`, `test_thread_objects`, `test_GetCurrentObject`, `test_handles_on_win64`, `test_shared_handle_table`, `get_gdi_shared`, `test_shared_handle_entry`, `is_wow64`; heavy use of `todo_wine`/`broken` for known divergence.
- **Dependencies/integration/risk:** Depends on low-level Win32/GDI + `ntgdi.h`/TEB/PEB internals; acts as conformance guard for gdi32 object manager. Risk is platform-fragility (WOW64/32-bit/64-bit branches, undocumented shared table fields, handle-bit assumptions).

### `sources/gaming/wine/dlls/gdi32/tests/icm.c`
- **Purpose:** Exercises ICM profile/mode APIs (`GetICMProfile*`, `SetICMMode`, `EnumICMProfiles*`, `SetICMProfile*`) including error paths.
- **Key symbols/config:** `test_GetICMProfileA/W`, `test_SetICMMode`, `test_EnumICMProfilesA/W`, `test_SetICMProfileA/W`; checks for `ERROR_CALL_NOT_IMPLEMENTED`, `ERROR_INSUFFICIENT_BUFFER`, parameter validation.
- **Dependencies/integration/risk:** Uses display DC from `GetDC(NULL)`/`CreateDCW("DISPLAY")`; ensures Wine behavior matches native for color-management control flow. Risk: behavior varies by OS implementation and installed color profile state.

### `sources/gaming/wine/dlls/gdi32/tests/mapping.c`
- **Purpose:** Verifies coordinate mapping, world/page/device transforms, RTL layout interactions, isotropic mapping, and virtual resolution behavior.
- **Key symbols/config:** Function pointers `pGetLayout`, `pGetRandomRgn`, `pGetTransform`, `pSetVirtualResolution`; macros `rough_match`, `expect_LPtoDP`, `expect_world_transform`; tests around `MM_*`, `GM_ADVANCED`, `SetViewportExtEx`, `SetWindowExtEx`.
- **Dependencies/integration/risk:** Dynamically resolves optional gdi32 exports and validates fallback paths (`win_skip`). Core integration test for mapping correctness in rendering pipeline; risk is high numeric sensitivity/rounding variance across OS versions.

### `sources/gaming/wine/dlls/gdi32/tests/palette.c`
- **Purpose:** Tests logical/system palette behavior, DIB palette-index mapping, halftone palette contents, palette resizing, and entry mutability rules.
- **Key symbols/config:** `test_DIB_PAL_COLORS`, `test_palette_entries`, `test_halftone_palette`, `check_system_palette_entries`, `test_resize_palette`; fixed `logpalettedata[8]`.
- **Dependencies/integration/risk:** Uses DIB sections, stock palettes, `GetSystemPaletteEntries`, `CreateHalftonePalette`; verifies both normal DC and metafile/invalid-handle behavior. Risk: hardware/driver palette capability differences (`RC_PALETTE`) can alter expectations.

### `sources/gaming/wine/dlls/gdi32/tests/path.c`
- **Purpose:** Large conformance suite for GDI path state machine and geometry output across drawing primitives.
- **Key symbols/config:** `test_path_state`, `test_widenpath`, `test_polydraw`, `test_rectangle`, `test_roundrect`, `test_ellipse`, `test_all_functions`, `ok_path`; many static expected path arrays (`*_path`) with point/type checks.
- **Dependencies/integration/risk:** Depends on deterministic raster/path generation rules, map mode and arc direction state, and `GetPath` output ordering. Integration role is regression locking for geometric decomposition; risk is brittleness to tiny algorithmic differences (fudge used, but still strict size/type checks).

### `sources/gaming/wine/dlls/gdi32/tests/pen.c`
- **Purpose:** Validates pen creation/query semantics for cosmetic/geometric/userstyle/pattern pens and `PS_*` edge cases.
- **Key symbols/config:** `test_logpen`, `test_ps_alternate`, `test_ps_userstyle`, `test_brush_pens`; checks `CreatePen*`, `ExtCreatePen`, `GetObjectW` size/layout, `EXTLOGPEN` fields, style-entry handling.
- **Dependencies/integration/risk:** Uses GDI pens + DIB/bitmap/brush backing data; asserts nuanced native quirks (`PS_NULL` stock behavior, XP differences). Risk: object layout and error-code expectations are highly implementation-specific.

### `sources/gaming/wine/dlls/gdi32/tests/resource.rc`
- **Purpose:** Test resource manifest embedding multiple `.ttf` fixtures as `RCDATA`.
- **Key symbols/config:** `@makedep` comments for build dependency tracking; resource IDs map filename-to-binary blob.
- **Dependencies/integration/risk:** Connects font fixture binaries into gdi32 test binaries; if IDs/filenames drift, font-related tests silently lose coverage or load wrong fixture.

### `sources/gaming/wine/dlls/gdi32/tests/vertical.sfd`
- **Purpose:** FontForge source for vertical-layout test font (`WineTestVertical`).
- **Key symbols/config:** GSUB lookup `"gsubvert"` / `"j-vert"` under `vert` feature; vertical alternates like `twodotenleader.vert`, `uniFF5B.vert`; explicit metrics and TT instruction tables.
- **Dependencies/integration/risk:** Source artifact for generating `vertical.ttf`; used to test vertical substitution behavior. Risk: manual SFD edits can desync from compiled TTF fixture.

### `sources/gaming/wine/dlls/gdi32/tests/vertical.ttf`
- **Purpose:** Compiled binary fixture of `vertical.sfd`.
- **Key symbols/config:** Contains `GSUB`/`GPOS`/`GDEF`, `vhea`/`vmtx`, name strings for `WineTestVertical`.
- **Dependencies/integration/risk:** Runtime-consumed test asset via resources; binary-level truth for tests. Risk: opaque binary diffs make review hard without regenerating from SFD.

### `sources/gaming/wine/dlls/gdi32/tests/vertical2.sfd`
- **Purpose:** Variant vertical test font with multiple lookup paths.
- **Key symbols/config:** Adds `"fake-gsubvert"` (`fake-vert`) plus real `"gsubvert"` (`j-vert`), and extra glyph `uni3041` with fake-vert substitution.
- **Dependencies/integration/risk:** Enables tests for script/language/lookup-selection precedence and conflicting vertical features. Risk: subtle OpenType lookup-order regressions are easy to miss without this fixture.

### `sources/gaming/wine/dlls/gdi32/tests/vertical2.ttf`
- **Purpose:** Compiled binary fixture of `vertical2.sfd`.
- **Key symbols/config:** `GSUB` includes both `vert` records/lookup names, and added glyph set.
- **Dependencies/integration/risk:** Used by tests that need alternative vertical-sub behavior; same desync/reviewability risks as other generated TTF binaries.

### `sources/gaming/wine/dlls/gdi32/tests/wine_heavy.sfd`
- **Purpose:** FontForge source for heavy-weight synthetic font fixture (`wine_heavy`).
- **Key symbols/config:** Weight/metrics tuned (`TTFWeight 700`), limited glyph set (`.notdef`, `exclam`, `dieresis`, `A`, `D`), strict OS/2 metrics.
- **Dependencies/integration/risk:** Likely used by font metric/style-selection tests; sparse glyph coverage intentionally targets metadata behavior. Risk: unusual metric offsets can expose parser assumptions.

### `sources/gaming/wine/dlls/gdi32/tests/wine_heavy.ttf`
- **Purpose:** Compiled heavy font fixture.
- **Key symbols/config:** Name table and OS/2/head/hhea reflect heavy style and constrained glyph inventory.
- **Dependencies/integration/risk:** Loaded by tests as authoritative binary input; risk is hidden corruption or drift from SFD source.

### `sources/gaming/wine/dlls/gdi32/tests/wine_langnames.sfd`
- **Purpose:** Source font focused on multilingual name-table coverage.
- **Key symbols/config:** Multiple `LangName` blocks (`1033`, `1041`, `1028`) with localized family/subfamily/full/typographic/WWS entries.
- **Dependencies/integration/risk:** Supports tests around localized font name resolution and language fallback. Risk: encoding/content irregularities can be interpreted differently across parsers.

### `sources/gaming/wine/dlls/gdi32/tests/wine_langnames.ttf`
- **Purpose:** Binary fixture generated from `wine_langnames.sfd`.
- **Key symbols/config:** Rich name table containing EN/JA/ZH-TW records.
- **Dependencies/integration/risk:** Used for runtime name extraction tests; risk is parser dependence on platform/language ID ordering.

### `sources/gaming/wine/dlls/gdi32/tests/wine_langnames2.sfd`
- **Purpose:** Reduced multilingual-name variant to test partial/incomplete language records.
- **Key symbols/config:** `LangName` entries exist but are intentionally truncated compared with `wine_langnames.sfd`.
- **Dependencies/integration/risk:** Exercises fallback behavior when some name IDs are missing by locale. Risk: differing fallback policies between native and Wine.

### `sources/gaming/wine/dlls/gdi32/tests/wine_langnames2.ttf`
- **Purpose:** Compiled partial-name fixture.
- **Key symbols/config:** Name table includes limited EN/JA/ZH-TW data.
- **Dependencies/integration/risk:** Validates robustness to incomplete name records; risk: binary edits are hard to audit.

### `sources/gaming/wine/dlls/gdi32/tests/wine_langnames3.sfd`
- **Purpose:** Another name-table variant with FR/KO focus and non-ASCII/escaped text artifacts.
- **Key symbols/config:** `LangName` for `1036` and `1042`, including encoded/accented strings.
- **Dependencies/integration/risk:** Targets encoding/normalization behavior in localized name parsing. Risk: malformed or legacy encoding sequences can trigger platform-specific interpretation.

### `sources/gaming/wine/dlls/gdi32/tests/wine_langnames3.ttf`
- **Purpose:** Compiled FR/KO name-table fixture.
- **Key symbols/config:** Name table carries localized FR/KO entries with encoded accents.
- **Dependencies/integration/risk:** Used to test decoder behavior for non-English names; risk: text decoding mismatches across libraries.

### `sources/gaming/wine/dlls/gdi32/tests/wine_longname.sfd`
- **Purpose:** Source fixture stressing very long `FontName`/`FullName`/`FamilyName`.
- **Key symbols/config:** Deliberately oversized strings (`wine_1...`, `wine_2...`, `wine_3...`) in naming fields.
- **Dependencies/integration/risk:** Supports boundary tests for name length truncation/storage in GDI/font APIs. Risk: buffer limits and truncation policy differences.

### `sources/gaming/wine/dlls/gdi32/tests/wine_longname.ttf`
- **Purpose:** Compiled long-name fixture.
- **Key symbols/config:** Name table includes long Unicode strings across multiple name IDs.
- **Dependencies/integration/risk:** Runtime check for long-name handling; risk of off-by-one/truncation regressions.

### `sources/gaming/wine/dlls/gdi32/tests/wine_nul.sfd`
- **Purpose:** Source fixture centered on a U+0000 glyph (`uni0000`).
- **Key symbols/config:** Single defined glyph with `Encoding: 0 0 0`, medium weight metadata.
- **Dependencies/integration/risk:** Tests handling of NUL codepoint in font parsing/mapping paths. Risk: APIs that assume C-string semantics may mishandle zero codepoint contexts.

### `sources/gaming/wine/dlls/gdi32/tests/wine_nul.ttf`
- **Purpose:** Compiled NUL-glyph fixture.
- **Key symbols/config:** Minimal tables and one primary glyph mapping for codepoint 0.
- **Dependencies/integration/risk:** Used to validate robustness against NUL-related edge cases; risk: binary consumers may special-case 0 unexpectedly.

### `sources/gaming/wine/dlls/gdi32/tests/wine_test.sfd`
- **Purpose:** Baseline synthetic test font source (`wine_test`) used broadly across gdi32 font tests.
- **Key symbols/config:** Small controlled glyph set and deterministic metrics; includes instructions and OS/2 values.
- **Dependencies/integration/risk:** General-purpose reference fixture; risk is broad blast radius if metrics/names change.

### `sources/gaming/wine/dlls/gdi32/tests/wine_test.ttf`
- **Purpose:** Compiled baseline font fixture.
- **Key symbols/config:** Stable binary containing core tables and simple glyph inventory.
- **Dependencies/integration/risk:** Common dependency for many tests; accidental mutation can create widespread noisy failures.

### `sources/gaming/wine/dlls/gdi32/tests/wine_ttfnames.sfd`
- **Purpose:** Source fixture targeting TTF naming distinctions (family vs full vs typographic entries).
- **Key symbols/config:** `LangName` contains long family/full names and condensed naming (`Family1 Cond`, `Condensed Regular`).
- **Dependencies/integration/risk:** Tests style-linking/name resolution logic for extended naming fields. Risk: ambiguity between name IDs can cause matching regressions.

### `sources/gaming/wine/dlls/gdi32/tests/wine_ttfnames.ttf`
- **Purpose:** Compiled naming fixture from `wine_ttfnames.sfd`.
- **Key symbols/config:** Name table with “Long Family1 … Condensed” variants.
- **Dependencies/integration/risk:** Used where parser chooses display/full/family names; risk in platform-dependent name-preference logic.

### `sources/gaming/wine/dlls/gdi32/tests/wine_ttfnames_bold.sfd`
- **Purpose:** Source variant of previous naming fixture with “CondBold” / “Condensed Bold Regular” naming.
- **Key symbols/config:** Same core family identity but altered style/name strings to test bold-style disambiguation.
- **Dependencies/integration/risk:** Supports comparisons against non-bold variant for style resolution tests; risk of false style linking if name parsing is simplistic.

### `sources/gaming/wine/dlls/gdi32/tests/wine_ttfnames_bold.ttf`
- **Purpose:** Compiled bold-name fixture.
- **Key symbols/config:** Name table encodes long bold/condensed style descriptors.
- **Dependencies/integration/risk:** Used to verify style-family matching; risk in precedence between legacy and typographic name fields.

### `sources/gaming/wine/dlls/gdi32/tests/wine_vdmx.sfd`
- **Purpose:** Source fixture for testing VDMX (vertical device metrics) handling.
- **Key symbols/config:** Includes explicit `TtfTable: VDMX` blob plus atypical ascender/descender/hhea/os2 metrics.
- **Dependencies/integration/risk:** Critical for tests that read bitmap/device-specific vertical metrics instead of generic outlines. Risk: VDMX parsing bugs can be size-dependent and hard to detect without this data.

### `sources/gaming/wine/dlls/gdi32/tests/wine_vdmx.ttf`
- **Purpose:** Compiled VDMX-focused binary fixture.
- **Key symbols/config:** Contains a populated `VDMX` table and associated metric tables.
- **Dependencies/integration/risk:** Runtime artifact for VDMX conformance checks; risk is high if toolchain rewrites/removes VDMX during regeneration.

