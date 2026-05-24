# Research: sources/desktop/qtbase/src/plugins/tls/CMakeLists.txt

Source group: `group-014664-49db0109f848`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/tls/CMakeLists.txt`

### Purpose
Top-level build orchestration for Qt TLS backend plugins in `qtbase`. It conditionally includes backend subdirectories based on enabled Qt features.

### Important Symbols / Configuration
- `QT_FEATURE_securetransport` + `QT_FEATURE_ssl` → include `securetransport/`
- `(QT_FEATURE_openssl OR QT_FEATURE_openssl_linked)` + `QT_FEATURE_ssl` → include `openssl/`
- `QT_FEATURE_schannel` + `QT_FEATURE_ssl` → include `schannel/`
- Unconditional: `add_subdirectory(certonly)`

### Dependencies
- Relies on Qt feature flags already computed by the broader Qt configure/CMake feature system.
- Depends on backend-specific CMake logic in sibling directories:
  - `securetransport` (Apple platform TLS)
  - `openssl`
  - `schannel` (Windows TLS)
  - `certonly` (always present plugin path)

### Integration Role
Acts as the dispatch point deciding which TLS plugin implementations are part of the build. It ties platform/crypto feature detection to concrete plugin compilation units.

### Risks / Observations
- If `QT_FEATURE_ssl` is off, all major TLS backends are skipped, but `certonly` is still added; behavior then depends on what `certonly` provides.
- Backend inclusion is purely feature-flag driven; mis-set features could silently exclude expected TLS support.
- `openssl` condition allows either dynamic (`QT_FEATURE_openssl`) or linked (`QT_FEATURE_openssl_linked`) OpenSSL mode.

### Study Notes
- Next step: inspect each backend subdir `CMakeLists.txt` to map exact plugin targets and linkage behavior.
- Verify where `QT_FEATURE_*` flags are defined to understand platform defaults and override paths.

