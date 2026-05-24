# Research: sources/desktop/qtbase/src/network/access/qhttpnetworkconnection_p.h

Source group: `group-014446-af3f43da7cd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/network/access/qhttp2protocolhandler.cpp`
- **Purpose**: Internal HTTP/2 request/response engine for a single `QHttpNetworkConnectionChannel`; maps Qt request/reply objects onto multiplexed `QHttp2Stream`s.
- **Important symbols/config**
  - `build_headers(...)`: builds pseudo-headers + filtered request headers, enforcing `maxHeaderListSize`.
  - `sendRequest()`: drains channel H2 queue, handles preconnect pseudo-requests, push-promise reuse, stream creation, HEADERS/DATA send.
  - `handleHeadersReceived`, `handleDataReceived`, `finishStream`, `finishStreamWithError`: per-stream lifecycle and signal emission.
  - `handleAuthorization(...)`: stream-local 401/407 handling and credential resend queueing.
  - `streamIDs`, `requestReplyPairs`: key state maps between QObject/reply/stream.
- **Dependencies**
  - `QHttp2Connection`, `QHttp2Stream`, HPACK types, `QHttpNetworkConnectionPrivate` auth/redirect helpers, Qt signal/slot async dispatch.
- **Integration role**
  - Sits between channel socket events and higher-level `QHttpNetworkReply`, enabling H2 multiplexing, server push attachment, and auth/redirect behavior parity with HTTP/1 paths.
- **Risks**
  - Complex async ownership (`deleteLater`, `QPointer`, queued emits) is error-prone.
  - Header filtering/size enforcement is partial-spec; invalid edge headers may still pass.
  - `handleGOAWAY` computes error mapping but visible snippet does not explicitly fail in-flight streams here; behavior may rely on later close paths.
- **Study notes**
  - Trace: `sendRequest -> createNewStream -> connectStream -> {headers/data/error/stateChanged}`.
  - Compare auth/redirect branches against `QHttpNetworkConnectionPrivate` HTTP/1 logic for divergence.

## `sources/desktop/qtbase/src/network/access/qhttp2protocolhandler_p.h`
- **Purpose**: Private class contract for H2 protocol handler.
- **Important symbols/config**
  - Overrides: `_q_readyRead`, `_q_receiveReply`, `sendRequest`, `tryRemoveReply`.
  - Stream management APIs: `createNewStream`, `connectStream`, `finishStream*`.
  - `waitingForSettingsACK`, `maxAcceptableTableSize`, `streamIDs`, `requestReplyPairs`.
- **Dependencies**
  - Private HTTP/2 internals (`http2frames/streams/hpack`), connection channel/request/reply privates.
- **Integration role**
  - Defines cross-component hooks used by channel/connection machinery.
- **Risks**
  - Header exposes many protocol internals; ABI/behavior instability expected (private API warning).
- **Study notes**
  - Declarations like `sendSETTINGS_ACK`/`acceptSetting` are present; verify implementation coverage elsewhere if auditing completeness.

## `sources/desktop/qtbase/src/network/access/qhttpheaderparser.cpp`
- **Purpose**: Parses HTTP/1 status line + header block into `QHttpHeaders` with configurable limits.
- **Important symbols/config**
  - `parseHeaders(...)`: supports CRLF/LF, folded continuation lines, validates field-name chars, enforces `maxFieldSize`, `maxFieldCount`, `maxTotalSize`.
  - `parseStatus(...)`: parses `HTTP/x.y code [reason]`.
  - Mutators/accessors for headers and status/version/reason.
- **Dependencies**
  - `QHttpHeaders`, `QByteArrayView`, RFC-style token checks via local helpers.
- **Integration role**
  - Core defensive parser for HTTP/1 response metadata before reply processing.
- **Risks**
  - Accepts relaxed line endings/folding for compatibility; potentially broader input surface.
  - `parseStatus` only supports single-digit major/minor (`<=9`) by construction.
- **Study notes**
  - Good focal point for parser hardening/fuzzing due explicit size and syntax gates.

## `sources/desktop/qtbase/src/network/access/qhttpheaderparser_p.h`
- **Purpose**: Private/public-exported parser interface + default size/count constants.
- **Important symbols/config**
  - Defaults in `HeaderConstants`: field `100 KiB`, total `256 KiB`, max fields `100`.
  - Runtime setters/getters for all three limits.
- **Dependencies**
  - `QHttpHeaders`, QtNetwork private global export macros.
- **Integration role**
  - Shared policy object for request/reply parsing layers.
- **Risks**
  - Large default per-field size favors compatibility but increases memory/DoS exposure if callers don’t tune limits.
- **Study notes**
  - Limit knobs are key when embedding Qt in constrained/high-risk environments.

