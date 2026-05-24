# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/middleware.go

Source group: `group-032967-37e0907eba42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/array.go`
- **Purpose**: Encodes AWS Query protocol lists/sets into `url.Values` using `...member.N` style keys.
- **Important symbols/config**:
  - `Array{values,prefix,size,emptyValue}` tracks list state.
  - `newArray(..., flat, memberName)` pre-encodes empty list as `prefix=`; for non-flat lists appends `.<memberName>` to prefix.
  - `Value()` increments 1-based index and returns element `Value` encoder at `prefix.N`.
- **Dependencies**: `net/url`, `strconv`, internal `Value/newValue`, `keySeparator`.
- **Integration role**: Used by `Value.Array(...)` to serialize list members consistently with AWS Query naming rules.
- **Risks**:
  - Empty-list sentinel deletion logic is stateful; misuse could leave incorrect `prefix=` entry.
  - Uses mutable shared `url.Values`; not concurrency-safe.
- **Study notes**: Flat vs non-flat list behavior is subtle: non-flat includes member label in key path; flat ignores `memberName`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/encoder.go`
- **Purpose**: Final serializer that writes accumulated query parameters into canonical `k=v&...` body text.
- **Important symbols/config**:
  - `Encoder{values,writer,Value}` embeds root `Value` builder.
  - `NewEncoder(io.Writer)` initializes empty `url.Values` and base value.
  - `Encode()` sorts keys for stable output, URL-escapes key/value, supports repeated keys.
  - `wrapWriteString` provides `WriteString` fallback for generic `io.Writer`.
- **Dependencies**: `io`, `net/url`, `sort`, internal `newBaseValue`.
- **Integration role**: Terminal step after object/array/map/value building; produces deterministic query payload.
- **Risks**:
  - Sorting only keys (not per-key values) means value order depends on insertion order.
  - No explicit size limits; very large maps/slices can generate large allocations/output.
- **Study notes**: Deterministic key ordering is likely important for tests/signing consistency.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/map.go`
- **Purpose**: Encodes AWS Query protocol maps as ordered `entry.N.key/value` (or flat variant).
- **Important symbols/config**:
  - `Map{prefix,flat,keyLocationName,valueLocationName,size}`.
  - `Key(name string) Value` creates next numbered map slot, writes key immediately, returns value encoder.
  - Key format differs by `flat`:
    - non-flat: `<prefix>.entry.<N>.<loc>`
    - flat: `<prefix>.<N>.<loc>`
- **Dependencies**: `fmt`, `net/url`, internal `newValue`.
- **Integration role**: Called via `Value.Map(...)` for Smithy/AWS map shapes with explicit location names.
- **Risks**:
  - `fmt.Sprintf` in hot path may add overhead versus concat (unlike other files optimized for concat).
  - Caller must always set returned value; otherwise map entry has key without value.
- **Study notes**: Map encoding is position-based, so insertion order affects wire output.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/middleware.go`
- **Purpose**: Middleware that rewrites Query POST-style body into HTTP GET query string.
- **Important symbols/config**:
  - `AddAsGetRequestMiddleware` inserts `asGetRequest` after `"OperationSerializer"`.
  - Middleware ID: `"Query:AsGetRequest"`.
  - `HandleSerialize`:
    - asserts `*smithyhttp.Request`
    - sets `Method="GET"`
    - clears body and `Content-Type`
    - appends body bytes to `URL.RawQuery` (adds `&` delimiter when needed)
- **Dependencies**: `context`, `fmt`, `io`, `github.com/aws/smithy-go/middleware`, `github.com/aws/smithy-go/transport/http`.
- **Integration role**: Optional protocol adaptation path for services/operations expecting query params on GET.
- **Risks**:
  - `io.ReadAll(stream)` buffers full body in memory.
  - Appending raw body assumes body already correctly query-encoded.
  - Method mutation may affect auth/signing expectations if middleware order changes.
- **Study notes**: Placement after operation serialization is critical; earlier insertion would miss encoded body.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/object.go`
- **Purpose**: Encodes structured objects/unions with fixed member names into dotted query keys.
- **Important symbols/config**:
  - `Object{values,prefix}`.
  - `Key`, `FlatKey`, `KeyWithValues` route to helpers.
  - `key(...)` uses `newValue`; `keyWithValues(...)` uses `newAppendValue` (append semantics for repeated values).
  - Prefix handling avoids leading separator when root prefix is empty.
- **Dependencies**: `net/url`, internal `newValue/newAppendValue`, `keySeparator`.
- **Integration role**: Core shape builder for nested structures in query protocol serialization.
- **Risks**:
  - `flatValue` only impacts flattenable downstream types; misuse can alter wire layout.
  - Shared mutable `url.Values` carries same non-concurrency-safe behavior.
- **Study notes**: `KeyWithValues` is distinct from `Key` and matters for multi-valued fields using same key.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/protocol/query/value.go`
- **Purpose**: Primitive and composite value encoder facade for AWS Query protocol.
- **Important symbols/config**:
  - `const keySeparator = "."` central key path delimiter.
  - `Value{values,key,flat,queryValue}` wraps smithy `httpbinding.QueryValue`.
  - Constructors:
    - `newValue(..., append=false)`
    - `newAppendValue(..., append=true)`
    - `newBaseValue(...)` for root encoder context.
  - Composite factories: `Array`, `Object`, `Map`.
  - Primitive encoders: `String`, numeric types, `Boolean`, `BigInteger`, `BigDecimal`, and blob via `Base64EncodeBytes`.
- **Dependencies**: `math/big`, `net/url`, `github.com/aws/smithy-go/encoding/httpbinding`.
- **Integration role**: Central API used by higher-level serializers to encode all field types consistently.
- **Risks**:
  - Behavior delegated to smithy `httpbinding`; version drift in vendored dependency can change encoding semantics.
  - `Base64EncodeBytes` naming implies JSON compatibility, which may surprise if expecting raw bytes.
- **Study notes**: `flat` flag propagates into `Array/Map` construction, controlling nested wire shape rather than primitive formatting.

