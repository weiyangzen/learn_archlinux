# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/logincreds/provider.go

Source group: `group-032981-f04ac777298b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/logincreds/dpop.go`

- **Purpose**: Builds and injects a DPoP JWT proof for `signin.CreateOAuth2Token` refresh calls.
- **Key symbols/config**:
  - `mkdpop(token, htu)` creates JWT-like `header.payload.signature`.
  - `curvelen = 32` enforces P-256 raw signature size (`r||s`).
  - `dpopHeader`, `dpopPayload` model RFC9449 fields (`typ`, `alg`, `jwk`, `jti`, `htm`, `htu`, `iat`).
  - `addSignDPOP` / `signDPOP.HandleFinalize` add `DPoP` header via Smithy finalize middleware.
- **Dependencies**:
  - Crypto: `ecdsa`, `x509`, `sha256`, `pem`, `crypto/rand`.
  - AWS/Smithy: `signin`, `middleware`, `smithyhttp`, `smithyrand.NewUUID`, `sdk.NowTime`.
- **Integration role**: Called from provider refresh path so token refresh is proof-of-possession bound to request URL (`htu`) and HTTP method (`POST`).
- **Risks**:
  - `parseKey` does not check `pem.Decode` result; malformed PEM can trigger nil dereference (`block.Bytes`).
  - Uses `json.MarshalIndent` for JWT segments; valid but unusual (larger payload, non-minimal encoding).
  - Hard-coded `Htm: "POST"` assumes refresh call method is always POST.
- **Study notes**:
  - Signature is raw-concatenated P-256 (`ES256`) rather than ASN.1 DER.
  - JWK `x`/`y` are base64url from big-int bytes of the private key’s public point.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/logincreds/file.go`

- **Purpose**: Small file I/O indirection layer.
- **Key symbols/config**:
  - `openFile` and `createFile` are package vars defaulting to `os.Open` / `os.Create`.
- **Dependencies**: `io`, `os`.
- **Integration role**: Used by provider load/save methods; enables test stubbing without touching filesystem.
- **Risks**:
  - In production defaults to direct OS calls; security/atomicity behavior depends on caller logic.
- **Study notes**:
  - This is a test seam pattern; watch for tests that override these globals and restore them.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/logincreds/provider.go`

- **Purpose**: AWS credentials provider for `aws login` sessions, including refresh-token exchange and cache persistence.
- **Key symbols/config**:
  - `ProviderName = "LoginProvider"`.
  - `TokenAPIClient` interface requires `CreateOAuth2Token`.
  - `Options`: `Client`, `ClientOptions`, `CachedTokenFilepath`, `CredentialSources`.
  - `Retrieve(ctx)` main flow: load token -> validate -> return cached creds if not expired -> refresh with DPoP -> update+save.
  - `toAccessDeniedError` maps specific OAuth error codes to user-facing reauth/permission messages.
- **Dependencies**:
  - AWS core types: `aws.CredentialsProvider`, `aws.Credentials`.
  - Sign-in API: `signin`, `signin/types`.
  - Time source: `sdk.NowTime`.
  - Local helpers from this package: `addSignDPOP`, token load/save/update/validate.
- **Integration role**: Plugged into AWS credential chain to transparently supply and refresh temporary credentials from login cache.
- **Risks**:
  - `saveToken` uses `os.Create` semantics (truncate/overwrite) without atomic rename or fsync; crash can corrupt token file.
  - No file locking; concurrent refreshes can race and overwrite each other.
  - Error mapping only covers `AccessDeniedException` branches explicitly listed.
- **Study notes**:
  - Refresh occurs only when cached access token is expired per `sdk.NowTime`.
  - `ProviderSources()` defaults reporting to `aws.CredentialSourceLogin` if not overridden.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/logincreds/token.go`

- **Purpose**: Token cache path derivation, on-disk token schema, validation, conversion to AWS credentials, and in-memory refresh update.
- **Key symbols/config**:
  - `StandardCachedTokenFilepath(session, dir)` hashes session string with SHA-256 and stores under `~/.aws/login/cache` when `dir` empty.
  - `loginToken` / `loginTokenAccessToken` mirror persisted JSON fields.
  - `Validate()` enforces required fields including `clientId`, `refreshToken`, `dpopKey`.
  - `Credentials()` maps token data into `aws.Credentials`.
  - `Update(out)` pulls refreshed values from `CreateOAuth2TokenOutput` and sets expiry as `Now + ExpiresIn`.
- **Dependencies**:
  - Hash/path/string/time stdlib.
  - AWS internals: `shareddefaults.UserHomeDir`, `sdk.NowTime`.
  - Sign-in output type: `signin.CreateOAuth2TokenOutput`.
- **Integration role**: Central data model shared by provider load/refresh/save and DPoP signing input (`DPOPKey`).
- **Risks**:
  - `Update` dereferences nested pointers from API output; malformed/partial responses could panic.
  - Session hash-based filename hides session name but not directory-level metadata.
- **Study notes**:
  - Cache filename is deterministic per trimmed session name.
  - Expiry is computed locally from `ExpiresIn`, not parsed from server timestamp.

