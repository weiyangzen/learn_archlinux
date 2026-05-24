# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qeasingcurve.bin

Source group: `group-016207-9f0df9a90153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qbitmap.bin`
- **Purpose:** Qt 4.9-era serialized `QVariant` payload for type tag `QBitmap` (`"QBitmap"` appears as UTF-16 in header).
- **Important symbols/config:** Encodes type name + binary body; stream family implies `QDataStream::Qt_4_9` compatibility data.
- **Dependencies/integration:** Depends on `QVariant`/`QDataStream` binary layout and GUI metatype registration for `QBitmap`.
- **Risks/study notes:** Very small payload (27B), likely default/empty bitmap state; brittle to serialization format changes.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qbrush.bin`
- **Purpose:** Fixture for `QBrush` variant deserialization compatibility.
- **Important symbols/config:** Header contains `"QBrush"`; body includes repeated IEEE-754 `1.0` patterns (`3f f0 ...`) consistent with matrix/transform-like brush internals.
- **Dependencies/integration:** Relies on Qt GUI brush stream operators and metatype ID mapping.
- **Risks/study notes:** Payload is structured/nontrivial (105B); style/gradient internal layout changes can break byte-level assumptions.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qcolor.bin`
- **Purpose:** Serialized `QColor` variant sample for legacy stream decode.
- **Important symbols/config:** `"QColor"` tag present; compact body likely ARGB/state fields.
- **Dependencies/integration:** `QColor` stream operators + QVariant metatype handling.
- **Risks/study notes:** Small fixed fixture is good for regression detection, but may not cover extended color-space paths.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qcursor.bin`
- **Purpose:** `QCursor` legacy stream fixture.
- **Important symbols/config:** `"QCursor"` header; minimal payload (25B), probably basic cursor shape only.
- **Dependencies/integration:** Cursor support can be feature-gated (`QT_NO_CURSOR` in tests).
- **Risks/study notes:** Platform/cursor backend differences are a compatibility risk.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qeasingcurve.bin`
- **Purpose:** `QEasingCurve` variant stream sample.
- **Important symbols/config:** `"QEasingCurve"` tag; contains extra numeric bytes beyond default-zero footprint.
- **Dependencies/integration:** Depends on easing type enum + possible custom parameter serialization.
- **Risks/study notes:** Enum/value renumbering or additional fields could alter old/new conversion behavior.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qfont.bin`
- **Purpose:** Legacy `QFont` serialized variant.
- **Important symbols/config:** Includes UTF-16 family name `"DejaVu Sans"` and numeric style/size fields.
- **Dependencies/integration:** `QFont` stream operators, font attribute schema, metatype mapping.
- **Risks/study notes:** Cross-platform font substitution differs, but stream should preserve logical font fields.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qicon.bin`
- **Purpose:** `QIcon` variant compatibility fixture.
- **Important symbols/config:** `"QIcon"` + very short body (23B), likely null/default icon.
- **Dependencies/integration:** Icon engine serialization path in GUI.
- **Risks/study notes:** Real icon pixmap-engine payloads are more complex than this baseline fixture.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qimage.bin`
- **Purpose:** `QImage` stream fixture for QVariant.
- **Important symbols/config:** `"QImage"` tag; minimal body (25B), likely invalid/empty image.
- **Dependencies/integration:** Image stream operator + pixel format metadata handling.
- **Risks/study notes:** Does not appear to exercise non-empty pixel data paths.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qkeysequence.bin`
- **Purpose:** Legacy serialized `QKeySequence` variant.
- **Important symbols/config:** `"QKeySequence"` tag; body includes a small integer sequence payload.
- **Dependencies/integration:** Shortcut feature/config and key enum stability.
- **Risks/study notes:** Localized string representations are not covered by this binary fixture.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qmatrix.bin`
- **Purpose:** `QMatrix` stream compatibility data.
- **Important symbols/config:** Contains `1.0` diagonal (`3f f0`) and zeros, consistent with identity matrix.
- **Dependencies/integration:** 2D transform scalar ordering in stream format.
- **Risks/study notes:** Identity-only fixture won’t catch coefficient ordering bugs for non-identity matrices.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qmatrix4x4.bin`
- **Purpose:** `QMatrix4x4` legacy variant stream sample.
- **Important symbols/config:** 4x4 payload with repeated diagonal `1.0`, likely identity transform.
- **Dependencies/integration:** Float/double ordering and matrix serialization contract.
- **Risks/study notes:** Non-affine/projection cases not represented.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qpalette.bin`
- **Purpose:** Large `QPalette` compatibility fixture.
- **Important symbols/config:** `"QPalette"` tag; very large body (5065B), indicating many roles/groups/brush entries serialized.
- **Dependencies/integration:** Strong dependency on palette role schema and nested `QBrush/QColor` stream formats.
- **Risks/study notes:** Highest fragility in this set; any role-layout evolution may break strict legacy decode expectations.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qpen.bin`
- **Purpose:** `QPen` variant stream fixture.
- **Important symbols/config:** Includes brush/color-like substructure and scalar fields (width/style/cap/join likely encoded).
- **Dependencies/integration:** Pen serialization plus embedded brush serialization compatibility.
- **Risks/study notes:** Compound object; subtle enum/layout changes can cause cross-version drift.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qpixmap.bin`
- **Purpose:** Legacy `QPixmap` QVariant data.
- **Important symbols/config:** `"QPixmap"` with minimal body; likely null/default pixmap.
- **Dependencies/integration:** Pixmap stream operator and platform pixmap backend.
- **Risks/study notes:** Backend-specific behavior can differ; empty fixture has low coverage depth.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qpolygon.bin`
- **Purpose:** `QPolygon` stream fixture.
- **Important symbols/config:** `"QPolygon"` + short body, likely empty polygon.
- **Dependencies/integration:** Integer point container stream format.
- **Risks/study notes:** Non-empty vertex lists and large polygons are not exercised here.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qpolygonf.bin`
- **Purpose:** `QPolygonF` legacy fixture parallel to explicit old-stream test logic.
- **Important symbols/config:** `"QPolygonF"` tag; short payload (likely empty).
- **Dependencies/integration:** In `tst_qguivariant`, old-stream check actually reads `:/data/qpolygonf.bin` (different path), so this `stream/qt4.9` copy appears unused in current GUI test wiring.
- **Risks/study notes:** Potential orphan/duplication risk versus `test/data/qpolygonf.bin`.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qquaternion.bin`
- **Purpose:** `QQuaternion` stream compatibility sample.
- **Important symbols/config:** Contains one `1.0` and remaining zero-like components, consistent with identity quaternion.
- **Dependencies/integration:** Component order in stream (`scalar/x/y/z`) must stay stable.
- **Risks/study notes:** Non-identity rotations are not represented.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qregion.bin`
- **Purpose:** `QRegion` serialized variant fixture.
- **Important symbols/config:** Minimal payload with `"QRegion"` tag.
- **Dependencies/integration:** Region backend serialization and rectangle set encoding.
- **Risks/study notes:** Complex/disjoint regions likely not covered.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qtextformat.bin`
- **Purpose:** `QTextFormat` old-stream fixture.
- **Important symbols/config:** `"QTextFormat"` tag with compact payload including sentinel-like `ff ff ff ff`.
- **Dependencies/integration:** Text format property map serialization.
- **Risks/study notes:** Rich property sets/styles likely underrepresented by this compact sample.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qtextlength.bin`
- **Purpose:** `QTextLength` stream compatibility data.
- **Important symbols/config:** `"QTextLength"` tag; fixed-size numeric payload.
- **Dependencies/integration:** Unit type + numeric value encoding for text layout lengths.
- **Risks/study notes:** Edge units/negative or percentage extremes not evident.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qtransform.bin`
- **Purpose:** `QTransform` serialized fixture.
- **Important symbols/config:** Repeated diagonal `1.0` pattern indicates identity 3x3 transform payload.
- **Dependencies/integration:** Transform coefficient ordering and numeric precision in stream.
- **Risks/study notes:** Shear/perspective/non-identity paths not covered.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qvector2d.bin`
- **Purpose:** `QVector2D` variant stream sample.
- **Important symbols/config:** `"QVector2D"` header; all-zero coordinate payload.
- **Dependencies/integration:** Float component serialization and metatype registration.
- **Risks/study notes:** Only null vector case appears represented.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qvector3d.bin`
- **Purpose:** `QVector3D` compatibility fixture.
- **Important symbols/config:** `"QVector3D"` + zeroed 3-component payload.
- **Dependencies/integration:** Vector math type stream operators.
- **Risks/study notes:** Non-zero/NaN/infinity component behavior not exercised.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt4.9/qvector4d.bin`
- **Purpose:** `QVector4D` old-stream fixture.
- **Important symbols/config:** `"QVector4D"` with zeroed 4-component payload.
- **Dependencies/integration:** 4D vector stream encoding contract.
- **Risks/study notes:** Homogeneous-coordinate edge cases are not covered.

**Cross-file integration note:** These files match the same fixture pattern used by core `tst_qvariant` stream-compat tests (type-name prefix + serialized `QVariant` body for `Qt_4_9`). In this GUI test directory, current `tst_qguivariant.cpp` explicitly consumes `:/data/qpolygonf.bin`; `test/CMakeLists.txt` only glob-loads `data/*`, so `test/stream/qt4.9/*` looks like legacy/reference fixture content unless wired elsewhere in build tooling.

