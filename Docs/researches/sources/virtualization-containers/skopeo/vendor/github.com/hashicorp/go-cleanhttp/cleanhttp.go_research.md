# Research: sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-cleanhttp/cleanhttp.go

Source group: `group-037316-9386983c849a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-cleanhttp/LICENSE`
- **Purpose:** Defines legal terms for vendored `go-cleanhttp` code under Mozilla Public License 2.0 (MPL-2.0).
- **Important terms/config:** File-level copyleft model; source-distribution obligations (Sections 3.1/3.2); patent grant with termination triggers (Sections 2.1(b), 5.2); notice-preservation requirement (3.4); optional secondary-license compatibility rules (3.3, 10.4).
- **Dependencies:** Legal dependency for redistribution/compliance, not a runtime/code dependency.
- **Integration role:** Governs how this vendored package can be modified, redistributed, and combined in larger works (e.g., Skopeo vendor tree).
- **Risks:** Compliance failures if notices/source-offer requirements are missed in binary distribution; patent-litigation clause can terminate granted rights.
- **Study notes:** MPL-2.0 is weaker copyleft than GPL (scoped to covered files), so local modifications to these files should keep MPL notices and source availability.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-cleanhttp/README.md`
- **Purpose:** Explains why `cleanhttp` exists: avoid shared global state problems in `http.DefaultClient` and `http.DefaultTransport`.
- **Important symbols/config:** “Clean” client/transport means stdlib-like defaults without sharing mutable global client/transport instances.
- **Dependencies:** Conceptual dependency on Go `net/http` behavior and reuse guidance for clients/transports.
- **Integration role:** Provides rationale for callers in vendor consumers to prefer package constructors over mutating default globals.
- **Risks:** Misuse can still occur if consumers repeatedly create pooled clients/transports and never reuse them.
- **Study notes:** README frames concurrency issue precisely: using clients concurrently is safe, mutating shared client structs is not.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-cleanhttp/cleanhttp.go`
- **Purpose:** Implements constructors for isolated `http.Transport` and `http.Client` variants.
- **Important symbols/config:**
  - `DefaultTransport()`: based on pooled transport, then disables keepalive and effectively disables per-host idle pooling (`DisableKeepAlives=true`, `MaxIdleConnsPerHost=-1`).
  - `DefaultPooledTransport()`: stdlib-like transport defaults (`ProxyFromEnvironment`, `net.Dialer` timeouts/keepalive, `MaxIdleConns=100`, `IdleConnTimeout=90s`, `TLSHandshakeTimeout=10s`, `ExpectContinueTimeout=1s`, `ForceAttemptHTTP2=true`, `MaxIdleConnsPerHost=GOMAXPROCS+1`).
  - `DefaultClient()` / `DefaultPooledClient()`: wrap corresponding transports.
- **Dependencies:** `net`, `net/http`, `runtime`, `time`.
- **Integration role:** Core API surface; lets upstream code choose transient-safe vs pooled behavior explicitly.
- **Risks:** Using pooled constructors for short-lived clients can leak FDs over time; disabling keepalives can hurt performance under repeated same-host traffic.
- **Study notes:** `DualStack: true` is legacy-ish in newer Go versions; behavior may be effectively neutral depending on Go release internals.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-cleanhttp/doc.go`
- **Purpose:** Package-level documentation describing operational intent and usage guidance.
- **Important symbols/config:** Recommends `DefaultClient`/`DefaultTransport` for transient use; `DefaultPooledClient` for repeated host access.
- **Dependencies:** Documentation-only; describes interaction with `http.DefaultClient`/`http.DefaultTransport`.
- **Integration role:** Sets expectations for safe lifecycle usage to avoid TLS config clobbering and FD leaks.
- **Risks:** If ignored, teams may accidentally mix transient traffic with pooled transports or mutate global defaults.
- **Study notes:** Contains a minor typo (“esepcially”); no functional effect but indicates vendored doc text is unedited upstream.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/hashicorp/go-cleanhttp/handlers.go`
- **Purpose:** Provides HTTP middleware for rejecting request paths containing non-printable Unicode runes.
- **Important symbols/config:**
  - `HandlerInput{ErrStatus int}` configures rejection status code.
  - `PrintablePathCheckHandler(next, input)` defaults `ErrStatus` to `400 Bad Request` when `input` is nil or zero.
  - Uses `strings.IndexFunc` + `unicode.IsPrint` against `r.URL.Path`.
- **Dependencies:** `net/http`, `strings`, `unicode`.
- **Integration role:** Optional hardening layer for HTTP servers using this package.
- **Risks:** May reject legitimate-but-unusual paths depending on upstream encoding/decoding expectations; if `next` is nil and path is valid, request is silently dropped (no response body/status write beyond defaults).
- **Study notes:** Middleware guards `r != nil`, but assumes `r.URL` is non-nil (normally true in net/http server flow).

