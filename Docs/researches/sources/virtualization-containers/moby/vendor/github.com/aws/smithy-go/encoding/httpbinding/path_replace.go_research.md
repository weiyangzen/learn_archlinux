# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/path_replace.go

Source group: `group-033031-4c55597e577e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/encode.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/encode.go)
- **Purpose:** Central request-component encoder for Smithy HTTP bindings: manages path/rawPath, query params, and headers, then applies them onto `*http.Request`.
- **Important symbols/config:**
  - `Encoder` holds mutable encoding state (`path`, `rawPath`, `query`, `header`, scratch `pathBuffer`).
  - `NewEncoder`/`NewEncoderWithRawPath` bootstrap from URI pieces and cloned headers.
  - `Encode` sets `URL.Path`, `URL.RawPath`, `URL.RawQuery`, and special-cases `Content-Length`.
  - Constants: `contentLengthHeader`, `floatNaN`, `floatInfinity`, `floatNegInfinity` (shared numeric string forms).
- **Dependencies:** stdlib `net/http`, `net/url`, `strconv`, `strings`, `fmt`; package-local `HeaderValue`, `Headers`, `URIValue`, `QueryValue`.
- **Integration role:** Acts as the façade used by generated Smithy protocol serializers to populate HTTP requests deterministically before transport.
- **Risks/edge cases:**
  - `Content-Length` parse failure aborts encode.
  - `HasQuery` uses `Get` length, so empty-string query values are treated as absent.
  - Mutability implies not goroutine-safe for concurrent use.
- **Study notes:** Track call sequence: constructor -> `SetURI`/`SetQuery`/`SetHeader` -> `Encode`; verify caller expectations around empty query values and header overwrite semantics.

### [sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/header.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/header.go)
- **Purpose:** Typed header value encoder with append/set behaviors and prefixed header-map support.
- **Important symbols/config:**
  - `Headers` wraps a header map plus prefix; `AddHeader`/`SetHeader` build names as `prefix + trimmedKey`.
  - `HeaderValue` encapsulates target key and append mode.
  - `modifyHeader` implements replace-vs-append using direct `http.Header` slice assignment.
  - Numeric/boolean/blob/big-number encoders normalize values via string/base64 conversion.
  - Float encoding uses Smithy tokens for special values (`NaN`, `Infinity`, `-Infinity`).
- **Dependencies:** stdlib `net/http`, `strconv`, `strings`, `encoding/base64`, `math`, `math/big`; constants from same package.
- **Integration role:** Used by `Encoder.SetHeader/AddHeader/Headers` to serialize Smithy members into HTTP header fields.
- **Risks/edge cases:**
  - Direct map/slice mutation means shared header maps can observe side effects.
  - `BigDecimal` picks integer form when exact `Int64`, otherwise scientific notation (`'e'`), which may differ from consumer expectations.
- **Study notes:** Confirm external protocol tests expect exact float/big-decimal text forms and duplicate-header behavior order.

### [sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/path_replace.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/path_replace.go)
- **Purpose:** Low-level URI template replacement and AWS-style path escaping for label bindings.
- **Important symbols/config:**
  - Template tokens: `{key}` (normal label) and `{key+}` (greedy label).
  - `replacePathElement` finds token, optionally escapes value, then in-place/resize substitutes bytes.
  - `EscapePath(path, encodeSep)` percent-encodes all but unreserved chars; optionally preserves `/` for greedy labels.
  - `noEscape` table initialized to RFC3986 unreserved set (`A-Z a-z 0-9 - . _ ~`).
- **Dependencies:** stdlib `bytes`, `fmt`; used by `URIValue.modifyURI`.
- **Integration role:** Core path binding engine ensuring Smithy label replacement and service-specific escaping semantics are reflected in both `Path` and `RawPath`.
- **Risks/edge cases:**
  - Missing token returns error (`invalid path index`), making binding failures explicit.
  - Escaping is byte-wise; non-ASCII UTF-8 bytes are percent-encoded per byte (expected for URL encoding, but important for tests).
  - Manual slice growth/shift logic is performance-oriented but sensitive to off-by-one bugs.
- **Study notes:** Good candidate for focused tests: `{key}` vs `{key+}`, slash preservation, and unicode/space encoding behavior.

### [sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/query.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/query.go)
- **Purpose:** Typed serializer for query parameters with append (`Add`) or replace (`Set`) modes.
- **Important symbols/config:**
  - `QueryValue` stores `url.Values`, key, and append flag.
  - `updateKey` delegates to `Add` vs `Set`.
  - Supports scalar numbers/bool/string, blob (base64), float special tokens, and big numbers.
- **Dependencies:** stdlib `net/url`, `strconv`, `encoding/base64`, `math`, `math/big`; float constants from package.
- **Integration role:** Returned by `Encoder.SetQuery/AddQuery`; contributes to final `RawQuery` through `url.Values.Encode()`.
- **Risks/edge cases:**
  - No key trimming/normalization here; caller-provided key used verbatim.
  - `Set` overwrites existing values for the key, which can collapse multi-valued params if misused.
- **Study notes:** Verify generated protocol code chooses `AddQuery` for lists/maps and `SetQuery` for singletons to avoid silent data loss.

### [sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/uri.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/httpbinding/uri.go)
- **Purpose:** Typed URI label encoder and URI/query splitter utility.
- **Important symbols/config:**
  - `URIValue` holds pointers to path/rawPath buffers and label key.
  - `modifyURI` performs dual replacement:
    - `path` with `escape=false`
    - `rawPath` with `escape=true`
  - Type-specific methods mirror query/header encoders (bool/int/float/big types).
  - `SplitURI` separates first `?` into `(path, query)`.
- **Dependencies:** stdlib `strconv`, `strings`, `math`, `math/big`; package-local `replacePathElement`.
- **Integration role:** Drives Smithy URI label binding while preserving both decoded path and escaped raw path forms expected by `net/http`.
- **Risks/edge cases:**
  - Any token mismatch in either path/rawPath replacement returns error and halts serialization.
  - Float/big-decimal textual formatting must align with server expectations.
  - `SplitURI` is intentionally simple (first `?` split), assuming input is a Smithy trait URI pattern.
- **Study notes:** The dual-write to `Path`/`RawPath` is the key design point; check downstream request signing/canonicalization code relies on this distinction.

