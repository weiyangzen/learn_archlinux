# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/auth/parse.go

Source group: `group-033156-3a588641b45e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/auth/fetch.go`

**Purpose**
- Implements token acquisition for Docker/OCI registry auth challenges in containerd’s `auth` package.
- Supports both token endpoint styles used in the ecosystem:
- `GET`-based distribution token flow (`FetchToken`)
- `POST` OAuth-style flow (`FetchTokenWithOAuth`)

**Important Symbols / Configuration**
- `ErrNoToken`: returned when HTTP succeeds but response lacks usable bearer token.
- `GenerateTokenOptions(...)`:
- Builds `TokenOptions` from parsed `Challenge` (`realm`, optional `service`, `scope`).
- Validates/normalizes realm URL.
- `TokenOptions`:
- Core inputs: `Realm`, `Service`, `Scopes`, `Username`, `Secret`.
- `FetchRefreshToken` toggles offline/refresh-token request parameters:
  - GET mode: `offline_token=true`
  - POST mode: `access_type=offline`
- `OAuthTokenResponse` and `FetchTokenResponse` model two endpoint response formats.
- `FetchTokenWithOAuth(...)`:
- POSTs `application/x-www-form-urlencoded` with grant selection:
  - `grant_type=password` when username present
  - `grant_type=refresh_token` when username empty
- `FetchToken(...)`:
- Adds `service` and repeated `scope` query params.
- Uses HTTP Basic Auth when `Secret` is set.
- Canonicalizes `access_token` into `token`.

**Dependencies**
- Stdlib: `net/http`, `net/url`, `encoding/json`, `strings`, `time`, `context`, `errors`, `fmt`.
- Internal containerd:
- `core/remotes/errors` for HTTP status error wrapping.
- `pkg/tracing` to decorate HTTP client spans.
- `version` to set default `User-Agent`.
- `log` for debug when scope is absent.

**Integration Role**
- Called after `WWW-Authenticate` parsing/challenge selection.
- Bridges auth challenge metadata into concrete token requests for resolver/puller/pusher flows.
- Preserves caller headers while ensuring a default containerd UA if absent.

**Risks / Edge Cases**
- Missing `realm` in challenge hard-fails early.
- Scope parsing assumes space-delimited scope string; malformed scope values pass through mostly unvalidated.
- GET path treats non-empty `Secret` as signal to set basic auth even with empty username.
- Accepts any 2xx/3xx (`<400`) as success; redirects or unusual 3xx behaviors depend on `http.Client` config.
- Token absence handling differs by format but consistently surfaces `ErrNoToken`.

**Study Notes**
- Compare when resolver chooses GET vs POST path elsewhere in package; this file only implements mechanics.
- `FetchRefreshToken` behavior is explicitly tied to Docker distribution/OAuth registry docs and is key for long-lived credential workflows.
- Canonicalization logic (`access_token` -> `token`) avoids ambiguity from registries returning both fields.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/docker/auth/parse.go`

**Purpose**
- Parses `WWW-Authenticate` headers into structured auth `Challenge` values and prioritizes supported schemes.

**Important Symbols / Configuration**
- `AuthenticationScheme` bit-like enum:
- `BasicAuth`, `DigestAuth`, `BearerAuth`.
- `Challenge`:
- `Scheme` plus lowercase parameter map (`realm`, `service`, `scope`, etc. depending on header).
- `ParseAuthHeader(header http.Header) []Challenge`:
- Reads all `WWW-Authenticate` entries.
- Parses scheme + params with custom tokenizer.
- Filters unknown schemes.
- Sorts by priority (`Bearer` > `Digest` > `Basic`) via `byScheme.Less` (`Scheme` descending).
- Lexer/parser helpers:
- `octetTypes` table initialized from RFC2616 token/space rules.
- `skipSpace`, `expectToken`, `expectTokenOrQuoted`.
- `parseValueAndParams` lowercases scheme and param keys.

**Dependencies**
- Stdlib only: `net/http`, `sort`, `strings`.

**Integration Role**
- Front-end parser for registry auth negotiation.
- Produces challenge objects consumed by token-option generation/fetch logic (e.g., in `fetch.go`).
- Sorting enforces preferred stronger/authz-compatible mechanisms before weaker/basic methods.

**Risks / Edge Cases**
- Parser is strict and returns partial/empty results on malformed segments (silent drop behavior).
- Unknown auth schemes are ignored entirely.
- Escaped quoted-string handling is custom; unusual header encodings may fail closed (`"", ""`).
- RFC references mention older RFC2617/2616 terminology; behavior may not cover all modern extension nuances.

**Study Notes**
- Design favors robustness-by-ignoring-invalid-challenges rather than hard failures.
- Lowercasing keys/scheme simplifies downstream lookups (`realm`, `service`, `scope`) and avoids case-sensitivity bugs.
- Priority sort is policy-critical: downstream selection logic will see bearer challenges first.

