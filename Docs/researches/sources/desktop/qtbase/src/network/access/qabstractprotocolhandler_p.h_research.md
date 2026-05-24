# Research: sources/desktop/qtbase/src/network/access/qabstractprotocolhandler_p.h

Source group: `group-014445-194e56084822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/network/access/qabstractnetworkcache.cpp`
- **Purpose**: Implements `QNetworkCacheMetaData` value semantics/serialization and base `QAbstractNetworkCache` ctor/dtor; defines cache metadata persistence contract for Qt Network cache backends.
- **Important symbols/config**:
  - `QNetworkCacheMetaDataPrivate` (`QSharedData`) with `url`, `lastModified`, `expirationDate`, `headers`, `attributes`, `saveToDisk`.
  - `metadata_shared_invalid` (`Q_GLOBAL_STATIC`) used by `isValid()` baseline comparison.
  - Stream operators `operator<<` / `operator>>` for metadata and `AttributesMap`.
- **Dependencies**:
  - `QHttpHeaders` and `QHttpHeadersHelper::compareStrict`.
  - `QNetworkHeadersPrivate` raw/header conversion.
  - `QDataStream`, `QNetworkRequest::Attribute`, `QVariant`.
- **Integration role**:
  - Serialization format consumed by disk cache (explicit note to bump cache version in `qnetworkdiskcache.cpp` if layout changes).
  - `QAbstractNetworkCache` defines polymorphic API used by `QNetworkAccessManager`.
- **Risks**:
  - Serialization format drift can silently break cache compatibility.
  - `isValid()` depends on equality to default singleton; future added fields must be included in `operator==`.
  - URL sanitization strips password/fragment; callers relying on full URL identity may be surprised.
- **Study notes**:
  - Header migration path exists (`rawHeaders` + `headers()` since 6.8); review callers for mixed API use.
  - Attribute streaming restores old stream status carefully; good pattern for robust deserialization.

### FILE: `sources/desktop/qtbase/src/network/access/qabstractnetworkcache.h`
- **Purpose**: Public API declaration for cache metadata (`QNetworkCacheMetaData`) and abstract cache interface (`QAbstractNetworkCache`).
- **Important symbols/config**:
  - `QNetworkCacheMetaData::{RawHeader, RawHeaderList, AttributesMap}`.
  - `QAbstractNetworkCache` pure virtuals: `metaData`, `updateMetaData`, `data`, `remove`, `cacheSize`, `prepare`, `insert`, `clear`.
- **Dependencies**:
  - QtCore (`QObject`, `QSharedDataPointer`) and QtNetwork (`QNetworkRequest`, `QHttpHeaders`).
- **Integration role**:
  - Extension point for custom cache engines; `QNetworkDiskCache` is the canonical implementation.
- **Risks**:
  - `Q_DECLARE_SHARED` + implicit sharing means shallow copies; mutation semantics must be understood by API users.
- **Study notes**:
  - Move assignment is implemented via `swap`, matching cheap shared-data behavior.

### FILE: `sources/desktop/qtbase/src/network/access/qabstractnetworkcache_p.h`
- **Purpose**: Private d-pointer header for `QAbstractNetworkCache`.
- **Important symbols/config**: `QAbstractNetworkCachePrivate : QObjectPrivate` (currently empty).
- **Dependencies**: Qt private headers (`qtnetworkglobal_p.h`, `qobject_p.h`).
- **Integration role**: ABI/private extension slot for internal evolution without public API changes.
- **Risks**: Private header; no source compatibility guarantee.
- **Study notes**: Minimal now, but indicates architectural commitment to d-pointer pattern.

### FILE: `sources/desktop/qtbase/src/network/access/qabstractprotocolhandler.cpp`
- **Purpose**: Base ctor/dtor and `setReply` for internal protocol handlers.
- **Important symbols/config**:
  - `QAbstractProtocolHandler(QHttpNetworkConnectionChannel *channel)` wires `m_socket`, `m_connection`, asserts non-null.
- **Dependencies**: Internal HTTP connection/channel types.
- **Integration role**: Shared base used by concrete protocol handlers (HTTP/1/2 paths).
- **Risks**: Raw pointer ownership is external; lifetime coupling to channel/socket/connection is strict.
- **Study notes**: Constructor invariants via `Q_ASSERT` are critical for all derived handlers.

