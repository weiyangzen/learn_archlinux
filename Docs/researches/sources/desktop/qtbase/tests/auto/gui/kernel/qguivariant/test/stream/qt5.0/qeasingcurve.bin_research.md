# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qeasingcurve.bin

Source group: `group-016208-753e71c3392b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qbitmap.bin`
- **Purpose**: Golden serialized fixture for `QBitmap` in Qt 5.0 stream compatibility tests.
- **Important symbols/config**: Embedded UTF-16 type name `QBitmap`; short payload suggests a minimal/default bitmap state.
- **Dependencies**: `QVariant` streaming, `QDataStream` versioned format, `QBitmap` (`QtGui`).
- **Integration role**: Validates that deserializing historical Qt 5.0 binary data into current code still works.
- **Risks**: Binary fixture is opaque; hard to update safely without matching `QDataStream::Version`.
- **Study notes**: Reproduce by serializing a known `QBitmap` with stream version set to Qt 5.0 and byte-compare.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qbrush.bin`
- **Purpose**: Baseline serialized `QBrush` fixture.
- **Important symbols/config**: UTF-16 `QBrush`; payload includes repeated float-like bytes (`0x3f800000` pattern), likely transform/color/pattern defaults.
- **Dependencies**: `QBrush`, `QColor`, brush style encoding, `QDataStream`.
- **Integration role**: Guards `QBrush` QVariant stream backward compatibility.
- **Risks**: `QBrush` internals changed over Qt versions; fixture drift can break tests unexpectedly.
- **Study notes**: Inspect with a small Qt parser to print decoded brush style/color/transform.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qcolor.bin`
- **Purpose**: Serialized `QColor` reference blob.
- **Important symbols/config**: UTF-16 `QColor`; payload looks like compact ARGB or spec+channel encoding.
- **Dependencies**: `QColor` stream operators, color spec handling.
- **Integration role**: Ensures old `QColor` QVariant payloads decode identically.
- **Risks**: Color-spec enum/value reinterpretation across versions.
- **Study notes**: Verify decoded channel values via test helper instead of manual byte interpretation.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qcursor.bin`
- **Purpose**: Golden stream fixture for `QCursor`.
- **Important symbols/config**: UTF-16 `QCursor`; very small payload implies default cursor shape case.
- **Dependencies**: `QCursor` enum serialization and QtGui stream operators.
- **Integration role**: Prevents regressions in cursor QVariant deserialization.
- **Risks**: Platform-specific cursor data could differ if non-default cursors are used.
- **Study notes**: Confirm whether fixture represents `Qt::ArrowCursor`/default semantics.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qeasingcurve.bin`
- **Purpose**: Compatibility fixture for `QEasingCurve`.
- **Important symbols/config**: UTF-16 `QEasingCurve`; payload includes extra bytes consistent with type + parameterized curve data.
- **Dependencies**: `QEasingCurve` type enum/parameters, `QDataStream`.
- **Integration role**: Checks animation curve persistence compatibility through QVariant.
- **Risks**: Curve parameter defaults and custom-function handling are version-sensitive.
- **Study notes**: Decode to confirm easing type (e.g., linear vs non-linear with amplitude/period).

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qfont.bin`
- **Purpose**: Serialized `QFont` fixture.
- **Important symbols/config**: UTF-16 `QFont`; visible family string `Sans Serif`; payload likely includes size/weight/style flags.
- **Dependencies**: `QFont` serialization schema, string codec, enum packing.
- **Integration role**: Verifies legacy font variant streams remain readable.
- **Risks**: Font attribute layout has historically evolved; false breaks if format migration is incomplete.
- **Study notes**: Compare decoded font properties against expected textual fixture metadata.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qicon.bin`
- **Purpose**: Golden `QIcon` stream sample.
- **Important symbols/config**: UTF-16 `QIcon`; tiny payload indicates null/empty icon representation.
- **Dependencies**: `QIcon` stream operators and pixmap engine metadata handling.
- **Integration role**: Protects null/empty icon serialization compatibility in QVariant.
- **Risks**: Theme/engine-specific icon data can be non-portable; likely avoided here by minimal payload.
- **Study notes**: Confirm fixture intentionally models empty icon to reduce platform variance.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qimage.bin`
- **Purpose**: Serialized `QImage` compatibility fixture.
- **Important symbols/config**: UTF-16 `QImage`; minimal payload suggests null/default image.
- **Dependencies**: `QImage` stream format (size/format/pixels), `QDataStream`.
- **Integration role**: Ensures backward-compatible read path for image variants.
- **Risks**: Real pixel-format changes would not be covered by a null fixture alone.
- **Study notes**: Add/locate separate non-empty image fixtures when validating full codec behavior.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qkeysequence.bin`
- **Purpose**: Golden stream blob for `QKeySequence`.
- **Important symbols/config**: UTF-16 `QKeySequence`; payload includes integer-like keycode data for one sequence item.
- **Dependencies**: Key enum encoding and sequence ordering rules.
- **Integration role**: Checks that old key sequence variants deserialize to same shortcuts.
- **Risks**: Key enum remapping or modifier handling changes.
- **Study notes**: Decode and verify actual key combination in test expectations.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qmatrix.bin`
- **Purpose**: `QMatrix` serialization fixture.
- **Important symbols/config**: UTF-16 `QMatrix`; repeated `1.0`/`0.0` float patterns suggest identity matrix.
- **Dependencies**: 2D matrix numeric stream encoding.
- **Integration role**: Guards stable matrix QVariant format for Qt 5.0 data.
- **Risks**: Floating-point precision/endianness assumptions in raw comparison workflows.
- **Study notes**: Confirm identity matrix interpretation using a parser.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qmatrix4x4.bin`
- **Purpose**: `QMatrix4x4` legacy fixture.
- **Important symbols/config**: UTF-16 `QMatrix4x4`; multiple `1.0` slots and many zeros consistent with identity 4x4.
- **Dependencies**: 16-float matrix serialization.
- **Integration role**: Validates 3D transform data backward compatibility.
- **Risks**: ABI/packing changes in math types; strict byte fixtures can be fragile.
- **Study notes**: Decode all 16 elements and compare against expected matrix layout order.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qpalette.bin`
- **Purpose**: Large serialized `QPalette` reference fixture.
- **Important symbols/config**: UTF-16 `QPalette`; very large payload likely stores many role/group brush/color entries.
- **Dependencies**: `QPalette`, `QBrush`, `QColor` nested stream formats.
- **Integration role**: High-coverage compatibility check for complex nested GUI state in QVariant streams.
- **Risks**: Most brittle fixture in this set; any role ordering or default palette schema change can break decode/compare.
- **Study notes**: Use structured decode tooling to map bytes to `ColorRole`/`ColorGroup` values before modifying tests.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qpen.bin`
- **Purpose**: Serialized `QPen` fixture.
- **Important symbols/config**: UTF-16 `QPen`; payload likely contains width/style/cap/join plus embedded brush/color info.
- **Dependencies**: `QPen` + nested `QBrush` stream logic.
- **Integration role**: Protects drawing-primitive style compatibility in QVariant data.
- **Risks**: Enum evolution (pen styles/caps) and nested object schema drift.
- **Study notes**: Decode and document canonical expected pen properties for easier maintenance.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qpixmap.bin`
- **Purpose**: Legacy `QPixmap` stream fixture.
- **Important symbols/config**: UTF-16 `QPixmap`; tiny payload implies null/default pixmap.
- **Dependencies**: `QPixmap` stream support, platform pixmap backend abstraction.
- **Integration role**: Ensures baseline pixmap variant decoding remains stable.
- **Risks**: Non-null pixmaps may vary by platform/plugin; this fixture likely avoids that.
- **Study notes**: Keep null fixture for portability; test non-null separately with controlled image data if needed.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qpolygon.bin`
- **Purpose**: `QPolygon` compatibility fixture.
- **Important symbols/config**: UTF-16 `QPolygon`; minimal payload likely empty polygon.
- **Dependencies**: Point list serialization (`QPoint` arrays).
- **Integration role**: Checks container geometry variant backward compatibility.
- **Risks**: Empty-only coverage misses coordinate encoding edge cases.
- **Study notes**: Add/validate fixtures with non-empty polygons for stronger regression signal.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qquaternion.bin`
- **Purpose**: `QQuaternion` serialized fixture.
- **Important symbols/config**: UTF-16 `QQuaternion`; float payload pattern suggests simple/default quaternion.
- **Dependencies**: Quaternion 4-float stream format.
- **Integration role**: Preserves 3D math variant stream compatibility.
- **Risks**: Component ordering (`scalar/vector` order) confusion across implementations.
- **Study notes**: Decode and explicitly record expected `(w,x,y,z)` values.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qregion.bin`
- **Purpose**: Legacy `QRegion` stream blob.
- **Important symbols/config**: UTF-16 `QRegion`; short payload indicates empty/default region.
- **Dependencies**: Region shape serialization and platform-independent representation.
- **Integration role**: Verifies default region compatibility via QVariant.
- **Risks**: Complex/non-rectangular region formats may not be covered.
- **Study notes**: Pair with non-empty region fixtures if investigating clipping regressions.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qtextformat.bin`
- **Purpose**: Serialized `QTextFormat` fixture.
- **Important symbols/config**: UTF-16 `QTextFormat`; payload includes type/properties blob (likely sparse/default).
- **Dependencies**: Rich-text property map stream encoding.
- **Integration role**: Ensures Qt 5.0 text formatting variants can still be parsed.
- **Risks**: Property ID/value schema changes can silently alter formatting behavior.
- **Study notes**: Decode property map keys/values to understand exact covered feature subset.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qtextlength.bin`
- **Purpose**: `QTextLength` compatibility fixture.
- **Important symbols/config**: UTF-16 `QTextLength`; payload likely contains type enum + numeric value.
- **Dependencies**: Text layout length semantics (fixed/percentage/variable).
- **Integration role**: Guards table/layout length QVariant stream compatibility.
- **Risks**: Enum meaning changes could preserve bytes but alter behavior.
- **Study notes**: Decode and assert semantic type/value, not just byte equality.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qtransform.bin`
- **Purpose**: Serialized `QTransform` fixture.
- **Important symbols/config**: UTF-16 `QTransform`; float layout shows identity-like 3x3 transform.
- **Dependencies**: 2D affine/projective transform stream format.
- **Integration role**: Confirms old transform variants decode correctly.
- **Risks**: Precision issues and matrix-element ordering mismatches.
- **Study notes**: Verify element order (`m11..m33`) during decode documentation.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qvector2d.bin`
- **Purpose**: `QVector2D` stream fixture.
- **Important symbols/config**: UTF-16 `QVector2D`; two-float payload, appears zero/default.
- **Dependencies**: QtGui vector math serialization.
- **Integration role**: Backward compatibility check for 2D vector QVariant payloads.
- **Risks**: Only default-value coverage if zero vector.
- **Study notes**: Include non-zero fixture when validating numeric precision behavior.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qvector3d.bin`
- **Purpose**: `QVector3D` serialized fixture.
- **Important symbols/config**: UTF-16 `QVector3D`; three-float payload, likely zero/default.
- **Dependencies**: 3D vector stream operators.
- **Integration role**: Maintains compatibility for 3D vector variants.
- **Risks**: Component order/precision regressions not stressed by zero vector.
- **Study notes**: Decode and document component values explicitly.

### `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/stream/qt5.0/qvector4d.bin`
- **Purpose**: `QVector4D` compatibility fixture.
- **Important symbols/config**: UTF-16 `QVector4D`; four-float payload, likely default values.
- **Dependencies**: 4D vector serialization.
- **Integration role**: Final vector-type check in QVariant Qt 5.0 stream fixture set.
- **Risks**: Limited behavioral coverage if all-zero/default.
- **Study notes**: Keep alongside non-default vectors for stronger migration confidence.

