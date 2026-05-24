# Research: sources/desktop/qtbase/tests/auto/corelib/io/qurl/tst_qurl_mac.mm

Source group: `group-015239-35aad34fbbfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurl/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qurl`.
- **Integration role:** Keeps test build artifacts out of version control for this test directory.
- **Risks:** None beyond standard risk of stale local binaries masking rebuild issues.
- **Study notes:** Confirms target name used by CMake (`tst_qurl`).

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurl/CMakeLists.txt`
- **Purpose:** Declares and configures the `tst_qurl` Qt autotest target.
- **Important symbols/configuration:**  
  - `qt_internal_add_test(tst_qurl ...)` with source `tst_qurl.cpp`.  
  - Links `Qt::Concurrent` and `Qt::TestPrivate`.  
  - Apple-only extension adds `tst_qurl_mac.mm` and links `Qt::CorePrivate`.
- **Dependencies:** Qt test infrastructure, Qt Concurrent, private Qt Test/Core APIs, Objective-C++ source on Apple.
- **Integration role:** Connects this folder into Qt’s test build graph and conditionally supports standalone test builds.
- **Risks:** Uses private Qt modules (`Qt::TestPrivate`, `Qt::CorePrivate`) which are less stable than public APIs.
- **Study notes:** Platform branching is minimal and clear; mac-specific behavior is isolated.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurl/idna-test.c`
- **Purpose:** Provides a static corpus of IDNA test vectors (Unicode codepoint arrays + expected ACE/punycode output + expected return codes/flags).
- **Important symbols/configuration:**  
  - `struct idna` fields: input name/codepoints, output ACE string, flags (`allowunassigned`, `usestd3asciirules`), expected `toasciirc` / `tounicoderc`.  
  - Global `idnalist[]` with multilingual cases (Arabic, Chinese, Czech, Hebrew, Hindi, Japanese, Russian, etc.).
- **Dependencies:** Relies on external macros/types/constants (`IDNA_ACE_PREFIX`, `IDNA_SUCCESS`) not defined in this file.
- **Integration role:** Data fixture for IDNA/nameprep validation in URL/IDN-related tests.
- **Risks:**  
  - Hard-coded fixed-size `in[100]` and manually maintained vectors are error-prone.  
  - External macro coupling means compile/use context must provide matching IDNA definitions.
- **Study notes:** Treat as canonical regression corpus; verify where `idnalist` is consumed to understand actual pass/fail behavior.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurl/tst_qurl.cpp`
- **Purpose:** Main comprehensive regression/behavior test suite for `QUrl`.
- **Important symbols/configuration:**  
  - Test class `tst_QUrl` with very broad slot coverage: parsing modes, encoding/decoding, RFC3986 resolution, authority/userinfo/path/query/fragment semantics, IDN/i18n, IPv4/IPv6/IPvFuture/zone-id, local-file handling, platform-specific behavior, threading, serialization, matching/comparison/hash consistency.  
  - Data-driven tests (`*_data`) heavily used via `QTest::newRow`.  
  - Uses `QEXPECT_FAIL` in one normalization case (documented non-implementation).  
  - Threading test uses `QtConcurrent::run`, `QThreadPool`, futures, and event loop synchronization.  
  - Entry point via `QTEST_MAIN(tst_QUrl)`.
- **Dependencies:**  
  - Public Qt modules: `QtCore`, `QtTest`, `QtConcurrent`.  
  - Private Qt test internals (`qcomparisontesthelper_p.h`, `qemulationdetector_p.h`).  
  - Optional mac hooks (`tst_QUrl_mactypes*` externs).
- **Integration role:** Acts as the central behavioral contract for `QUrl`; catches regressions across parsing, normalization, encoding, and platform interactions.
- **Risks:**  
  - Very large and legacy-heavy; intent can be obscured by historical compatibility cases.  
  - Cross-platform conditionals and tolerant-vs-strict mode expectations are fragile during parser changes.  
  - Concurrency test already notes emulator-specific flakiness (QEMU/Arm-on-x86 skip).
- **Study notes:**  
  - Best entry points: `strictParser_data`, `setComponents_data`, `resolving_data`, `componentEncodings_data`.  
  - Distinguish clearly between `PrettyDecoded`, `FullyDecoded`, `FullyEncoded`, and tolerant/strict/decoded parsing modes; many assertions hinge on these nuances.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurl/tst_qurl_mac.mm`
- **Purpose:** Apple-specific conversion/round-trip tests between `QUrl` and CFURL/NSURL.
- **Important symbols/configuration:**  
  - `tst_QUrl_mactypes_data()` defines expected Qt/CF/NS string outcomes, including deliberate divergence for `[]` handling.  
  - `tst_QUrl_mactypes()` validates `toCFURL`, `toNSURL`, `fromCFURL`, `fromNSURL`, plus equality/emptiness semantics.
- **Dependencies:** Objective-C++ runtime, CoreFoundation, Foundation, Qt mac private bridge (`qcore_mac_p.h`).
- **Integration role:** Verifies interoperability correctness with Apple URL APIs and ensures Qt-side roundtripping behavior.
- **Risks:**  
  - Behavior differences between Qt and Apple URL encoders can cause subtle expectation drift.  
  - Depends on private Qt mac bridging internals.
- **Study notes:** The `gen-delims` case is key for understanding intentional Qt vs CF/NS encoding differences.