### FILE: `sources/desktop/qtbase/src/network/access/qabstractprotocolhandler_p.h`
- **Purpose**: Private abstract interface for protocol-specific request/reply handling.
- **Important symbols/config**:
  - Pure virtuals: `_q_receiveReply`, `_q_readyRead`, `sendRequest`.
  - Optional `tryRemoveReply` hook (default no-op/false).
- **Dependencies**: Internal HTTP connection/reply/channel classes.
- **Integration role**: Defines contract implemented by concrete handlers.
- **Risks**: No API stability; misuse of `tryRemoveReply` contract can cause dangling reply references.
- **Study notes**: `QT_REQUIRE_CONFIG(http)` gates compilation to HTTP-enabled builds.

### FILE: `sources/desktop/qtbase/src/network/access/qbytedatabuffer_p.h`
- **Purpose**: Internal segmented byte buffer optimized to avoid repeated realloc/memcpy (ring-buffer-like over `QList<QByteArray>`).
- **Important symbols/config**:
  - Core state: `buffers`, `bufferCompleteSize`, `firstPos`.
  - Key APIs: `append/prepend`, `read`, `readPointer/advanceReadPointer`, `canReadLine`, `sizeNextBlock`.
  - 32-bit guard in `read(qint64)` to avoid `qsizetype` truncation (`qBadAlloc` path).
- **Dependencies**: Qt containers/byte arrays; used heavily by parsers/decoders.
- **Integration role**: Shared buffering primitive in network data-paths (e.g., decompression, protocol frame handling).
- **Risks**:
  - Subtle invariants around `firstPos` and `bufferCompleteSize`; bugs can desync logical/physical sizes.
  - `read(char*, qint64)` assumes enough internal consistency; misuse in callers can propagate corruption.
- **Study notes**:
  - `readPointer + advanceReadPointer` supports zero-copy-ish consumption and is preferred for hot paths.

### FILE: `sources/desktop/qtbase/src/network/access/qdecompresshelper.cpp`
- **Purpose**: Implements multi-codec HTTP content decompression (`gzip/deflate`, optional `brotli`, optional `zstd`) plus safety/size tracking.
- **Important symbols/config**:
  - Encoding map (`acceptedEncoding`, `isSupportedEncoding`, `setEncoding`).
  - Streaming APIs: `feed(...)`, `read(...)`, per-codec readers `readZLib/readBrotli/readZstandard`.
  - Archive-bomb checks via `setDecompressedSafetyCheckThreshold`, `isPotentialArchiveBomb`.
  - Optional double-pass counting mode (`setCountingBytesEnabled`, `countHelper`).
- **Dependencies**:
  - `zlib` always; optional `brotli`/`zstd` via `QT_CONFIG`.
  - `QByteDataBuffer` for compressed/decompressed staging.
- **Integration role**: Core response decoding helper under Qt HTTP stack.
- **Risks**:
  - Complex state machine across codec-specific APIs and internal buffering.
  - Count mode can significantly increase CPU (intentional tradeoff).
  - Safety threshold/ratio logic must stay synchronized with public docs.
  - Error path calls `clear()` and resets validity; callers must handle transition to invalid.
- **Study notes**:
  - Zlib path handles raw-deflate fallback and concatenated streams.
  - Brotli/zstd keep decoder-internal leftovers (`decoderHasData`) to support chunked reads correctly.

### FILE: `sources/desktop/qtbase/src/network/access/qdecompresshelper_p.h`
- **Purpose**: Private class declaration for `QDecompressHelper`.
- **Important symbols/config**:
  - `ContentEncoding` enum (`None`, `Deflate`, `GZip`, `Brotli`, `Zstandard`).
  - Safety defaults: threshold `10 MiB`, buffer cap `MaxDecompressedDataBufferSize = 10 MiB`.
- **Dependencies**: `QByteDataBuffer`, optional codec config flags.
- **Integration role**: Internal decompression API boundary used by network reply pipeline.
- **Risks**: Raw `void *decoderPointer` with codec-conditional interpretation requires strict lifecycle discipline.
- **Study notes**: Clear separation between public-ish exported methods and private internal helpers.

