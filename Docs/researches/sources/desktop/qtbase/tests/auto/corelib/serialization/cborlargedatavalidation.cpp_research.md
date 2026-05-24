# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/cborlargedatavalidation.cpp

Source group: `group-015360-b2ee84bb371b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/CMakeLists.txt`

- **Purpose:** Defines which serialization-related auto-test subdirectories are built under `qtbase/tests/auto/corelib/serialization`.
- **Important symbols/configuration:** Uses feature/target/platform gates:
  - `QT_FEATURE_cborstreamwriter` controls `qcborstreamwriter`.
  - `QT_BUILD_WASM_BATCHED_TESTS` excludes `qcborvalue_json` when batched WASM tests are enabled.
  - `TARGET Qt::Gui` enables `qdatastream` and `qdatastream_core_pixmap`.
  - `TARGET Qt::Network AND NOT WASM` enables `qtextstream`.
  - `TARGET Qt::Gui AND TARGET Qt::Network AND TARGET Qt::Xml AND NOT INTEGRITY AND NOT QNX AND NOT WASM` enables `qxmlstream`.
- **Dependencies:** Relies on CMake target presence (`Qt::Gui`, `Qt::Network`, `Qt::Xml`) and platform flags (`WASM`, `INTEGRITY`, `QNX`).
- **Integration role:** Acts as the test matrix selector for serialization coverage; broadens or narrows coverage based on Qt module availability and platform constraints.
- **Risks:** Conditional gates can silently reduce test coverage in certain builds; platform-specific exclusions may hide regressions until tested on full desktop configs.
- **Study notes:** Compare enabled subdirs across CI presets (desktop vs WASM/embedded) to understand which serialization paths are actually exercised.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/cborlargedatavalidation.cpp`

- **Purpose:** Provides helper infrastructure and data-row generators for validating CBOR handling of very large byte/string payload sizes and overflow boundaries.
- **Important symbols/configuration:**
  - `LargeIODevice` (`QIODevice` subclass) simulates huge non-sequentially-addressable data using a small header + zero-filled body.
  - `LargeIODevice::readData()` enforces bounds by `realSize - pos()`, seeds zeros, overlays initial CBOR header bytes from `start`.
  - `addValidationLargeData(minInvalid, maxInvalid)` generates malformed/oversized definite and chunked byte/string CBOR cases; selects `CborErrorDataTooLarge` vs `CborErrorUnexpectedEOF` based on overflow math.
  - `addValidationHugeDevice(byteArrayInvalid, stringInvalid)` adds `QTest` rows using synthetic huge devices and expected parser/validation errors.
  - Uses CBOR major-type manipulation via initial-byte OR (`| 0x20`) and explicit `0x5f/0x7f ... 0xff` chunked encodings.
- **Dependencies:** `QTest`, `QtEndian` (`qToBigEndian`), `QIODevice`, `QSharedPointer`, `QCborStreamReader::Type`, and libcbor error enums (`cbor.h`).
- **Integration role:** Feeds parameterized QtTest cases for CBOR reader validation limits without allocating giant buffers, enabling boundary testing on normal hardware.
- **Risks:** Off-by-one/size-limit assumptions are architecture-sensitive (`qsizetype`, `qint64`, 32/64-bit markers `0x5a/0x5b`); expected error differences between byte arrays and strings are subtle and can regress if reader internals change.
- **Study notes:** Track how `expectedError` vs `expectedValidationError` differ for string vs bytearray rows; this encodes intended two-stage behavior (read path vs validation path).

