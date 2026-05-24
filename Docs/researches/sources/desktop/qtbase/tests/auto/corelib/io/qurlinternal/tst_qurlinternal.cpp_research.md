# Research: sources/desktop/qtbase/tests/auto/corelib/io/qurlinternal/tst_qurlinternal.cpp

Source group: `group-015240-c2c95b93e354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurlinternal/CMakeLists.txt`

**Purpose**
Defines and conditionally enables the `tst_qurlinternal` Qt auto-test target for URL internal behavior.

**Important symbols / configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`: allows standalone test build mode.
- `if(NOT QT_FEATURE_private_tests) return()`: hard gate; test only builds when private tests are enabled.
- `qt_internal_add_test(tst_qurlinternal ...)`:
  - Sources: `tst_qurlinternal.cpp`, `utf8data.cpp`
  - Link: `Qt::CorePrivate` (explicitly tests private APIs).

**Dependencies**
- Qt build internals (`Qt6BuildInternals`)
- Qt private Core internals (`Qt::CorePrivate`)
- CMake >= 3.16 in standalone mode

**Integration role**
Connects the test into Qt’s internal test suite; ensures URL/IDNA/percent-decoding internals are exercised in CI where private tests are enabled.

**Risks**
- Depends on private APIs; brittle across internal refactors.
- Silently excluded when `QT_FEATURE_private_tests` is off, reducing coverage in some build profiles.

**Study notes**
- This file is mostly orchestration; behavior depth is in the two `.cpp` files.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurlinternal/tst_qurlinternal.cpp`

**Purpose**
Comprehensive data-driven tests for `QUrl` internals: IDNA/Punycode conversion, STD3 hostname rules, ACE normalization, percent-recode behavior, UTF-8 handling, and TLD-based IDN behavior.

**Important symbols / configuration**
- Private include: `#include "private/qurl_p.h"` for internals like:
  - `qt_punycodeEncoder`, `qt_punycodeDecoder`
  - `qt_urlRecode`
- Test class: `tst_QUrlInternal` with `Q_OBJECT` + `QTEST_APPLESS_MAIN`.
- Internal-only tests behind `#ifdef QT_BUILD_INTERNAL`:
  - `idna_testsuite_data()`, `idna_testsuite()`
- Public-facing behavior tests:
  - `ace_testsuite*`, `std3violations*`, `std3deviations*`
  - `correctEncodedMistakes*`, `encodingRecode*`, `encodingRecodeInvalidUtf8*`
  - `tldRestrictions*`
- Metatypes:
  - `char16array`, `QUrl::FormattingOptions`, `QUrl::ComponentFormattingOptions`

**Dependencies**
- `QtCore/QUrl`, `QTest`
- Private URL internals (`qurl_p.h`)
- External row providers in `utf8data.cpp`:
  - `loadInvalidUtf8Rows()`
  - `loadNonCharactersRows()`

**Integration role**
Acts as regression and conformance safety net for URL canonicalization rules and decoding/encoding transitions used by `QUrl` host parsing and display/encoded forms.

**Risks**
- Heavy coupling to private behavior may force frequent test updates on internal changes.
- Very large table-driven coverage can hide intent; failures may be noisy without targeted naming.
- Potential data quality concerns to verify:
  - `tldRestrictions_data`: `"net"` row appears to set TLD value `"name"` (likely typo).
  - Duplicate row tags like `"utf8-mix-3"` appear multiple times; may reduce clarity or collide depending on QTest handling.
- In `encodingRecodeInvalidUtf8()`, the “security” replacement-character check uses `FullyEncoded`; this may only observe ASCII percent-encoded output and not strongly validate replacement behavior in decoded paths.

**Study notes**
- Good map of expected `QUrl` behavior boundaries:
  - IDNA case folding and Unicode/ACE round-trips
  - STD3 strict rejects vs accepted deviations
  - Percent correction strategy (`qt_urlRecode`) under malformed input
  - Invalid UTF-8 non-decoding and safety posture


## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurlinternal/utf8data.cpp`

**Purpose**
Shared dataset generator for invalid UTF-8 and Unicode non-character rows used by URL recoding tests.

**Important symbols / configuration**
- `loadInvalidUtf8Rows()`: injects malformed UTF-8 cases:
  - bad continuation bytes
  - truncated sequences
  - surrogate encodings
  - out-of-range code points
  - forbidden starters (`0xFE`, `0xFF`)
  - overlong encodings
- `loadNonCharactersRows()`: injects valid-but-special non-characters:
  - `U+FDD0..U+FDEF`
  - `U+xxFFFE/U+xxFFFF` for planes 1..16
  - BMP `U+FFFE/U+FFFF`

**Dependencies**
- `QTest` row APIs
- `QChar`/`QStringView` construction utilities for UCS-4 conversion

**Integration role**
Centralizes tricky byte-level fixtures so `tst_qurlinternal.cpp` can validate URL recoder behavior without duplicating dense malformed UTF-8 setup logic.

**Risks**
- Byte-literal-heavy test vectors are easy to mis-edit.
- Uses legacy octal literals/comments style in places, which is harder to audit quickly.
- Correctness depends on row consumers asserting the right mode semantics (`PrettyDecoded` vs `FullyEncoded`).

**Study notes**
- This file is effectively a corpus of security-relevant parser edge cases.
- Useful reference for anyone auditing UTF-8 validation strictness and non-character handling policy in Qt URL code.

