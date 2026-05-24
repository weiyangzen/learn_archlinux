# Research: sources/desktop/qtbase/src/network/kernel/qtcontenttypeparser_p.h

Source group: `group-014464-d862c7846e69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [qtcontenttypeparser_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/network/kernel/qtcontenttypeparser_p.h)
- **Purpose:** Internal, permissive parser for HTTP `Content-Type`-like values, extracting `type/subtype` and first `charset` parameter.
- **Important symbols/configuration:** `parse_OWS`, `eat_OWS`, `parse_quoted_string`, `parse_comment`, `eat_CWS`, `parse_token`, `parse_parameter`, `parse_content_type`; uses Postel-style tolerance (accepts extra CWS/comments not strictly in grammar).
- **Dependencies:** `QByteArrayView`, `QLatin1StringView`, `qxp::function_ref`, `std::string`, `Qt::StringLiterals`.
- **Integration role:** Shared internal parser logic for Qt Network internals; returns lightweight views for type/subtype and owned `std::string` for decoded charset.
- **Risks:** Security-sensitive parser (`Qt-Security score: critical`); permissive behavior may accept malformed inputs; no strict quoted-string octet validation; first `charset` wins and parsing stops early; nested comment depth has no explicit cap (though parsing is linear).
- **Study notes:** Invalid parse paths intentionally preserve original tail to detect “no progress”; quoted-pair handling in quoted strings decodes escaped chars via callback; header is private and unstable across Qt versions.

### [qtldurl.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/network/kernel/qtldurl.cpp)
- **Purpose:** Implements effective TLD detection against Mozilla Public Suffix data encoded as DAFSA.
- **Important symbols/configuration:** `QPublicSuffixDatabase`, `lookupDomain`, `loadFile`, `qIsEffectiveTLD`; compile-time gates: `QT_CONFIG(topleveldomain)`, `publicsuffix_qt`, `publicsuffix_system`; PSL flags `PSL_FLAG_EXCEPTION`, `PSL_FLAG_WILDCARD`.
- **Dependencies:** Qt Core I/O/path/logging (`QFile`, `QStandardPaths`, `QLoggingCategory`), embedded `psl_data.cpp` (optional), external C symbol `LookupStringInFixedSet(...)` from bundled libpsl code.
- **Integration role:** Provides `qIsEffectiveTLD(QStringView)` used by higher-level network/domain policy logic; supports system PSL file loading with builtin fallback when enabled.
- **Risks:** Input must already be lower-case (documented precondition); incorrect casing can alter results. Runtime depends on valid DAFSA header/version for system files. If global static is destroyed (`publicsuffix_system` path), function returns `false`.
- **Study notes:** Matching logic is explicit: exception rule negates, exact rule accepts, wildcard checked on parent domain. System loader validates magic header and version byte, prefers mmap, then buffered read fallback.

### [qtldurl_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/network/kernel/qtldurl_p.h)
- **Purpose:** Private declaration wrapper for effective-TLD API.
- **Important symbols/configuration:** `Q_NETWORK_EXPORT bool qIsEffectiveTLD(QStringView)`, inline `QString` overload; `QT_REQUIRE_CONFIG(topleveldomain)`.
- **Dependencies:** `qtnetworkglobal_p.h`, `QString`/`QStringView` helpers.
- **Integration role:** Internal include point for components needing TLD checks without exposing public API surface.
- **Risks:** Private header; ABI/API stability not guaranteed.
- **Study notes:** Thin forwarding layer only; behavior is fully in `qtldurl.cpp`.

### [qtnetworkglobal.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/network/kernel/qtnetworkglobal.h)
- **Purpose:** Public global include hub for QtNetwork module-level macros/config.
- **Important symbols/configuration:** Pulls `qtcoreglobal.h`, generated `qtnetwork-config.h`, and export macros `qtnetworkexports.h`.
- **Dependencies:** QtCore global definitions and QtNetwork generated config/exports headers.
- **Integration role:** Canonical base header for public QtNetwork compilation context.
- **Risks:** Low logic risk; correctness depends on generated config/export headers being in sync.
- **Study notes:** No functions/types defined directly; purely aggregation.

### [qtnetworkglobal_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/network/kernel/qtnetworkglobal_p.h)
- **Purpose:** Private global include for QtNetwork internals.
- **Important symbols/configuration:** Includes public global header plus private core/network config; defines `PlatformSupportsAbstractNamespace` enum constant (`true` on Linux/QNX).
- **Dependencies:** `qtnetworkglobal.h`, `qtcoreglobal_p.h`, `qtnetwork-config_p.h`.
- **Integration role:** Centralizes private feature/config visibility for internal network sources.
- **Risks:** Private/internal contract only; platform-conditional constant can affect socket/address behavior paths.
- **Study notes:** Uses enum constant instead of `constexpr` variable for broad compile compatibility in older internal code paths.

