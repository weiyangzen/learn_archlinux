# Research: sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/negotiate.go

Source group: `group-033400-bf8907e9d228`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/buster.go`
- **Purpose**: Provides cache-busting token generation for static resource URLs, derived from handler response metadata (`ETag`/`Last-Modified`), plus a helper to append token query params.
- **Important symbols/config**:
  - `CacheBusters{Handler, tokens, mu}`: token cache keyed by path.
  - `Get(path)`: issues synthetic `HEAD` request against `Handler`, extracts and sanitizes token, memoizes result.
  - `AppendQueryParam(path, name)`: returns `path?name=token` when token exists.
  - `sanitizeTokenRune`: strips control/non-ASCII and replaces reserved URL chars with `-`.
  - `busterWriter`: minimal `http.ResponseWriter` capture for status/headers.
- **Dependencies**: `net/http`, `net/url`, `sync`, `strings`, `io/ioutil` (`Discard`).
- **Integration role**: Likely paired with static asset serving to produce versioned URLs without content hashing at template-render time.
- **Risks**:
  - No cache invalidation; token may become stale after file/content changes unless process restarts or map is reset.
  - Concurrent misses for same path can duplicate `HEAD` work.
  - Query append is naive (`?` always), so existing query strings are not handled.
- **Study notes**: Good example of lightweight response probing via in-process `ServeHTTP` call and optimistic memoization pattern.

### `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/httputil.go`
- **Purpose**: Defines small foundational helpers/types for the package.
- **Important symbols/config**:
  - `StripPort(s)`: uses `net.SplitHostPort`; returns original input on parse failure.
  - `type Error func(w, r, status, err)`: pluggable HTTP error renderer signature.
- **Dependencies**: `net`, `net/http`.
- **Integration role**: `Error` is consumed by static serving code as customizable error behavior contract.
- **Risks**:
  - `StripPort` behavior depends on `SplitHostPort` format expectations (e.g., missing port keeps original string).
- **Study notes**: This file is primarily interface glue, not business logic.

### `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/negotiate.go`
- **Purpose**: Implements HTTP content negotiation helpers for `Accept-Encoding` and `Accept`.
- **Important symbols/config**:
  - `NegotiateContentEncoding(r, offers)`: chooses best encoding by quality (`q`), with offer order tiebreak.
  - `NegotiateContentType(r, offers, defaultOffer)`: chooses best MIME type by `q`, then specificity (`exact` > `type/*` > `*/*`), then offer order.
  - Uses `header.ParseAccept(...)` and `header.ParseList(...)`-style parsed specs (`Value`, `Q`).
- **Dependencies**: internal `github.com/golang/gddo/httputil/header`, plus `net/http`, `strings`.
- **Integration role**: Shared utility for handlers that support multiple response formats/encodings.
- **Risks**:
  - Matching is strict string/prefix-based; no parameter-aware media type matching.
  - `NegotiateContentEncoding` defaults to `"identity"` unless best `q` becomes `0`.
- **Study notes**: Logic is deterministic and simple; important to verify caller-provided `offers` ordering since ties depend on it.

### `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/respbuf.go`
- **Purpose**: Buffers an HTTP response before committing it to an actual `http.ResponseWriter`.
- **Important symbols/config**:
  - `ResponseBuffer{buf,status,header}` implements `http.ResponseWriter`.
  - `WriteTo(w)`: copies headers, sets `Content-Length` from buffered bytes, writes status if set, then body.
- **Dependencies**: `bytes`, `net/http`, `strconv`.
- **Integration role**: Enables middleware/handlers to compose full response first (e.g., transformations, conditional output) before emitting.
- **Risks**:
  - If caller sets conflicting `Content-Length`, `WriteTo` overwrites when body non-empty.
  - No streaming; entire payload held in memory.
- **Study notes**: Useful for post-processing pipelines where deferred status/header decisions are needed.

### `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/static.go`
- **Purpose**: Static file serving framework with ETag computation/caching, cache-control handling, and support for single file, directory, or concatenated files.
- **Important symbols/config**:
  - `StaticServer{Dir, MaxAge, Error, MIMETypes, etags, mu}`.
  - `FileHandler`, `DirectoryHandler`, `FilesHandler` produce `staticHandler`.
  - `staticHandler.etag`: SHA-1 over content, cached by logical ID.
  - `ServeHTTP`: path canonicalization redirect, `If-None-Match` handling, `Cache-Control` max-age (default 24h; 1y if `v` query param present), sends body except on `HEAD`.
  - `openFile` rejects non-regular files (dirs, symlinks, devices, pipes, sockets).
- **Dependencies**: stdlib (`crypto/sha1`, `mime`, `os`, `path/filepath`, `time`, etc.) and internal `header` parser.
- **Integration role**: Core static asset delivery utility likely used by web UI/doc-serving portions of upstream project.
- **Risks**:
  - `Error` field is defined but not actually used (`staticHandler.error` always calls `http.Error`) — likely dead/incomplete customization path.
  - ETag cache has no invalidation; file updates can serve stale validators.
  - `FilesHandler` concatenates eagerly at construction; large files increase memory and startup latency.
  - TODO notes indicate duplicate concurrent hash work and missing disk cache for concatenations.
- **Study notes**: Strong baseline for immutable asset workflows, but mutable-content deployments need explicit invalidation strategy.

### `sources/virtualization-containers/moby/vendor/github.com/golang/gddo/httputil/transport.go`
- **Purpose**: Custom `http.RoundTripper` that injects GitHub API auth and optional `User-Agent`.
- **Important symbols/config**:
  - `AuthTransport{UserAgent, GithubToken, GithubClientID, GithubClientSecret, Base}`.
  - `RoundTrip(req)`: only mutates requests to `https://api.github.com`; client ID/secret query auth takes precedence over token auth.
  - `copyRequest`: deep-copies URL and headers before mutation.
  - `CancelRequest`: forwards to underlying transport if supported.
- **Dependencies**: `net/http`, `net/url`.
- **Integration role**: Drop-in transport for GitHub API clients in tooling that needs optional credential modes.
- **Risks**:
  - Client secret in query string can leak via logs/proxies/referrers; weaker than header-based token auth.
  - Host check is exact (`api.github.com`), so enterprise GitHub domains are not covered.
  - Uses legacy `CancelRequest` pattern (transport-dependent).
- **Study notes**: Clear defensive copy pattern avoids mutating caller requests; auth precedence behavior is explicit and important for caller expectations.

