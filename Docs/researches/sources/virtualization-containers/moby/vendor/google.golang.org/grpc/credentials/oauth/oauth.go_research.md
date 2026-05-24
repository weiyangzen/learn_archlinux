# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/oauth/oauth.go

Source group: `group-034422-0c8346f2c5e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/oauth/oauth.go`

**Purpose**
- Provides gRPC `PerRPCCredentials` implementations backed by OAuth2/Google auth flows.
- Converts several credential sources (token source, service account JSON, GCE metadata, ADC) into request metadata (`authorization` header) with transport-security enforcement.

**Important symbols / configuration**
- `TokenSource` (wraps `oauth2.TokenSource`):
  - `GetRequestMetadata`: fetches token and returns `authorization: "<type> <access_token>"`.
  - `RequireTransportSecurity`: always `true`.
- `jwtAccess`:
  - `NewJWTAccessFromFile`, `NewJWTAccessFromKey`.
  - Per-request token source creation via `google.JWTAccessTokenSourceFromJSON(jsonKey, aud)`.
  - Audience derived by `removeServiceNameFromJWTURI` (path forced to `/`) per AIP-4111 comment.
- `oauthAccess` (deprecated):
  - `NewOauthAccess(token *oauth2.Token)`; static token-based creds.
- `serviceAccount`:
  - Holds `*jwt.Config`, cached token `t`, and `sync.Mutex`.
  - Refreshes token when invalid in `GetRequestMetadata`.
  - Constructors: `NewServiceAccountFromKey`, `NewServiceAccountFromFile`.
- `NewComputeEngine`:
  - Uses `google.ComputeTokenSource("")` (noted TODO to deprecate/remove).
- `NewApplicationDefault(ctx, scope...)`:
  - Uses `google.FindDefaultCredentials`.
  - Branches behavior by `creds.JSON == nil`, `len(scope)`, and whether JSON parses as service account.
  - Falls back to OAuth token source for non-service-account JSON or scoped usage; uses JWT access for unscoped service-account JSON.

**Dependencies**
- External:
  - `golang.org/x/oauth2`, `golang.org/x/oauth2/google`, `golang.org/x/oauth2/jwt`.
  - `google.golang.org/grpc/credentials`.
- Stdlib:
  - `context`, `fmt`, `net/url`, `os`, `sync`.

**Integration role**
- This is a vendored adapter layer between gRPC call credentials and Google OAuth/JWT token providers.
- Expected to be attached to gRPC clients as `PerRPCCredentials`; each RPC receives auth metadata.
- Enforces gRPC security level (`PrivacyAndIntegrity`) before sending bearer tokens.

**Risks / edge cases**
- `jwtAccess.GetRequestMetadata` accesses `uri[0]` without length check; caller must provide URI or panic risk.
- `jwtAccess` currently recreates token source each RPC (explicit TODO), causing avoidable overhead.
- Security checks depend on `RequestInfoFromContext`; behavior relies on correct context population by gRPC internals.
- `oauthAccess` uses a fixed token snapshot; token expiry handling is caller responsibility.
- Service-account path in `NewApplicationDefault` is heuristic (`JWTConfigFromJSON` probe), which may affect behavior differences across credential types.

**Study notes**
- Core pattern: all credential types converge on adding `authorization` metadata and requiring transport security.
- Important behavioral fork to remember: ADC with no scope + service-account JSON switches to JWT access (no OAuth scope requirement).
- Concurrency model appears only in `serviceAccount` (mutex-guarded token cache); other implementations delegate refresh/caching to upstream token source logic.

