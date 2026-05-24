# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/endpointcreds/internal/client/middleware.go

Source group: `group-032980-63590b6a22c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `auth.go` — finalize auth middleware placeholders

**Purpose**
Implements three Smithy finalize middlewares for auth pipeline stages: identity resolution, auth scheme resolution, and request signing.

**Important symbols / configuration**
- `getIdentityMiddleware{options Options}` with `ID() == "GetIdentity"`
- `resolveAuthSchemeMiddleware{operation string, options Options}` with `ID() == "ResolveAuthScheme"`
- `signRequestMiddleware{}` with `ID() == "Signing"`
- All `HandleFinalize(...)` methods are currently pass-through (`return next.HandleFinalize(...)`).

**Dependencies**
- `context`
- `github.com/aws/smithy-go/middleware`

**Integration role**
- These IDs are used by `addProtocolFinalizerMiddlewares` (in `middleware.go`) to enforce finalize ordering.
- Even as no-ops, they preserve a standard AWS SDK middleware shape for this internal endpoint-credentials client.

**Risks**
- Easy to assume auth/signing exists when it does not; behavior currently depends on endpoint not requiring AWS SigV4-style signing.
- Future maintainers may remove these as “dead code” and break ordering assumptions in stack insertion.

**Study notes**
- Treat as structural compatibility middleware, not functional auth logic.
- Cross-check how `AuthorizationToken` header is set in serializer (real auth path for this client).

---

## `client.go` — client construction, request orchestration, output/error models

**Purpose**
Defines the endpoint credentials client, options, retry defaults, and `GetCredentials` operation execution through a Smithy middleware stack.

**Important symbols / configuration**
- `ServiceID = "endpoint-credentials"` for SDK feature metadata.
- `Options`:
  - `Endpoint` (required at runtime by build middleware)
  - `HTTPClient` (`Do(*http.Request)`)
  - `Retryer` (defaults to `retry.NewStandard` + extra retryable `429`)
  - `APIOptions []func(*smithymiddleware.Stack) error`
- `Options.Copy()` deep-copies `APIOptions` slice.
- `New(...)`:
  - fills default HTTP client (`awshttp.NewBuildableClient`)
  - sets retryer with explicit `429` handling
  - applies option mutators
- `GetCredentials(...)`:
  - creates stack with serialize/build/deserialize middleware
  - adds protocol finalize chain
  - adds retry + response body close middleware
  - applies user `APIOptions`
  - executes via Smithy HTTP client handler
- Models:
  - `GetCredentialsInput{AuthorizationToken string}`
  - `GetCredentialsOutput{Expiration, AccessKeyID, SecretAccessKey, Token, AccountID}`
  - `EndpointError` implements Smithy error interfaces and `HTTPStatusCode()`.

**Dependencies**
- AWS SDK v2 core (`aws`, retry, middleware, transport/http)
- Smithy stack/middleware/HTTP transport
- stdlib: `context`, `net/http`, `time`, `fmt`

**Integration role**
- Core runtime entrypoint for endpoint credential retrieval used by higher-level `endpointcreds` provider.
- Central place where transport, retries, middleware customization, and operation lifecycle are wired.

**Risks**
- Missing/invalid `Endpoint` fails later in build middleware, not at client construction.
- `GetCredentials` type-asserts result to `*GetCredentialsOutput`; relies on deserialize middleware correctness.
- Retry policy is generic; endpoint-specific failure semantics may still be under-modeled beyond `429`.

**Study notes**
- API extension surface is `APIOptions`; useful hook for tracing/custom middleware.
- Error typing is designed to cooperate with retry logic (`HTTPStatusCode` + Smithy fault classification).

---

## `endpoints.go` — endpoint resolution placeholder middleware

**Purpose**
Defines `resolveEndpointV2Middleware` finalize stage with Smithy ID `"ResolveEndpointV2"`.

**Important symbols / configuration**
- `resolveEndpointV2Middleware{options Options}`
- No-op `HandleFinalize(...)` implementation.

**Dependencies**
- `context`
- `github.com/aws/smithy-go/middleware`

**Integration role**
- Inserted between `GetIdentity` and `Signing` by `addProtocolFinalizerMiddlewares`.
- Serves ordering/compatibility role; actual endpoint URL is set earlier by `buildEndpoint` (build phase).

**Risks**
- Name suggests active endpoint resolution, but real resolution is absent; can mislead debugging.
- Refactors that collapse “unused” no-op middleware can break finalize insertion points.

**Study notes**
- Endpoint behavior in this client is build-time assignment (`request.URL = parsed endpoint`), not finalize-time resolution.

---

## `middleware.go` — request/response protocol middleware and finalize chain assembly

**Purpose**
Implements operation-specific protocol middleware:
- build endpoint URL
- serialize request headers
- deserialize success and error responses
- compose finalize middleware ordering

**Important symbols / configuration**
- `buildEndpoint`:
  - validates request type `*smithyhttp.Request`
  - errors if endpoint empty
  - parses `Options.Endpoint` and assigns `request.URL`
- `serializeOpGetCredential`:
  - sets `Accept: application/json`
  - if present, sets `Authorization` header to `AuthorizationToken`
- `deserializeOpGetCredential`:
  - runs next handler, checks transport type
  - non-2xx => `deserializeError`
  - 2xx => JSON decode into `*GetCredentialsOutput`
- Error path:
  - `deserializeError` checks exact `Content-Type == "application/json"` for JSON path
  - else reads plaintext body into `EndpointError.Message`
  - `deserializeJSONError` decodes `*EndpointError`, sets `Fault` and status code
  - `stof(int)` maps `>=500` to `FaultServer`, else `FaultClient`
- `addProtocolFinalizerMiddlewares(...)` ordering:
  1. `ResolveAuthScheme` (Add Before)
  2. `GetIdentity` (Insert After ResolveAuthScheme)
  3. `ResolveEndpointV2` (Insert After GetIdentity)
  4. `Signing` (Insert After ResolveEndpointV2)

**Dependencies**
- stdlib: `context`, `encoding/json`, `fmt`, `io`, `net/url`
- Smithy core + middleware + HTTP transport

**Integration role**
- Holds most real protocol behavior for `GetCredentials`.
- Couples request format and error normalization to a broad class of potential endpoint implementations (including non-JSON errors).

**Risks**
- Strict `Content-Type == "application/json"` equality may miss JSON bodies with charset suffix.
- Success/error decode uses pointer-to-pointer pattern (`var shape *T; Decode(&shape)`); works if JSON decoder allocates, but non-obvious and easy to break in refactors.
- Authorization token is copied directly into header without scheme validation; caller must format correctly.
- Endpoint parsing happens per request in build middleware (minor overhead, and runtime failure point).

**Study notes**
- This file is the best place to inspect behavior differences vs IMDS/ECS credential endpoints.
- GitHub issue comment in code indicates intentional tolerance for plaintext error bodies.

