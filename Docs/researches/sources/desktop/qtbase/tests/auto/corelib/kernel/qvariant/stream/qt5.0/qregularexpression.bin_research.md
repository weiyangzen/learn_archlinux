# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qregularexpression.bin

Source group: `group-015303-a78d52549009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/bool.bin`
- Purpose: Golden Qt 5.0 stream fixture for `(typeName, QVariant)` with `typeName="bool"`.
- Important symbols/configuration: Used by `tst_QVariant::dataStream_data/loadQVariantFromDataStream/saveQVariantFromDataStream` with `QDataStream::Qt_5_0`.
- Dependencies/integration role: Exercises `QVariant::load/save` + `QMetaType` resolution (`Bool` id `1`).
- Risks/study notes: Binary ABI-coupled; payload pattern is `typeId=1`, `is_null=1`, value byte `0`.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/char.bin`
- Purpose: Fixture for `char` QVariant streaming.
- Important symbols/configuration: Resource enumerated from `:/stream/qt5.0/*.bin`.
- Dependencies/integration role: Validates `QMetaType::Char` id `34` path.
- Risks/study notes: Format-sensitive; payload shows null/default char (`0`).

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/double.bin`
- Purpose: Fixture for `double` QVariant streaming.
- Important symbols/configuration: Loaded/saved with stream version pinned to Qt 5.0.
- Dependencies/integration role: `QMetaType::Double` id `6`.
- Risks/study notes: Includes IEEE-754 payload bytes for default `0.0`; endian/format changes would break.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/float.bin`
- Purpose: Fixture for `float` QVariant streaming.
- Important symbols/configuration: Same Qt 5.0 stream harness.
- Dependencies/integration role: `QMetaType::Float` id `38`.
- Risks/study notes: Stores float payload for default `0.0f`; strict byte-compat requirement.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/int.bin`
- Purpose: Fixture for `int` QVariant streaming.
- Important symbols/configuration: Test compares loaded type and a small saved prefix.
- Dependencies/integration role: `QMetaType::Int` id `2`.
- Risks/study notes: Payload is zeroed 32-bit integer.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/long.bin`
- Purpose: Fixture for `long` QVariant streaming.
- Important symbols/configuration: Consumed only via stream regression tests.
- Dependencies/integration role: `QMetaType::Long` id `32`.
- Risks/study notes: Width/ABI assumptions are encoded in payload bytes.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qbitarray.bin`
- Purpose: Fixture for `QBitArray` QVariant streaming.
- Important symbols/configuration: Type name is UTF-16 stream prefix + QVariant body.
- Dependencies/integration role: `QMetaType::QBitArray` id `13`.
- Risks/study notes: Default empty bitarray representation is version-format dependent.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qbytearray.bin`
- Purpose: Fixture for `QByteArray` QVariant streaming.
- Important symbols/configuration: Checked in both load and save regression paths.
- Dependencies/integration role: `QMetaType::QByteArray` id `12`.
- Risks/study notes: Contains `0xFFFFFFFF` null/empty marker style used by stream format.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qchar.bin`
- Purpose: Fixture for `QChar` QVariant streaming.
- Important symbols/configuration: Selected automatically from resource directory listing.
- Dependencies/integration role: `QMetaType::QChar` id `7`.
- Risks/study notes: Payload encodes default null character.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qdate.bin`
- Purpose: Fixture for `QDate` QVariant streaming.
- Important symbols/configuration: Stream version is explicit (`Qt_5_0`).
- Dependencies/integration role: `QMetaType::QDate` id `14`.
- Risks/study notes: Uses Qt date sentinel bytes for default/invalid date state.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qdatetime.bin`
- Purpose: Fixture for `QDateTime` QVariant streaming.
- Important symbols/configuration: Loaded with `stream >> typeName >> loadedVariant`.
- Dependencies/integration role: `QMetaType::QDateTime` id `16`.
- Risks/study notes: Encodes multiple fields/sentinels (date/time/timezone state), format-fragile.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qline.bin`
- Purpose: Fixture for `QLine` QVariant streaming.
- Important symbols/configuration: Used as resource testdata baked into `tst_qvariant`.
- Dependencies/integration role: `QMetaType::QLine` id `23`.
- Risks/study notes: Default coordinates serialized as zeros.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qlinef.bin`
- Purpose: Fixture for `QLineF` QVariant streaming.
- Important symbols/configuration: Byte prefix checked on save path.
- Dependencies/integration role: `QMetaType::QLineF` id `24`.
- Risks/study notes: Floating-point coordinate bytes are ABI/format sensitive.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qlocale.bin`
- Purpose: Fixture for `QLocale` QVariant streaming.
- Important symbols/configuration: Parsed under Qt 5.0 stream rules.
- Dependencies/integration role: `QMetaType::QLocale` id `18`.
- Risks/study notes: Payload includes locale string data (`en_US`), so locale serialization changes would affect it.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qlonglong.bin`
- Purpose: Fixture for `qlonglong` QVariant streaming.
- Important symbols/configuration: Same stream harness as other primitive fixtures.
- Dependencies/integration role: `QMetaType::LongLong` id `4`.
- Risks/study notes: Stores 64-bit zero payload.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qpoint.bin`
- Purpose: Fixture for `QPoint` QVariant streaming.
- Important symbols/configuration: Data row generated from filename.
- Dependencies/integration role: `QMetaType::QPoint` id `25`.
- Risks/study notes: Default point `(0,0)` bytes.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qpointf.bin`
- Purpose: Fixture for `QPointF` QVariant streaming.
- Important symbols/configuration: Version-pinned data stream.
- Dependencies/integration role: `QMetaType::QPointF` id `26`.
- Risks/study notes: Double/float coordinate encoding is strict-format.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qrect.bin`
- Purpose: Fixture for `QRect` QVariant streaming.
- Important symbols/configuration: Regression target for default rectangle encoding.
- Dependencies/integration role: `QMetaType::QRect` id `19`.
- Risks/study notes: Contains sentinel `-1` values used by null rectangle semantics.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qrectf.bin`
- Purpose: Fixture for `QRectF` QVariant streaming.
- Important symbols/configuration: Loaded/saved via shared Qt 5.0 test functions.
- Dependencies/integration role: `QMetaType::QRectF` id `20`.
- Risks/study notes: Float rectangle fields are serialized raw; representation drift breaks fixture.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qregularexpression.bin`
- Purpose: Fixture for `QRegularExpression` QVariant streaming.
- Important symbols/configuration: Feature-tied type in metatype table.
- Dependencies/integration role: `QMetaType::QRegularExpression` id `44`.
- Risks/study notes: If regex feature/config changes serialization or availability, this fixture is high-risk.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qsize.bin`
- Purpose: Fixture for `QSize` QVariant streaming.
- Important symbols/configuration: Uses standard resource-driven data rows.
- Dependencies/integration role: `QMetaType::QSize` id `21`.
- Risks/study notes: Default invalid size sentinel (`-1,-1`) is serialized.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qsizef.bin`
- Purpose: Fixture for `QSizeF` QVariant streaming.
- Important symbols/configuration: Stream version locked to `Qt_5_0`.
- Dependencies/integration role: `QMetaType::QSizeF` id `22`.
- Risks/study notes: Payload includes float sentinel values (looks like `-1.0,-1.0`).

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qstring.bin`
- Purpose: Fixture for `QString` QVariant streaming.
- Important symbols/configuration: Verified through load/save test pair.
- Dependencies/integration role: `QMetaType::QString` id `10`.
- Risks/study notes: Uses null-string marker bytes (`0xFFFFFFFF`).

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qstringlist.bin`
- Purpose: Fixture for `QStringList` QVariant streaming.
- Important symbols/configuration: Included by `CMakeLists.txt` testdata resource.
- Dependencies/integration role: `QMetaType::QStringList` id `11`.
- Risks/study notes: Default list length encoding (`0`) is format-sensitive.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qtime.bin`
- Purpose: Fixture for `QTime` QVariant streaming.
- Important symbols/configuration: Streamed as typed QVariant in Qt 5.0 format.
- Dependencies/integration role: `QMetaType::QTime` id `15`.
- Risks/study notes: Contains null/invalid time marker bytes (`0xFFFFFFFF`).

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qulonglong.bin`
- Purpose: Fixture for `qulonglong` QVariant streaming.
- Important symbols/configuration: Same regression harness as other numerics.
- Dependencies/integration role: `QMetaType::ULongLong` id `5`.
- Risks/study notes: 64-bit unsigned zero payload.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qurl.bin`
- Purpose: Fixture for `QUrl` QVariant streaming.
- Important symbols/configuration: `typeName` + QVariant body format.
- Dependencies/integration role: `QMetaType::QUrl` id `17`.
- Risks/study notes: Null URL marker is serialized (`0xFFFFFFFF` pattern).

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/quuid.bin`
- Purpose: Fixture for `QUuid` QVariant streaming.
- Important symbols/configuration: Resource-based compatibility sample.
- Dependencies/integration role: `QMetaType::QUuid` id `30`.
- Risks/study notes: Default UUID all-zero bytes.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qvariant.bin`
- Purpose: Fixture for nested `QVariant`-typed QVariant streaming.
- Important symbols/configuration: Tests QVariant-of-QVariant serialization path.
- Dependencies/integration role: `QMetaType::QVariant` id `41`.
- Risks/study notes: Payload includes nested variant header bytes; easy to regress with internal logic changes.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qvarianthash.bin`
- Purpose: Fixture for `QVariantHash` QVariant streaming.
- Important symbols/configuration: Enumerated from `:/stream/qt5.0/`.
- Dependencies/integration role: `QMetaType::QVariantHash` id `28`.
- Risks/study notes: Default empty hash count encoding is version-bound.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qvariantlist.bin`
- Purpose: Fixture for `QVariantList` QVariant streaming.
- Important symbols/configuration: Save test compares only leading bytes (`left(5)`), then round-trips.
- Dependencies/integration role: `QMetaType::QVariantList` id `9`.
- Risks/study notes: Empty list payload (`0` count) may differ if format evolves.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/qvariantmap.bin`
- Purpose: Fixture for `QVariantMap` QVariant streaming.
- Important symbols/configuration: Part of built-in test resources (`BUILTIN_TESTDATA`).
- Dependencies/integration role: `QMetaType::QVariantMap` id `8`.
- Risks/study notes: Empty map encoding (`0` entries) is ABI-coupled.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/short.bin`
- Purpose: Fixture for `short` QVariant streaming.
- Important symbols/configuration: Qt 5.0 stream version coverage for primitive signed 16-bit.
- Dependencies/integration role: `QMetaType::Short` id `33`.
- Risks/study notes: Two-byte zero payload.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/uchar.bin`
- Purpose: Fixture for `uchar` QVariant streaming.
- Important symbols/configuration: Stream compatibility sample for unsigned 8-bit type.
- Dependencies/integration role: `QMetaType::UChar` id `37`.
- Risks/study notes: Single-byte zero payload.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/uint.bin`
- Purpose: Fixture for `uint` QVariant streaming.
- Important symbols/configuration: Loaded/saved with Qt 5.0 stream version.
- Dependencies/integration role: `QMetaType::UInt` id `3`.
- Risks/study notes: 32-bit zero payload.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/ulong.bin`
- Purpose: Fixture for `ulong` QVariant streaming.
- Important symbols/configuration: Primitive-width coverage for platform `unsigned long`.
- Dependencies/integration role: `QMetaType::ULong` id `35`.
- Risks/study notes: Size/ABI dependent payload width.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/ushort.bin`
- Purpose: Fixture for `ushort` QVariant streaming.
- Important symbols/configuration: Part of primitive compatibility matrix.
- Dependencies/integration role: `QMetaType::UShort` id `36`.
- Risks/study notes: Two-byte zero payload.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt5.0/void.bin`
- Purpose: Special-case fixture for `typeName="void"` in stream corpus.
- Important symbols/configuration: `loadQVariantFromDataStream`/`saveQVariantFromDataStream` explicitly early-return when `QMetaType::fromName(typeName) == QMetaType::Void`.
- Dependencies/integration role: Validates handling of unsupported `void` QVariant content without hard failure.
- Risks/study notes: Payload shows `typeId=0` (invalid QVariant type id) with null marker; this file intentionally exercises skip-path semantics.

