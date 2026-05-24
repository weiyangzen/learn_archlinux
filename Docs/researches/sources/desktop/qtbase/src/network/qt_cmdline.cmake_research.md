# Research: sources/desktop/qtbase/src/network/qt_cmdline.cmake

Source group: `group-014444-34306a437ad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/network/CMakeLists.txt`

**Purpose**
- Defines the `Network` Qt module build target (`qt_internal_add_module(Network)`), its core sources, compile definitions, include paths, and platform/feature-conditional extensions.

**Important symbols/configuration**
- Core module setup: `PLUGIN_TYPES networkaccess networkinformation tls`, `PUBLIC_LIBRARIES Qt::Core`, `LIBRARIES Qt::CorePrivate`.
- Strict API/Qt-style compile defines: `QT_NO_FOREACH`, `QT_NO_CAST_FROM_ASCII`, `QT_NO_URL_CAST_FROM_STRING`, etc.
- Feature-gated source inclusion via many `qt_internal_extend_target(...)` blocks:
  - Protocol/features: `QT_FEATURE_http`, `QT_FEATURE_ssl`, `QT_FEATURE_dtls`, `QT_FEATURE_ocsp`, `QT_FEATURE_sctp`, `QT_FEATURE_localserver`, `QT_FEATURE_dnslookup`, `QT_FEATURE_networkdiskcache`, `QT_FEATURE_topleveldomain`, `QT_FEATURE_socks5`.
  - Compression/libs: `QT_FEATURE_brotli`, `QT_FEATURE_zstd`, `QT_FEATURE_system_zlib`.
  - Platform slices: `UNIX`, `WIN32`, `APPLE`, `ANDROID`, `WASM`, `QNX`, `SOLARIS`, `UIKIT`, `OHOS`.
- Build behavior tweaks:
  - `NO_UNITY_BUILD_SOURCES` on Win32 for fragile/large translation units.
  - MSVC i386 link base workaround.
  - ELF export workaround for `QNetworkDatagram::destroy` (`EXTRA_ELF_LINKER_SCRIPT_EXPORTS`).

**Dependencies**
- Internal Qt: `Qt::Core`, `Qt::CorePrivate`.
- Optional third-party/system: `WrapBrotli`, `WrapZSTD`, `WrapZLIB`, `WrapResolv`, `WrapOpenSSL`, `GSSAPI`, `PkgConfig::Libproxy`.
- OS libs/frameworks: Win32 networking libs (`ws2_32`, `dnsapi`, etc.), Apple frameworks (`CFNetwork`, `Security`, `Network`, etc.), QNX/Solaris socket libs.

**Integration role**
- This file is the concrete assembly map from configure-time features/platform detection to actual compiled source sets and link targets in `QtNetwork`.
- It consumes feature flags defined upstream (notably in `configure.cmake`) and turns them into binary composition.

**Risks**
- High conditional complexity: easy to regress platform-specific behavior.
- Feature coupling (e.g., `http` + compression + ssl combos) can create silent build/behavior gaps if one probe/flag flips.
- Proxy selection precedence across Apple/libproxy/generic branches is subtle; wrong condition ordering could alter runtime proxy behavior.
- Mixed bundled/system zlib/publicsuffix paths increase packaging/compliance and reproducibility surface.

**Study notes**
- For behavior tracing, start from a feature (e.g., `QT_FEATURE_http`) and follow all related conditional source additions.
- For platform issues, inspect only matching `qt_internal_extend_target` branches first; this file is the primary gatekeeper.

---

## `sources/desktop/qtbase/src/network/configure.cmake`

**Purpose**
- Declares package discovery, compile-time capability tests, and `qt_feature(...)` graph for Qt Network; this is the feature decision engine feeding build composition.

**Important symbols/configuration**
- Package probes: `qt_find_package(...)` for `WrapBrotli`, `Libproxy`, `GSSAPI`, `GLIB2` components, `WrapResolv`.
- Compile tests (`qt_config_compile_test`): `getifaddrs`, `libresolv_auto_refresh`, `ipv6ifname`, `linux_netlink`, `res_setservers`, `sctp`, `dtls`, `ocsp`, `networklistmanager`.
- Feature definitions and macros:
  - Core toggles: `ssl`, `http`, `udpsocket`, `networkproxy`, `networkinterface`, `dnslookup`, `localserver`, `socks5`, `networkdiskcache`.
  - Security/auth: `securetransport`, `schannel`, `gssapi`, `sspi`, `dtls`, `ocsp`.
  - DNS/public suffix: `libresolv`, `res_setservers`, `topleveldomain`, `publicsuffix-qt`, `publicsuffix-system`.
  - Macro emissions: `QT_NO_SSL`, `QT_NO_HTTP`, `QT_NO_SOCKS5`, etc. via `qt_feature_definition`.
- Configure summary section (`qt_configure_add_summary_*`) exposes selected feature outcomes.

**Dependencies**
- External capability and header/library presence directly control feature truth values.
- Platform predicates (`WIN32`, `APPLE`, `LINUX`, `UNIX`, `WASM`, `INTEGRITY`, etc.) heavily shape defaults/autodetect.

**Integration role**
- Produces the authoritative feature flags consumed by `src/network/CMakeLists.txt` to include/exclude files and link dependencies.
- Bridges command-line options (`qt_cmdline.cmake`) and detected environment into final module capabilities.

**Risks**
- False positives/negatives in compile tests can misconfigure features (especially cross-compilation/sysroot scenarios).
- `AUTODETECT` + platform conditions may surprise packagers expecting deterministic defaults.
- Some tests include FIXME notes about library mapping; future refactors may mis-handle linkage assumptions.
- Security surface differs by backend (`openssl`/`schannel`/`securetransport`); incomplete test coverage per backend can leave uneven functionality.

**Study notes**
- When debugging missing APIs/classes, first verify feature outcome here (`QT_FEATURE_*`) before inspecting source.
- Treat this as a dependency graph: option -> probe -> feature -> macro -> target sources.

---

## `sources/desktop/qtbase/src/network/qt_cmdline.cmake`

**Purpose**
- Declares user-facing configure CLI options for Qt Network features.

**Important symbols/configuration**
- Boolean options: `libproxy`, `dtls`, `ocsp`, `sctp`, `securetransport`, `schannel`, `ssl`, `system-proxies`.
- Enum-like option: `publicsuffix` with `system|qt|no|all`.

**Dependencies**
- These options are consumed by `configure.cmake` via `INPUT_*` checks (e.g., `INPUT_ssl`, `INPUT_publicsuffix`) to force/disable/autoselect features.

**Integration role**
- Entry point for packagers/build engineers to override autodetection and shape `QT_FEATURE_*` outcomes.

**Risks**
- Mis-set options can force invalid combinations (e.g., enabling feature intent without required deps), leading to confusing configure failures or partial capability.
- `publicsuffix` multi-mode setting influences data source strategy and may impact behavior/compliance expectations.

**Study notes**
- Read this file together with matching `qt_feature(... ENABLE/DISABLE CONDITION ...)` blocks in `configure.cmake` to understand effective semantics of each flag.

