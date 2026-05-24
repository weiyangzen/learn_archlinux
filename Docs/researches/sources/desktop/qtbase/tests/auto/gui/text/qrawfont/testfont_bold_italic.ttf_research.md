# Research: sources/desktop/qtbase/tests/auto/gui/text/qrawfont/testfont_bold_italic.ttf

Source group: `group-016286-6dd57da63635`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qrawfont/CMakeLists.txt`
- **Purpose:** Defines the `tst_qrawfont` Qt autotest target and packages test font fixtures as testdata/builtin resources.
- **Important config/symbols:**
  - Standalone-test bootstrap path (`Qt6BuildInternals`, `STANDALONE_TEST`) when not building inside full Qt.
  - `qt_internal_add_test(tst_qrawfont ...)`.
  - `LIBRARIES`: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
  - `TESTDATA`: `testfont.ttf`, `testfont_zeroem.ttf`, `testfont_bold_italic.ttf`, `testfont_os2_v1.ttf`.
  - `QT_RESOURCE_ALIAS` for shared `testfont.ttf`.
- **Dependencies:** Qt internal test macros + private Qt modules.
- **Integration role:** Wires fixtures and private APIs needed by `tst_qrawfont.cpp`.
- **Risks:** Private module linkage (`*Private`) increases break risk across Qt internals/refactors.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qrawfont/testfont_bold_italic.ttf`
- **Purpose:** Binary OpenType/TrueType fixture used to validate bold+italic metadata and shaping behavior in `QRawFont`.
- **Important data visible in dump:**
  - Standard TTF tables present (`head`, `hhea`, `maxp`, `name`, `OS/2`, `cmap`, `glyf`, `kern`, `loca`, `fpgm`, `prep`, etc.).
  - Name strings include `QtBidiTestFontBold Italic` and family/version markers used by tests.
  - Contains hinting programs (`fpgm`/`prep`) and kerning data (relevant to `kernedAdvances`).
- **Dependencies:** Parsed by Qt font engine backends (FreeType/platform engines).
- **Integration role:** Validates `style()==Italic`, `weight()==Bold`, writing-system and glyph/advance behavior.
- **Risks:** Binary fixture is opaque/difficult to review; backend differences can cause platform-specific metric variance.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qrawfont/testfont_os2_v1.ttf`
- **Purpose:** Fixture targeting OS/2-table-version behavior (explicitly called out by filename and used in `correctFontData`).
- **Important data visible:**
  - Rich OpenType layout tables (`GDEF`, `GPOS`, `GSUB`) plus classic TTF tables.
  - `OS/2` table present (version-sensitive path under test).
  - Name strings indicate `QtBidiTestFont Regular`, version `1.00`.
- **Dependencies:** Qt OpenType parser paths for metrics/style/writing-system flags.
- **Integration role:** Ensures `QRawFont` extracts consistent family/style/weight/cap-height/units-per-em with legacy OS/2 data.
- **Risks:** Subtle parsing regressions likely if Qt changes OS/2 or writing-system decoding logic.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qrawfont/testfont_zeroem.ttf`
- **Purpose:** Negative/edge-case fixture for zero-`unitsPerEm` handling (`zeroEmSquare()`).
- **Important data visible:**
  - Name strings include `ZeroEmSquareFont Regular`.
  - Appears intentionally constructed (FontCreator metadata) to stress em-square validity.
- **Dependencies:** Font loader validation path (`QRawFont` construction/`isValid()`/`unitsPerEm()`).
- **Integration role:** Guards against crashes/undefined behavior when em square is invalid/zero.
- **Risks:** If loader acceptance rules change, this may flip between “invalid” and “valid with corrected metrics”; test already tolerates both.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qrawfont/tst_qrawfont.cpp`
- **Purpose:** Comprehensive behavioral test suite for `QRawFont`, including loading, metadata, glyph mapping, metrics, fallback, and detach/copy semantics.
- **Important symbols/configuration:**
  - Test class `tst_QRawFont` under `#if !defined(QT_NO_RAWFONT)`.
  - Fixture paths loaded in `initTestCase()` via `QFINDTESTDATA`.
  - Uses `Q_DECLARE_METATYPE` for data-driven tests (`HintingPreference`, `Style`, `Weight`, writing systems).
  - Private API usage: `QRawFontPrivate` and `fontEngine` checks.
  - Key scenario tests:
    - invalid/default font state.
    - explicit raw fonts not entering system DB.
    - metadata checks (`familyName`, `style`, `weight`, `unitsPerEm`, `capHeight`).
    - glyph indices/advances (including kerning and subpixel behavior).
    - `fontTable("head")` magic-number check with endianness handling.
    - writing-system support and character support (BMP + UCS4).
    - `QRawFont::fromFont()` and fallback script behavior.
    - copy/detach lifetime safety (`qtbug65923_partal_clone`).
    - zero em-square robustness.
- **Dependencies:** `QtTest`, `QtGui` font stack (`QRawFont`, `QFontDatabase`, `QTextLayout`, `QGlyphRun`, `QFile`), plus private header `qrawfont_p.h`.
- **Integration role:** Regression net for font-engine internals and API contracts across platforms/backends.
- **Risks:**
  - Platform/backend variance (explicit FreeType/hinting exceptions, capHeight rounding).
  - Reliance on font fixture internals (glyph IDs, table bytes) can break with fixture churn.
  - Private-header dependency makes test sensitive to internal API shifts.
- **Study notes:**
  - Good map of expected `QRawFont` guarantees vs backend-dependent tolerances.
  - `fallbackFontsOrder()` is a targeted guard for writing-system-prioritized fallback list correctness.
  - `zeroEmSquare()` intentionally allows either invalid font or corrected positive `unitsPerEm`.