## `sources/desktop/qtbase/src/network/access/qhttpheaders.cpp`
- **Purpose**: Full implementation of `QHttpHeaders` container with validation, normalization, well-known-header optimization, conversions, and typed helpers.
- **Important symbols/config**
  - Static registry `headerNames` + `orderedHeaderNameIndexes` for O(logN) mapping to `WellKnownHeader`.
  - `HeaderName` indirection: stores enum when possible for faster compare/memory.
  - Validation: RFC-style allowed chars for names/values; value trimming.
  - API coverage: append/insert/replace/remove/contains, combined values, int/date parsing, range parsing (`rangeValues`/`setRangeValues`), serialization/debug.
  - Copy-on-write via `QExplicitlySharedDataPointer<QHttpHeadersPrivate>`.
- **Dependencies**
  - `QNetworkHeadersPrivate` date helpers, Qt containers/views, datastream/debug facilities.
- **Integration role**
  - Canonical header representation across QtNetwork paths (HTTP/1 parser, HTTP/2 builder, multipart internals, etc.).
- **Risks**
  - Manual maintenance requirement: enum order ↔ name table ↔ ordered index table must stay consistent.
  - `combinedValue` is semantically unsafe for `Set-Cookie` (documented but easy misuse).
  - Validation is byte-level permissive for obs-text; downstream consumers must still handle encoding semantics.
- **Study notes**
  - High-value to inspect for perf/alloc patterns and case-insensitive semantics correctness.
  - Range parser behavior intentionally ignores non-`bytes=` units but fails hard on malformed `bytes=` entries.

## `sources/desktop/qtbase/src/network/access/qhttpheaders.h`
- **Purpose**: Public API for header container and `QHttpHeaderRange`.
- **Important symbols/config**
  - `WellKnownHeader` enum mirroring IANA permanent/deprecated names.
  - `QHttpHeaderRange::isValid()` rules (non-empty, non-negative, start<=end).
  - Typed accessors (`intValue*`, `dateTimeValue*`, `rangeValues`) and bulk conversion APIs.
- **Dependencies**
  - QtCore value/container types; shared-data private class.
- **Integration role**
  - User-facing/engine-facing header abstraction for modern Qt networking APIs.
- **Risks**
  - Large enum is append-sensitive; binary/source compatibility must preserve ordering assumptions used in `.cpp`.
- **Study notes**
  - Public contract explains intended semantics; implementation details/edge behavior live in `.cpp`.

## `sources/desktop/qtbase/src/network/access/qhttpheadershelper.cpp`
- **Purpose**: Utility strict comparator for `QHttpHeaders`.
- **Important symbols/config**
  - `QHttpHeadersHelper::compareStrict`: checks exact size, then name/value equality at each index.
- **Dependencies**
  - `QHttpHeaders`.
- **Integration role**
  - Used where header ordering and duplicate-position identity matter (e.g., multipart part equality in private code).
- **Risks**
  - Strict order-sensitive comparison differs from semantic HTTP equivalence; callers must choose intentionally.
- **Study notes**
  - Tiny but important semantic helper to avoid accidental normalization assumptions.

## `sources/desktop/qtbase/src/network/access/qhttpheadershelper_p.h`
- **Purpose**: Private declaration/export of strict header comparison helper.
- **Important symbols/config**
  - Namespace-scoped `compareStrict(...)`.
- **Dependencies**
  - Qt private global export.
- **Integration role**
  - Internal bridge for modules needing equality semantics not provided by public API.
- **Risks**
  - Private header stability not guaranteed.
- **Study notes**
  - No logic; behavior defined entirely in corresponding `.cpp`.

## `sources/desktop/qtbase/src/network/access/qhttpmultipart.cpp`
- **Purpose**: Implements multipart/form-data building primitives: `QHttpPart`, `QHttpMultiPart`, and streaming device internals.
- **Important symbols/config**
  - `QHttpPart`: headers + body or body device; copyable shared-data value type.
  - `QHttpPartPrivate::checkHeaderCreated()`: lazily materializes raw header bytes from stored headers.
  - `QHttpMultiPartPrivate`: generates random boundary (`boundary_.oOo._` + base64 random bytes), owns `QHttpMultiPartIODevice`.
  - `QHttpMultiPartIODevice::readData/size/reset/isSequential`: streams boundaries + each part + final boundary.
- **Dependencies**
  - `QNetworkHeadersPrivate` via part private, `QIODevice`, RNG, Qt containers.
- **Integration role**
  - Feeds upload pipeline in `QNetworkAccessManager::post()` without forcing full buffering for device-backed bodies.
