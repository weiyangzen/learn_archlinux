# Research: sources/desktop/qtbase/tests/auto/network/CMakeLists.txt

Source group: `group-016321-ea2cad89703c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/CMakeLists.txt`

### Purpose
Defines the top-level CMake wiring for Qt `network` auto-tests, with special handling to ensure SSL headers are visible for private tests, then delegates to test subdirectories.

### Important Symbols / Configuration
- `QT_FEATURE_private_tests`: gates all SSL include-path workaround logic.
- `QT_FEATURE_openssl`, `QT_FEATURE_ssl`: require OpenSSL+SSL support before adding include paths.
- `QT_FEATURE_openssl_linked`:
  - `ON`: uses `OpenSSL::SSL` target include dirs.
  - `OFF`: uses `WrapOpenSSLHeaders::WrapOpenSSLHeaders` include dirs.
- `include_directories(...)`: injects interface include paths to avoid missing SSL headers in private tests.
- `add_subdirectory(...)`:
  - active: `access`, `kernel`, `ssl`, `socket`
  - disabled: `selftest` (`TODO: not ported`)

### Dependencies
- CMake targets:
  - `OpenSSL::SSL`
  - `WrapOpenSSLHeaders::WrapOpenSSLHeaders`
- Qt feature flags produced by Qt’s configure/build system (`QT_FEATURE_*`).

### Integration Role
Acts as the aggregation and environment-prep layer for network test modules. It compensates for private-test include propagation limitations before entering specific test suites.

### Risks
- `include_directories` is directory-scoped and can unintentionally affect all child targets.
- If feature-flag combinations are unexpected/misconfigured, SSL headers may still be missing.
- `selftest` not ported implies potential coverage gap for network test infra behavior.

### Study Notes
- Verify where `QT_FEATURE_*` is defined/resolved in the Qt build configuration path.
- Inspect child `CMakeLists.txt` in `access/kernel/ssl/socket` to confirm how they rely on inherited include paths.
- Check whether newer Qt test CMake patterns replace directory-wide include injection with target-local includes.

