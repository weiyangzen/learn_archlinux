# Research: sources/desktop/qtbase/src/corelib/io/qwindowspipereader_p.h

Source group: `group-014209-d6af68d9a91c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurl.cpp`
- **Purpose:** Core implementation of `QUrl`: parsing, normalization, component setters/getters, reconstruction (`toString`/`toEncoded`), resolution, local-file conversion, and user-input heuristics.
- **Important symbols/configuration:** `QUrlPrivate` (`Section`, `Flags`, `ErrorCode`), recoding action tables (`userNameInIsolation`, `...InAuthority`, `pathInUrl`, etc.), `parse()`, `setAuthority()/setHost()/setScheme()`, `validateComponent()`, `validityError()`, `resolved()`, `fromLocalFile()`, `fromUserInput()`.
- **Dependencies:** `qurl_p.h` helpers (`qt_urlRecode`, `qt_encodeFromUser`, `qt_ACE_do`), `QIPAddressUtils` (IPv4/IPv6 parsing), `QDirPrivate` path normalization, `QUrlQuery`.
- **Integration role:** Defines observable `QUrl` behavior across strict/tolerant/decoded modes; controls how all Qt networking/file APIs interpret URL components and IDN hostnames.
- **Risks:** Very high parser surface; tolerant recovery can rewrite malformed input (`%` handling), `FullyDecoded` can lose information, delimiter encoding rules are context-sensitive, platform-specific `file://` behavior (notably Windows/WebDAV), and multiple validity paths (parse-time vs post-construction checks).
- **Study notes:** Track internal invariant “stored as PrettyDecoded”; understand `sectionIsPresent` semantics (host/path/query null vs empty distinctions); map each public setter to its parsing mode assumptions.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurl.h`
- **Purpose:** Public `QUrl` API contract and flags/types for parsing and formatting.
- **Important symbols/configuration:** `ParsingMode`, `UrlFormattingOption`, `ComponentFormattingOption`, combined `FormattingOptions` via `QUrlTwoFlags`, `UserInputResolutionOption`, `AceProcessingOption`; comparison/hash hooks.
- **Dependencies:** QtCore primitives; optional Darwin bridges (`CFURL`, `NSURL`); forward decls for `QUrlQuery`.
- **Integration role:** Stabilizes source/binary-facing behavior and defaults (notably default modes in setters/getters).
- **Risks:** Bit-level flag composition is nontrivial (`QUrlTwoFlags`); API compatibility macros (`QT_CORE_REMOVED_SINCE`) can hide overloads across Qt versions.
- **Study notes:** Pay attention to default decoding choices (`setUserName/setPassword/setHost/setPath` default `DecodedMode`) versus `setUrl` default `TolerantMode`.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurl_p.h`
- **Purpose:** Private bridge for URL recoding and IDNA internals used by multiple URL source files.
- **Important symbols/configuration:** `qt_urlRecode`, `qt_encodeFromUser`, `qt_ACE_do`, `qt_punycodeEncoder`, `qt_punycodeDecoder`, `AceLeadingDot`, `AceOperation`.
- **Dependencies:** Private Qt headers (`qglobal_p.h`).
- **Integration role:** Central internal contract between `qurl.cpp`, `qurlquery.cpp`, and `qurlidna.cpp`.
- **Risks:** Private header, no API/ABI stability guarantees; misuse can desynchronize encoding assumptions across modules.
- **Study notes:** Treat as implementation glue; behavior details live in `qurlrecode.cpp`/`qurlidna.cpp`.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurlidna.cpp`
- **Purpose:** IDNA/ACE handling, including punycode encode/decode, UTS #46 mapping, label/domain validation, and IDN whitelist policy.
- **Important symbols/configuration:** punycode constants (`base`, `tmin`, `tmax`, ...), `qt_punycodeEncoder/Decoder`, `DomainValidityChecker` (ContextJ + Bidi checks), `mapDomainName()`, `checkAsciiDomainName()`, `convertToAscii()/convertToUnicode()`, `qt_ACE_do()`, default `idn_whitelist`, `setIdnWhitelist()`.
- **Dependencies:** Unicode tables/status (`QUnicodeTables`), string iterators, overflow-safe numeric helpers.
- **Integration role:** Security-critical hostname normalization/validation path invoked by `QUrl` host processing and public `toAce/fromAce`.
- **Risks:** Homograph/security policy sensitivity; whitelist override is global mutable state; bidi/context rules are subtle and easy to regress.
- **Study notes:** Follow end-to-end flow in `qt_ACE_do`: map -> normalize -> validate Unicode -> ACE conversion -> ASCII label validation -> optional Unicode display conversion.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurlquery.cpp`
- **Purpose:** Implementation of `QUrlQuery` key/value query parsing, storage, mutation, and reconstruction.
- **Important symbols/configuration:** `QUrlQueryPrivate` (`itemList`, delimiters), tolerant recoding (`recodeFromUser`), output recoding (`recodeToUser`), `setQuery()` parser with null-vs-empty value semantics, `queryItems`/`queryItemValue`/`removeAllQueryItems`.
- **Dependencies:** `qurl_p.h` recoder; Qt shared data and hashing utilities.
- **Integration role:** Structured query manipulation companion to `QUrl::setQuery(const QUrlQuery&)` and `QUrl::query()`.
- **Risks:** Always tolerant input recovery can mask malformed encodings; no decoded-input mode equivalent; custom delimiters may break expectations if non-RFC-safe chars are used.
- **Study notes:** Internal map stores “PrettyDecoded-like” form; behavior preserves insertion order and duplicate keys.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurlquery.h`
- **Purpose:** Public API for query-string key/value operations and delimiter customization.
- **Important symbols/configuration:** constructors from `QUrl`/string/init-list, `setQueryDelimiters`, `setQueryItems`, lookup/removal APIs, default delimiter constants (`=` and `&`), equality/hash integration.
- **Dependencies:** `QUrl`, shared-data infra.
- **Integration role:** Safe façade over `QUrl` query manipulation without manual string slicing.
- **Risks:** API expects percent-encoded input by contract; callers may incorrectly pass raw user text.
- **Study notes:** Null/empty distinctions matter in values; duplicate keys are first-match for `queryItemValue`.

## FILE: `sources/desktop/qtbase/src/corelib/io/qurlrecode.cpp`
- **Purpose:** Low-level percent-encoding recoder/decoder used by URL and query components.
- **Important symbols/configuration:** `defaultActionTable`, `reservedMask`, `qt_urlRecode()`, `qt_encodeFromUser()`, `decode()`, UTF-8 helpers (`encodedUtf8ToUtf16`, `unicodeToEncodedUtf8`), SIMD-assisted scanning (`simdCheckNonEncoded`).
- **Dependencies:** private string conversion utilities and SIMD abstractions.
- **Integration role:** Canonical transformation engine for component formatting modes (`EncodeUnicode`, `DecodeReserved`, `FullyDecoded`, etc.).
- **Risks:** Security-critical parsing path with dense pointer/SIMD logic; malformed `%` retry policy rewrites input; `FullyDecoded` mode has explicit caveats.
- **Study notes:** Understand the action-table model first; most higher-level behavior in `QUrl`/`QUrlQuery` is table selection plus this engine.

## FILE: `sources/desktop/qtbase/src/corelib/io/qwindowspipereader.cpp`
- **Purpose:** Windows-only internal async pipe reader using overlapped I/O + threadpool wait, with Qt-signal delivery on main thread.
- **Important symbols/configuration:** state machine (`Stopped/Running/Draining`), `startAsyncReadLocked()`, `cancelAsyncRead()`, `waitCallback()`, `readCompleted()`, `consumePendingAndEmit()`, `checkPipeState()`, buffer/flow-control fields (`readBufferMaxSize`, `pendingReadBytes`, `actualReadBufferSize`).
- **Dependencies:** Win32 APIs (`ReadFile`, `CancelIoEx`, `PeekNamedPipe`, threadpool wait APIs), Qt event loop (`QEvent::WinEventAct`), `QRingBuffer`.
- **Integration role:** Backend utility for Qt I/O classes on Windows that need nonblocking pipe reads and signal-based readiness.
- **Risks:** Concurrency/cancellation races (callback vs stop), careful lock/event ordering required to avoid deadlocks, signal emission with object-lifetime hazards handled via `QPointer`.
- **Study notes:** Read cancellation/notification path end-to-end (`cancelAsyncRead` -> callback -> `consumePendingAndEmit`) to understand safety guarantees.

## FILE: `sources/desktop/qtbase/src/corelib/io/qwindowspipereader_p.h`
- **Purpose:** Private class declaration for `QWindowsPipeReader`.
- **Important symbols/configuration:** public operational API (`setHandle`, `startAsyncRead`, `stop` variants, `read/readLine/skip`, `checkForReadyRead`), signals (`winError`, `readyRead`, `pipeClosed`), internal state fields.
- **Dependencies:** `QObject`, `QMutex`, `QRingBuffer`, Win32 types.
- **Integration role:** Internal interface consumed by Windows-specific Qt I/O components.
- **Risks:** Private header instability; misuse of stateful API ordering can trigger subtle runtime behavior.
- **Study notes:** Use alongside `.cpp` for lifecycle expectations (handle setup before start, stop semantics, draining behavior).