- **Risks**
  - Boundary uniqueness is probabilistic; caller override can break RFC constraints if misused.
  - Sequential body devices require careful caller timing/open state.
  - Size/read-pointer math is intricate; regression risk on offset arithmetic.
- **Study notes**
  - Follow byte layout: `--boundary\r\n` + part(headers+body) + `\r\n` ... final `--boundary--\r\n`.

## `sources/desktop/qtbase/src/network/access/qhttpmultipart.h`
- **Purpose**: Public API for multipart message composition.
- **Important symbols/config**
  - `QHttpPart` setters for cooked/raw headers, byte-array body, `QIODevice` body.
  - `QHttpMultiPart::ContentType` enum (`Mixed`, `Related`, `FormData`, `Alternative`).
  - Boundary getter/setter and `append`.
- **Dependencies**
  - QtNetwork request types, `QIODevice`, shared-data.
- **Integration role**
  - End-user construction surface consumed by network manager internals.
- **Risks**
  - `QHttpPart` does not own body device; lifetime errors are easy.
- **Study notes**
  - Copyable part semantics rely on private shared data; body-device pointer is shared, not cloned.

## `sources/desktop/qtbase/src/network/access/qhttpmultipart_p.h`
- **Purpose**: Private internals for multipart streaming and storage.
- **Important symbols/config**
  - `QHttpPartPrivate` extends `QNetworkHeadersPrivate`, tracks `body`, `bodyDevice`, lazy `header`, `readPointer`.
  - `QHttpMultiPartIODevice` custom `QIODevice` over multipart serialization.
  - `QHttpMultiPartPrivate` stores parts, boundary, content type, device.
- **Dependencies**
  - Private network headers, QObject private APIs, helper comparator.
- **Integration role**
  - Execution engine behind public multipart API.
- **Risks**
  - Equality includes `readPointer`, making stateful-stream position part of equality semantics.
- **Study notes**
  - Good place to inspect if multipart uploads misbehave with retries/resets.

## `sources/desktop/qtbase/src/network/access/qhttpnetworkconnection.cpp`
- **Purpose**: Central HTTP connection manager for QtNetwork: queueing, channel lifecycle, HTTP/1 pipelining, HTTP/2 dispatch, auth, redirects, host lookup, proxy/SSL orchestration.
- **Important symbols/config**
  - Channel policy: `defaultPipelineLength=3`, `defaultRePipelineLength=2`.
  - `getPreferredActiveChannelCount`: forces 1 active channel for H2/H2Direct.
  - Request path: `queueRequest -> prepareRequest -> _q_startNextRequest -> channel send`.
  - `prepareRequest(...)`: fills defaults (`Connection`, `Accept-Encoding`, `Accept-Language`, `User-Agent`, `Host`, content length logic).
  - Auth: `handleAuthenticateChallenge`, `createAuthorization`, `copyCredentials`.
  - Redirect: static `parseRedirectResponse(...)` with redirect policy checks.
  - Network-layer selection: host lookup + Happy Eyeballs-ish IPv4/IPv6 race.
- **Dependencies**
  - Connection channels/protocol handlers, socket abstraction, auth/proxy/SSL internals, decompression helper.
- **Integration role**
  - Backbone that coordinates all HTTP request scheduling and error propagation across protocols.
- **Risks**
  - High state complexity across queues/channels/protocol mode switches can cause edge-case regressions.
  - Defaults like `"Mozilla/5.0"` user-agent and always adding `Accept-Language` may be behavior-sensitive.
  - Some paths emit direct vs queued signals; reentrancy cautions are explicitly noted.
- **Study notes**
  - Key transitions to map: HTTP/1 queue vs H2 queue migration (`fillHttp2Queue`), resend/auth loops, reply removal cleanup across active/pipelined/H2 states.

## `sources/desktop/qtbase/src/network/access/qhttpnetworkconnection_p.h`
- **Purpose**: Public-private declaration of connection class and its private engine state/methods.
- **Important symbols/config**
  - `QHttpNetworkConnection::ConnectionType` (`HTTP`, `HTTP2`, `HTTP2Direct`).
  - Private enums: `ConnectionState`, `NetworkLayerPreferenceState`.
  - Core private methods for queueing, scheduling, auth, redirect parsing, host lookup, error generation.
  - Data members: channel arrays, request queues, proxy/auth/SSL/H2/tcp-keepalive config.
- **Dependencies**
  - Request/reply/channel private headers, HTTP/2 protocol internals, proxy/auth/socket APIs.
- **Integration role**
  - Defines control-plane contract used by channels, protocol handlers, and reply classes.
- **Risks**
  - Private API with many friends increases coupling; changes can ripple across network stack.
- **Study notes**
  - Header provides the authoritative map of state variables to follow during debugging of scheduler behavior.

