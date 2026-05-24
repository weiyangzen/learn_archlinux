# Research: sources/desktop/qtbase/tests/auto/network/ssl/shared/qopenssl_symbols.h

Source group: `group-016413-7babede12a82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/network/ssl/shared/qopenssl_symbols.h`

**Purpose**
- Test-only OpenSSL shim for Qt network SSL autotests.
- Provides `q_*` wrappers around selected OpenSSL APIs so tests can call symbols consistently whether OpenSSL is linked at build time (`QT_LINKED_OPENSSL`) or resolved dynamically at runtime.

**Important symbols/configuration**
- Feature gates: `QT_REQUIRE_CONFIG(openssl)`, `QT_CONFIG(library)`, `QT_CONFIG(ocsp)`, `QT_NO_OPENSSL`, platform macros (`Q_OS_WIN`, `Q_OS_UNIX`, `Q_OS_DARWIN`, `Q_OS_ANDROID`, etc.).
- Wrapper declaration/definition macros: `DEFINEFUNC`, `DEFINEFUNC2` ... `DEFINEFUNC9`.
- Runtime diagnostics: logging category `lcOsslSymbols`, unresolved/cannot-resolve warnings.
- Entrypoint: `qt_auto_test_resolve_OpenSSL_symbols()` resolves all required function pointers when dynamic loading is used.
- Platform loaders:
  - Windows: `QSystemLibrary`, versioned names like `libssl-1_1[-arch]` / `libssl-3[-arch]`.
  - Unix-like: `QLibrary`, multiple attempts (canonical soname, unversioned names, directory scan fallback).
- Unix helpers: `libraryPathList()`, `findAllLibs()`, `findAllLibSsl()`, `findAllLibCrypto()`, comparators `NumericallyLess`/`LibGreaterThan`.

**Dependencies**
- Qt Core/Network private and public APIs (`QLibrary`, `QSystemLibrary`, logging, filesystem/path utilities).
- OpenSSL headers: BIO/EVP/X509/ASN1/SSL/etc.; optional OCSP APIs.
- OS facilities: `dl_iterate_phdr` on Linux, CoreFoundation bundle APIs on Darwin.

**Integration role**
- Lives under test shared helpers; isolates OpenSSL symbol handling from individual tests.
- Ensures tests can exercise low-level crypto/TLS object creation/manipulation regardless of static vs dynamic OpenSSL linkage strategy.

**Risks**
- Fragile around OpenSSL ABI/version/name changes (especially dynamic-loading heuristics).
- Broad macro indirection can hide type/signature mismatches until runtime.
- Runtime path scanning may load unexpected library variants in complex environments.
- `q_*` wrappers return fallback values on unresolved symbols; callers must handle failures robustly or tests may fail non-obviously.

**Study notes**
- Read this as “miniature copy” of Qt’s internal OpenSSL resolver reduced for tests.
- Start from `qt_auto_test_resolve_OpenSSL_symbols()` to see exactly which APIs tests depend on.
- Pay attention to compile-time branching first; behavior differs significantly between `QT_LINKED_OPENSSL` and dynamic resolution builds.

---

## `sources/desktop/qtbase/tests/auto/network/ssl/shared/tlshelpers.h`

**Purpose**
- Tiny TLS capability helper for tests: `TlsAux::classImplemented(QSsl::ImplementedClass)`.

**Important symbols/configuration**
- `QT_CONFIG(ssl)` controls whether full SSL backend probing is available.
- If SSL is enabled: checks `QSslSocket::implementedClasses().contains(cl)`.
- If SSL is disabled: only reports `QSsl::ImplementedClass::Certificate` as supported (“cert-only” mode).

**Dependencies**
- Qt Network global config and `QSslSocket` (only when SSL feature is compiled in).
- Minimal Qt Core types/macros.

**Integration role**
- Centralizes “is this SSL class implemented?” logic for test code, avoiding repeated `#if QT_CONFIG(ssl)` conditionals.

**Risks**
- Behavior intentionally diverges between SSL-enabled and cert-only builds; tests using this helper must account for that matrix.
- If Qt’s definition of cert-only support evolves, this fallback may become stale.

**Study notes**
- This is a compatibility shim, not a general runtime capability API.
- Use it to make test expectations conditional on build feature set.