### FILE: `sources/desktop/qtbase/src/network/access/qformdatabuilder.cpp`
- **Purpose**: Implements `QFormDataBuilder`/`QFormDataPartBuilder` convenience API to construct `QHttpMultiPart` form-data payloads.
- **Important symbols/config**:
  - Per-part state in `QFormDataPartBuilderPrivate`: name, MIME type, filename, headers, body (`variant<QIODevice*, QByteArray>`).
  - Filename encoding options (`PreferLatin1EncodedFilename`, `UseRfc7578PercentEncodedFilename`, `OmitRfc8187EncodedFilename`).
  - `build()` assembles `Content-Disposition` + optional `filename*` RFC 8187 parameter.
- **Dependencies**:
  - `QHttpPart`, `QHttpMultiPart`, `QHttpHeaders`.
  - Optional `QMimeDatabase` auto-detection.
- **Integration role**: Higher-level ergonomic layer over existing multipart classes.
- **Risks**:
  - Builder part handles are shallow/shared and tied to parent builder lifetime (explicitly documented).
  - `QIODevice*` body ownership stays with caller; invalid lifetimes can break uploads.
  - Header override behavior: `content-type`/`content-disposition` from user headers are replaced.
- **Study notes**:
  - Escaping logic for `"` and `\` is explicit; RFC tradeoffs are intentionally configurable.

### FILE: `sources/desktop/qtbase/src/network/access/qformdatabuilder.h`
- **Purpose**: Public declarations for form-data builder APIs (Qt 6.8+).
- **Important symbols/config**:
  - `QFormDataBuilder::Option` flags and `StrictRfc7578` composite.
  - `QFormDataPartBuilder` fluent setters (`setBody`, `setBodyDevice`, `setHeaders`).
- **Dependencies**: Qt Network multipart/header classes; Qt core string/device types.
- **Integration role**: Public interface for constructing multipart/form-data request bodies.
- **Risks**:
  - Default-constructed `QFormDataPartBuilder` is possible; meaningful use requires association with a builder.
- **Study notes**: API uses move-friendly patterns and no deep copy builder semantics.

### FILE: `sources/desktop/qtbase/src/network/access/qhsts.cpp`
- **Purpose**: Implements HSTS cache and Strict-Transport-Security header parser.
- **Important symbols/config**:
  - `QHstsCache`: `updateFromHeaders`, `updateFromPolicies`, `isKnownHost`, `policies`, optional store sync.
  - Domain validation rejects IPv4/IPv6 literals per RFC6797.
  - `QHstsHeaderParser`: tokenization/parsing of directives (`max-age`, `includeSubDomains`), unknown directives ignored.
- **Dependencies**:
  - `QHttpHeaders`, `QHstsPolicy`, optional `QHstsStore`.
  - `QIPAddressUtils` for IP-literal detection.
- **Integration role**: Security policy enforcement/cache layer used by `QNetworkAccessManager` HSTS mode.
- **Risks**:
  - Parser strictness: invalid grammar causes full header ignore (spec-compliant but interoperability-sensitive).
  - Mutable cleanup of expired entries inside `isKnownHost` can have side effects during lookups.
  - TODO noted: IPvFuture host handling not implemented.
- **Study notes**:
  - Superdomain matching logic is implemented by iterative label chopping.
  - If multiple STS headers exist, first syntactically valid with `max-age` wins.

### FILE: `sources/desktop/qtbase/src/network/access/qhsts_p.h`
- **Purpose**: Private declarations for HSTS cache/parser internals.
- **Important symbols/config**:
  - `QHstsCache::HostName` dual representation (`QString name` for storage, `QStringView fragment` for transient lookup).
  - Backing store: `std::map<HostName, QHstsPolicy> knownHosts`.
- **Dependencies**: Qt core/network types; optional settings store type.
- **Integration role**: Internal state/algorithm definitions for HSTS subsystem.
- **Risks**:
  - `HostName` ordering logic is subtle; correctness depends on fragment/name lifetime assumptions.
- **Study notes**: `Q_AUTOTEST_EXPORT` indicates test visibility for internal components.

### FILE: `sources/desktop/qtbase/src/network/access/qhstspolicy.cpp`
- **Purpose**: Implements public `QHstsPolicy` value object.
- **Important symbols/config**:
  - Shared-data private stores `QUrl`, expiry, include-subdomains flag.
  - `isExpired()` compares against `QDateTime::currentDateTimeUtc()`.
- **Dependencies**: `QUrl`, `QDateTime`, implicit-sharing infrastructure.
- **Integration role**: User-visible policy unit passed into/out of HSTS APIs and store/cache internals.
- **Risks**:
  - Host comparison/equality uses `url.host()` normalization behavior; parsing mode matters.
- **Study notes**: Copy constructor deep-copies private data object, assignment uses shared pointer semantics.

### FILE: `sources/desktop/qtbase/src/network/access/qhstspolicy.h`
- **Purpose**: Public API declaration for HSTS policy.
- **Important symbols/config**:
  - `PolicyFlag::IncludeSubDomains`, `PolicyFlags`.
  - Host/expiry/subdomain setters/getters, `isExpired`, equality operators.
- **Dependencies**: Qt core URL/shared-data/flags.
- **Integration role**: Public configuration and inspection type for strict transport security policies.
- **Risks**: Expiry interpretation is UTC-based; callers must avoid local-time assumptions.
- **Study notes**: `Q_DECLARE_SHARED` supports cheap copies.

### FILE: `sources/desktop/qtbase/src/network/access/qhstsstore.cpp`
- **Purpose**: Persists HSTS policies in `QSettings` INI store.
- **Important symbols/config**:
  - Key encoding: host UTF-8 hex (`host_name_to_settings_key`).
  - Group path: `StrictTransportSecurity/Policies`.
  - Serialization payload: `expiry(ms since epoch)` + `includesSubDomains` via `QDataStream`.
  - Default file location: `<CacheLocation>/hstsstore`.
- **Dependencies**: `QSettings`, `QStandardPaths`, `QDataStream`, `QDir`.
- **Integration role**: Disk backing for `QHstsCache` (when settings feature enabled).
- **Risks**:
  - Corrupt entries are removed only if writable.
  - Policy host is not stored in payload, only in key; key conversion correctness is critical.
- **Study notes**:
  - Observed-policy batching minimizes writes; `synchronize()` applies eviction for expired/unserializable entries.

### FILE: `sources/desktop/qtbase/src/network/access/qhstsstore_p.h`
- **Purpose**: Private declaration of persistent HSTS store.
- **Important symbols/config**:
  - `QT_REQUIRE_CONFIG(settings)` hard-gates availability.
  - APIs: `readPolicies`, `addToObserved`, `synchronize`, `isWritable`.
- **Dependencies**: Qt settings/list.
- **Integration role**: Internal persistence service consumed by `QHstsCache`.
- **Risks**: Caller must manage synchronization cadence; destructor calls `synchronize()` for final flush.
- **Study notes**: Copy/move disabled for stateful store object.

### FILE: `sources/desktop/qtbase/src/network/access/qhttp1configuration.cpp`
- **Purpose**: Implements compact public HTTP/1 tuning object.
- **Important symbols/config**:
  - Small-object storage (`ShortData`) currently only `numConnectionsPerHost` (default 6).
  - `setNumberOfConnectionsPerHost` saturates to `[1,255]` with no-op for `<=0`.
- **Dependencies**: Qt numeric saturation helper, hash support.
- **Integration role**: Request/manager-level knob for per-host HTTP/1 connection parallelism.
- **Risks**:
  - Changes to short-data size break static ABI assumption (`static_assert`).
- **Study notes**: Equality/hash currently cover only `numConnectionsPerHost`.

### FILE: `sources/desktop/qtbase/src/network/access/qhttp1configuration.h`
- **Purpose**: Public declaration of `QHttp1Configuration`.
- **Important symbols/config**:
  - Value type with move/copy/swap; friend `qHash`, equality operators.
  - Opaque union allows future d-pointer transition.
- **Dependencies**: Qt class helper macros/types.
- **Integration role**: API surface for HTTP/1 per-request/per-host behavior controls.
- **Risks**: Internal union usage means careless extension can break ABI/layout.
- **Study notes**: Requires HTTP feature (`QT_REQUIRE_CONFIG(http)`).

### FILE: `sources/desktop/qtbase/src/network/access/qhttp2configuration.cpp`
- **Purpose**: Implements public HTTP/2 configuration object.
- **Important symbols/config**:
  - Configurable: server push, HPACK Huffman flag, session/stream receive windows, max frame size, max concurrent streams.
  - Validation enforces RFC bounds (window <= 2^31-1, frame size range).
- **Dependencies**: Internal HTTP/2 constants (`http2protocol_p.h`) and HPACK facilities.
- **Integration role**: Inputs to connection setup (`QHttp2Connection::setH2Configuration`).
- **Risks**:
  - Equality check omits `maxFrameSize` in `isEqual()` (possible inconsistency vs expected “same parameters” semantics).
  - Docs mention default stream window as `214748364` in one comment, likely typo vs expected 2147483647/65535 context.
- **Study notes**:
  - `huffmanCompressionEnabled` currently marked as “noop” in private comment for some paths.

### FILE: `sources/desktop/qtbase/src/network/access/qhttp2configuration.h`
- **Purpose**: Public declaration for HTTP/2 tuning parameters.
- **Important symbols/config**: setters/getters for push, Huffman, windows, frame size, concurrent streams; equality via private `isEqual`.
- **Dependencies**: Qt shared-data pointer.
- **Integration role**: Configuration API attached to `QNetworkRequest`/manager.
- **Risks**: Any mismatch between declared knobs and actual usage in connection code can confuse callers.
- **Study notes**: Reentrant value type with implicit sharing.

### FILE: `sources/desktop/qtbase/src/network/access/qhttp2connection.cpp`
- **Purpose**: Core HTTP/2 protocol engine implementing stream lifecycle, frame I/O, flow control, HPACK handling, errors, PING/GOAWAY, graceful shutdown.
- **Important symbols/config**:
  - `QHttp2Stream`: per-stream state machine, DATA/HEADERS/RST/WINDOW_UPDATE handling, upload/download buffering.
  - `QHttp2Connection`: frame dispatch loop (`handleReadyRead`), SETTINGS negotiation, stream creation limits, GOAWAY logic, server/client preface handling.
  - Uses `QHttp2Configuration` for initial limits; tracks peer-advertised limits.
- **Dependencies**:
  - Internal HTTP/2 framing/stream/HPACK modules.
  - `QNonContiguousByteDevice` for upload streaming.
  - Qt event/metaobject for async resume and queued window updates.
- **Integration role**: Low-level transport/session layer under Qt Network HTTP/2 client/server flows.
- **Risks**:
  - Large, stateful, security-critical parser/serializer with many RFC edge conditions.
  - Potential correctness bug surface in graceful shutdown races, continuation/header assembly, window updates, reset-stream handling.
  - Connection/stream error classification must stay spec-aligned; wrong scope (stream vs connection) can break interoperability.
  - Memory/CPU pressure risks from continued headers assembly and buffering paths.
- **Study notes**:
  - Strong inline RFC 9113 checks provide audit trail.
  - `streamWasResetLocally` ring-buffer (last 100 ids) intentionally tolerates in-flight peer frames post-reset.
  - GOAWAY handling distinguishes graceful (`NO_ERROR`) from error shutdown semantics.

### FILE: `sources/desktop/qtbase/src/network/access/qhttp2connection_p.h`
- **Purpose**: Private declarations for HTTP/2 stream/connection engine and helper `QH2Expected`.
- **Important symbols/config**:
  - `QH2Expected<T,Err>` variant-based result type.
  - `QHttp2Stream::State` enum and stream API/signals.
  - `QHttp2Connection::CreateStreamError`, `PingState`, internal members for flow-control windows, stream tables, graceful shutdown state.
- **Dependencies**: HTTP/2 private protocol/frame/HPACK headers, Qt core containers/signals.
- **Integration role**: Defines internal contract used by HTTP/2 implementation and tests (`friend tst_QHttp2Connection`).
- **Risks**:
  - Dense internal mutable state; invariants must be preserved across async events.
  - `QPointer`-based stream table requires careful null/deletion handling to avoid use-after-free logic errors.
- **Study notes**:
  - Header documents several invariants (stream ID parity, window defaults, pending table size update ordering) worth using as review checklist.

