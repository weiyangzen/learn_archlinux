# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qvariant/stream/qt4.9/qvariantlist.bin

Source group: `group-015302-4fe9c967cc8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `bool.bin`
- **Purpose:** Golden Qt 4.9 stream fixture for `QVariant(bool)`.
- **Important symbols/config:** UTF-16BE type tag `"bool"`; post-tag marker `0x01` (matches bool metatype in this fixture set); payload byte `0x00`.
- **Dependencies:** Read by `tst_QVariant::loadQVariantFromDataStream(QDataStream::Qt_4_9)` and compared via `QMetaType::fromName`.
- **Integration role:** Confirms legacy bool type id mapping and variant type reconstruction from stream.
- **Risks:** Any change in legacy bool encoding/id breaks backward-compat tests.
- **Study notes:** Layout pattern here matches the rest: `[QString typeName][QVariant body]`.

## `char.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(char)`.
- **Important symbols/config:** Type tag `"char"`; marker byte `0x83`; payload `0xF0`.
- **Dependencies:** Same Qt test stream loader/saver path.
- **Integration role:** Covers signed 8-bit scalar legacy serialization path.
- **Risks:** Signedness assumptions and enum-id drift across Qt versions.
- **Study notes:** Marker differs from low ids, indicating legacy/extended numeric type encoding.

## `double.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(double)`.
- **Important symbols/config:** Type tag `"double"`; marker `0x06`; 8-byte zero payload.
- **Dependencies:** Qt 4.9 `QDataStream` variant operators.
- **Integration role:** Verifies floating-point metatype decode and stream compatibility.
- **Risks:** Endianness/version coupling for floating payload layout.
- **Study notes:** Payload appears as IEEE-754 zero in big-endian stream order.

## `float.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(float)`.
- **Important symbols/config:** Type tag `"float"`; marker `0x87`; zeroed float payload area.
- **Dependencies:** Same variant stream test harness.
- **Integration role:** Ensures legacy float-specific id/encoding remains loadable.
- **Risks:** Float type-id compatibility is historically brittle vs `double`.
- **Study notes:** Uses extended marker space (`0x8x`) unlike core ids.

## `int.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(int)`.
- **Important symbols/config:** Type tag `"int"`; marker `0x02`; 4-byte zero payload.
- **Dependencies:** `QMetaType::fromName("int")` + stream decode.
- **Integration role:** Baseline integer compatibility check.
- **Risks:** Minimal; mostly guards accidental format regressions.
- **Study notes:** One of the clearest “core type id + fixed payload” examples.

## `long.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(long)`.
- **Important symbols/config:** Type tag `"long"`; marker `0x81`; payload bytes `ff ff ff ff b6 39 b3 f0`.
- **Dependencies:** Legacy numeric stream support.
- **Integration role:** Covers platform-sensitive `long` serialization compatibility.
- **Risks:** `long` width differs by ABI (32/64-bit), so fixture interpretation is platform-fragile.
- **Study notes:** Extended marker indicates non-core canonical QVariant id path.

## `qbitarray.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QBitArray)`.
- **Important symbols/config:** Type tag `"QBitArray"`; marker `0x0D`; empty-like payload.
- **Dependencies:** `QBitArray` stream operators + QVariant stream wrapper.
- **Integration role:** Validates container-like bit storage type registration and decode.
- **Risks:** Internal bitarray serialization changes break fixture parity.
- **Study notes:** Payload indicates zero-length state.

## `qbytearray.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QByteArray)`.
- **Important symbols/config:** Type tag `"QByteArray"`; marker `0x0C`; payload starts `ff ff ff ff` (null/sentinel length style).
- **Dependencies:** `QByteArray` datastream codec.
- **Integration role:** Checks byte-array null/empty representation compatibility.
- **Risks:** Null-vs-empty semantics can regress silently.
- **Study notes:** Sentinel length is key compatibility signal.

## `qchar.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QChar)`.
- **Important symbols/config:** Type tag `"QChar"`; marker `0x07`; 2-byte zero char payload.
- **Dependencies:** QChar stream serialization.
- **Integration role:** Confirms 16-bit character metatype path.
- **Risks:** Character width/encoding assumptions in stream format.
- **Study notes:** Distinct from `char.bin` (narrow signed char case).

## `qdate.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QDate)`.
- **Important symbols/config:** Type tag `"QDate"`; marker `0x0E`; zero date payload.
- **Dependencies:** QDate datastream serialization.
- **Integration role:** Ensures date type remains reconstructible from old streams.
- **Risks:** Epoch/internal day-number encoding changes.
- **Study notes:** Payload looks like default/invalid date.

## `qdatetime.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QDateTime)`.
- **Important symbols/config:** Type tag `"QDateTime"`; marker `0x10`; payload ends with `ff ff ff ff ff`.
- **Dependencies:** QDateTime stream codec and timezone/status bits.
- **Integration role:** Guards more complex temporal type compatibility.
- **Risks:** Time-spec/timezone representation changed across Qt generations.
- **Study notes:** Nontrivial payload suggests invalid/default + flags encoding.

## `qline.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QLine)`.
- **Important symbols/config:** Type tag `"QLine"`; marker `0x17`; all-zero coordinate payload.
- **Dependencies:** QLine stream operators.
- **Integration role:** Geometry primitive compatibility check.
- **Risks:** Coordinate packing/order regressions.
- **Study notes:** Appears to encode default `(0,0)-(0,0)`.

## `qlinef.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QLineF)`.
- **Important symbols/config:** Type tag `"QLineF"`; marker `0x18`; zeroed floating coordinate payload.
- **Dependencies:** QLineF streaming.
- **Integration role:** Floating geometry variant compatibility.
- **Risks:** Float precision/ordering changes.
- **Study notes:** Mirrors `qline.bin` but with double-sized coordinate slots.

## `qlocale.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QLocale)`.
- **Important symbols/config:** Type tag `"QLocale"`; marker `0x12`; embedded UTF-16BE `"en_US"`.
- **Dependencies:** QLocale stream codec and locale name normalization.
- **Integration role:** Validates locale-name based reconstruction under legacy stream version.
- **Risks:** Locale canonicalization rules can alter serialized payload.
- **Study notes:** Only fixture here with clear human-readable embedded payload.

## `qlonglong.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(qlonglong)`.
- **Important symbols/config:** Type tag `"qlonglong"`; marker `0x04`; 8-byte zero payload.
- **Dependencies:** 64-bit signed integer stream support.
- **Integration role:** Confirms canonical 64-bit integral path.
- **Risks:** Low; mostly id/width compatibility guard.
- **Study notes:** Core numeric id pattern, unlike `long`.

## `qpoint.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QPoint)`.
- **Important symbols/config:** Type tag `"QPoint"`; marker `0x19`; two zero ints.
- **Dependencies:** QPoint stream operators.
- **Integration role:** Integer point geometry compatibility.
- **Risks:** Field order or type-size changes.
- **Study notes:** Default point payload signature.

## `qpointf.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QPointF)`.
- **Important symbols/config:** Type tag `"QPointF"`; marker `0x1A`; zero float/double coords.
- **Dependencies:** QPointF streaming.
- **Integration role:** Floating point geometry compatibility.
- **Risks:** Precision/endianness sensitivity.
- **Study notes:** Default `(0,0)` in floating representation.

## `qrect.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QRect)`.
- **Important symbols/config:** Type tag `"QRect"`; marker `0x13`; includes trailing `ff` bytes.
- **Dependencies:** QRect stream format (position + size/edges).
- **Integration role:** Tests nontrivial integer-geometry decoding.
- **Risks:** QRect historical representation differences (size vs bottom-right conventions).
- **Study notes:** Mixed zero and `-1` fields likely encode default/empty semantics.

## `qrectf.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QRectF)`.
- **Important symbols/config:** Type tag `"QRectF"`; marker `0x14`; all-zero floating payload.
- **Dependencies:** QRectF streaming.
- **Integration role:** Floating rectangle compatibility check.
- **Risks:** Float precision and field order compatibility.
- **Study notes:** Looks like default empty rect at origin.

## `qsize.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QSize)`.
- **Important symbols/config:** Type tag `"QSize"`; marker `0x15`; payload all `ff` (likely `-1,-1`).
- **Dependencies:** QSize stream codec.
- **Integration role:** Captures invalid-size sentinel representation.
- **Risks:** Invalid/default size semantics can change subtly.
- **Study notes:** Distinct from zero-initialized geometry fixtures.

## `qsizef.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QSizeF)`.
- **Important symbols/config:** Type tag `"QSizeF"`; marker `0x16`; two `0xBFF0000000000000` values (likely `-1.0, -1.0`).
- **Dependencies:** QSizeF streaming.
- **Integration role:** Floating invalid-size sentinel compatibility.
- **Risks:** Sentinel encoding changes or float canonicalization.
- **Study notes:** Strong indicator of “invalid” rather than zero size.

## `qstring.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QString)`.
- **Important symbols/config:** Type tag `"QString"`; marker `0x0A`; sentinel `ff ff ff ff`.
- **Dependencies:** QString stream null/empty rules.
- **Integration role:** Verifies null-string compatibility in QVariant streams.
- **Risks:** Null vs empty string behavior regressions.
- **Study notes:** Likely encodes null QString, not empty QString.

## `qstringlist.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QStringList)`.
- **Important symbols/config:** Type tag `"QStringList"`; marker `0x0B`; zero list length payload.
- **Dependencies:** QStringList datastream support.
- **Integration role:** Container metatype compatibility baseline.
- **Risks:** List serialization versioning changes.
- **Study notes:** Appears to be empty list.

## `qtime.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QTime)`.
- **Important symbols/config:** Type tag `"QTime"`; marker `0x0F`; `ff ff ff ff` payload.
- **Dependencies:** QTime stream codec.
- **Integration role:** Validates time invalid/default sentinel path.
- **Risks:** Internal msec-from-midnight sentinel conventions.
- **Study notes:** Sentinel aligns with invalid-time encoding pattern.

## `qulonglong.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(qulonglong)`.
- **Important symbols/config:** Type tag `"qulonglong"`; marker `0x05`; 8-byte zero payload.
- **Dependencies:** Unsigned 64-bit streaming.
- **Integration role:** Complements signed 64-bit fixture for id split.
- **Risks:** Low; mostly guards id mapping.
- **Study notes:** Canonical core numeric fixture.

## `qurl.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(QUrl)`.
- **Important symbols/config:** Type tag `"QUrl"`; marker `0x11`; sentinel `ff ff ff ff`.
- **Dependencies:** QUrl stream serialization and null/empty URL state rules.
- **Integration role:** Ensures URL metatype survives Qt 4.9 stream read/write.
- **Risks:** QUrl serialization changed historically; high compatibility sensitivity.
- **Study notes:** Sentinel likely represents default/empty URL payload element.

## `qvariant.bin`
- **Purpose:** Qt 4.9 fixture for nested `QVariant` type.
- **Important symbols/config:** Type tag `"QVariant"`; marker `0x8A`; nested body includes inner type marker `0x01` + sentinel.
- **Dependencies:** Recursive QVariant stream operators.
- **Integration role:** Checks self-referential variant serialization path.
- **Risks:** Nested-type envelope format is easy to regress.
- **Study notes:** Only fixture showing explicit nested variant structure in bytes.

## `qvarianthash.bin`
- **Purpose:** Qt 4.9 fixture for `QVariantHash`.
- **Important symbols/config:** Type tag `"QVariantHash"`; marker `0x1C`; zero-entry payload.
- **Dependencies:** Hash container stream codecs + QVariant element serialization.
- **Integration role:** Verifies associative container metatype load/save.
- **Risks:** Key/value ordering/encoding compatibility.
- **Study notes:** Empty hash baseline fixture.

## `qvariantlist.bin`
- **Purpose:** Qt 4.9 fixture for `QVariantList`.
- **Important symbols/config:** Type tag `"QVariantList"`; marker `0x09`; zero-entry payload.
- **Dependencies:** List container serialization for QVariant elements.
- **Integration role:** Basic sequence-container compatibility.
- **Risks:** Element framing/version tag changes.
- **Study notes:** Empty list used as stable minimal fixture.

## `qvariantmap.bin`
- **Purpose:** Qt 4.9 fixture for `QVariantMap`.
- **Important symbols/config:** Type tag `"QVariantMap"`; marker `0x08`; zero-entry payload.
- **Dependencies:** Map container stream codec.
- **Integration role:** Ordered associative variant container compatibility.
- **Risks:** String-key encoding and map framing changes.
- **Study notes:** Empty map baseline.

## `short.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(short)`.
- **Important symbols/config:** Type tag `"short"`; marker `0x82`; payload `0xB3F0`.
- **Dependencies:** Legacy short integer stream support.
- **Integration role:** Covers non-canonical C++ integral alias serialization.
- **Risks:** Width/signedness portability.
- **Study notes:** Extended marker family like `char/long/ushort`.

## `uchar.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(uchar)`.
- **Important symbols/config:** Type tag `"uchar"`; marker `0x86`; payload `0x00`.
- **Dependencies:** Unsigned 8-bit stream path.
- **Integration role:** Ensures `uchar` alias compatibility distinct from `QChar`.
- **Risks:** Alias normalization could collapse this path unexpectedly.
- **Study notes:** Smallest payload fixture.

## `uint.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(uint)`.
- **Important symbols/config:** Type tag `"uint"`; marker `0x03`; 4-byte zero payload.
- **Dependencies:** Unsigned int serialization.
- **Integration role:** Canonical unsigned integer compatibility.
- **Risks:** Low.
- **Study notes:** Paired core-id fixture with `int.bin`.

## `ulong.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(ulong)`.
- **Important symbols/config:** Type tag `"ulong"`; marker `0x84`; payload ends `b6 39 b3 f0`.
- **Dependencies:** Legacy `unsigned long` serialization.
- **Integration role:** ABI-sensitive unsigned long compatibility check.
- **Risks:** Strong platform dependence (32/64-bit `ulong`).
- **Study notes:** Mirrors `long.bin` risk profile.

## `ushort.bin`
- **Purpose:** Qt 4.9 fixture for `QVariant(ushort)`.
- **Important symbols/config:** Type tag `"ushort"`; marker `0x85`; payload `0xB400`.
- **Dependencies:** Legacy unsigned short path.
- **Integration role:** Ensures alias type survives versioned stream decode.
- **Risks:** Width and signedness assumptions.
- **Study notes:** Extended marker, 2-byte payload.

## `void.bin`
- **Purpose:** Qt 4.9 fixture for `"void"` metatype edge case.
- **Important symbols/config:** Type tag `"void"`; marker `0x00`; sentinel payload.
- **Dependencies:** Special handling in test: `if (id == QMetaType::Void) return;`.
- **Integration role:** Validates that loader recognizes but skips unsupported `QVariant(void)` construction.
- **Risks:** If skip logic changes, this fixture will fail by design.
- **Study notes:** Explicit negative/control fixture rather than normal round-trip case.

## Cross-file integration notes
- All files are resource fixtures under `:/stream/qt4.9/` used by `dataStream_data()`, `loadQVariantFromDataStream()`, and `saveQVariantFromDataStream()` in `tst_qvariant.cpp`.
- Test behavior is mostly **type-level**: it verifies resolved metatype consistency and light binary prefix checks (`left(5)`), not full payload identity.
- Main risk cluster: legacy type ids and payload conventions for alias types (`long`, `ulong`, `short`, etc.) and null/invalid sentinels (`ff ff ff ff`) across Qt stream versions.

