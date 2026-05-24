# Research: sources/desktop/qtbase/tests/auto/network/ssl/CMakeLists.txt

Source group: `group-016385-6057424077c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/CMakeLists.txt`

**Purpose**
- Defines which SSL-related auto-test subdirectories are included in the Qt build for `qtbase/tests/auto/network/ssl`.
- Uses feature-gated `add_subdirectory(...)` blocks so test coverage matches enabled Qt/network security capabilities.

**Important symbols / configuration**
- `QT_FEATURE_ssl`: enables core SSL test targets (`qsslcertificate`, `qsslcipher`, `qsslellipticcurve`, `qsslkeyingmaterial`, `qsslkey`, `qsslerror`).
- `QT_FEATURE_private_tests AND QT_FEATURE_ssl`: enables private/internal SSL tests (`qsslsocket`, on-demand cert variants, `qasn1element`, `qssldiffiehellmanparameters`, `qsslserver`).
- `QT_FEATURE_dtls AND QT_FEATURE_private_tests AND QT_FEATURE_ssl`: enables DTLS tests (`qdtlscookie`, `qdtls`).
- `QT_FEATURE_ocsp AND QT_FEATURE_private_tests AND QT_FEATURE_ssl`: enables OCSP test (`qocsp`).
- `qpassworddigestor` is always added (not gated here).

**Dependencies**
- Direct dependency on Qt feature flags exported into CMake (`QT_FEATURE_*`).
- Structural dependency on all referenced test subdirectories existing and being CMake-configured.
- Implicit dependency on SSL/private/DTLS/OCSP support in the configured Qt build.

**Integration role**
- Acts as the test-suite routing layer for SSL/network security tests within qtbase.
- Prevents incompatible tests from building/running when corresponding features are disabled.
- Organizes progression from public SSL tests to private/internal protocol tests.

**Risks**
- Feature gating can hide regressions when CI/build profiles disable `private_tests`, `dtls`, or `ocsp`.
- Misconfigured feature flags may silently reduce coverage rather than fail loudly.
- Any renamed/removed subdirectory breaks configuration at CMake time.

**Study notes**
- To understand effective coverage, inspect the active Qt configure summary and resolved `QT_FEATURE_*` values for the build.
- For debugging missing tests, check which gate expression excluded the subdirectory.
- `qpassworddigestor` being unconditional is a useful baseline when SSL is disabled.

