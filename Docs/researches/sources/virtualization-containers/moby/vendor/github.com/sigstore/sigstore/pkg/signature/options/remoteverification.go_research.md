# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/signature/options/remoteverification.go

Source group: `group-033967-0e7660c3a26f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../options/context.go`
- **Purpose:** Adds a functional option to pass `context.Context` into RPC/external-service operations.
- **Important symbols/config:**
  - `RequestContext{ctx context.Context}` stores caller context.
  - `ApplyContext(*context.Context)` overwrites target context.
  - `WithContext(ctx)` constructor.
- **Dependencies:** Go `context` package; local `NoOpOptionImpl` embedding.
- **Integration role:** Lets higher-level signer/verifier/KMS flows inject cancellation/deadline/metadata context through a uniform option interface.
- **Risks:** No nil/zero checks; final value depends on option application order (last writer wins).
- **Study notes:** Check option-reduction/apply loop in parent package to confirm default context and precedence behavior.

## FILE: `.../options/digest.go`
- **Purpose:** Option for supplying a precomputed digest instead of raw message bytes.
- **Important symbols/config:**
  - `RequestDigest{digest []byte}`
  - `ApplyDigest(*[]byte)`
  - `WithDigest([]byte)`
  - Explicit warning about ECDSA verification malleability when digest is externally provided.
- **Dependencies:** Only `NoOpOptionImpl`.
- **Integration role:** Enables advanced/interop paths where hashing is done externally.
- **Risks:** Digest slice is assigned directly (no defensive copy); caller mutation can affect behavior. Security footgun if used without understanding ECDSA implications.
- **Study notes:** Validate call sites enforce compatible hash/signature algorithm assumptions when this option is present.

## FILE: `.../options/doc.go`
- **Purpose:** Package-level doc stub: `options` contains functional options for signer/verifier implementations.
- **Important symbols/config:** None.
- **Dependencies:** None.
- **Integration role:** Documentation anchor for `go doc`/pkg tooling.
- **Risks:** No behavioral logic.
- **Study notes:** Useful starting point, but real contract is in interfaces and `Apply*` methods across files.

## FILE: `.../options/keyversion.go`
- **Purpose:** KMS key-version control and optional capture of which version was actually used.
- **Important symbols/config:**
  - `RequestKeyVersion{keyVersion string}` + `WithKeyVersion(string)`.
  - `RequestKeyVersionUsed{keyVersionUsed *string}` + `ReturnKeyVersionUsed(*string)`.
  - `ApplyKeyVersion(*string)`, `ApplyKeyVersionUsed(**string)`.
- **Dependencies:** `NoOpOptionImpl`.
- **Integration role:** Supports explicit key pinning and post-sign reporting for auditability.
- **Risks:** Indirection via `**string` is easy to misuse; comment says “value of 0 uses latest” but type is `string` (semantic mismatch unless callers pass `"0"` convention).
- **Study notes:** Verify how KMS backends interpret empty string vs `"0"` and how/when `keyVersionUsed` gets populated.

## FILE: `.../options/loadoptions.go`
- **Purpose:** Load-time crypto algorithm configuration for signer/verifier creation.
- **Important symbols/config:**
  - `RequestHash` / `WithHash(crypto.Hash)`.
  - `RequestED25519ph` / `WithED25519ph()`.
  - `RequestPSSOptions` / `WithRSAPSS(*rsa.PSSOptions)`.
  - Note: RSA PSS options’ hash overrides `WithHash`.
- **Dependencies:** `crypto`, `crypto/rsa`, `NoOpOptionImpl`.
- **Integration role:** Central knob set for algorithm selection based on key type and desired signature mode.
- **Risks:** Conflicting options can silently override each other; pointer-based `*rsa.PSSOptions` can be mutated after passing.
- **Study notes:** Confirm precedence rules in loader path, especially when both `WithHash` and `WithRSAPSS` are supplied.

## FILE: `.../options/noop.go`
- **Purpose:** Provides a base struct implementing all option-application methods as no-ops.
- **Important symbols/config:**
  - `NoOpOptionImpl` with `ApplyContext`, `ApplyCryptoSignerOpts`, `ApplyDigest`, `ApplyRand`, `ApplyRemoteVerification`, `ApplyRPCAuthOpts`, `ApplyKeyVersion`, `ApplyKeyVersionUsed`, `ApplyHash`, `ApplyED25519ph`, `ApplyRSAPSS`.
- **Dependencies:** `context`, `crypto`, `crypto/rsa`, `io`, and local `RPCAuth`.
- **Integration role:** Allows concrete option structs to embed this and only override one `Apply*` method while still satisfying broader option interfaces.
- **Risks:** Interface coverage must stay synchronized with package interfaces; missing new `Apply*` methods would break intended polymorphism.
- **Study notes:** If adding new option dimensions, this file is the required compatibility update point.

## FILE: `.../options/rand.go`
- **Purpose:** Option to control entropy source used in signing.
- **Important symbols/config:**
  - `RequestRand{rand io.Reader}`
  - `ApplyRand(*io.Reader)`
  - `WithRand(io.Reader)` defaults nil to `crypto/rand.Reader`.
- **Dependencies:** `crypto/rand`, `io`, `NoOpOptionImpl`.
- **Integration role:** Enables deterministic tests/custom RNG while preserving secure default in production.
- **Risks:** Allowing arbitrary `io.Reader` can weaken security if non-cryptographic source is passed.
- **Study notes:** Check whether call sites expose this option to untrusted input; ensure production paths do not override secure default unintentionally.

## FILE: `.../options/remoteverification.go`
- **Purpose:** Toggle for remote vs local signature verification when backend supports remote verification.
- **Important symbols/config:**
  - `RequestRemoteVerification{remoteVerification bool}`
  - `ApplyRemoteVerification(*bool)`
  - `WithRemoteVerification(bool)`
- **Dependencies:** `NoOpOptionImpl`.
- **Integration role:** Policy switch for deployment models where verification may be delegated to external services.
- **Risks:** Behavior may differ across backends; remote verification can change trust/performance/failure surface.
- **Study notes:** Trace backend implementations to see when this flag is honored vs ignored.

## FILE: `.../options/rpcauth.go`
- **Purpose:** Carries RPC authentication/connection settings as a functional option.
- **Important symbols/config:**
  - `RPCAuth` fields: `Address`, `Path`, `Token`, nested `OIDC`.
  - `RPCAuthOIDC`: `Path`, `Role`, `Token`.
  - `RPCAuthOpts{opts RPCAuth}`, `WithRPCAuthOpts(RPCAuth)`.
  - `ApplyRPCAuthOpts(*RPCAuth)` merges only non-empty fields; sets `OIDC` only when `OIDC.Token` is non-empty.
- **Dependencies:** `NoOpOptionImpl`.
- **Integration role:** Normalizes auth config transfer to remote signer/KMS clients (notably Vault-style flows).
- **Risks:** Partial-merge semantics can leave stale values; cannot update only OIDC path/role without token due to guard condition.
- **Study notes:** Review expected merge contract in callers; may require explicit zeroing/reset before applying options.

## FILE: `.../options/signeropts.go`
- **Purpose:** Sets `crypto.SignerOpts` for sign/verify operations.
- **Important symbols/config:**
  - `RequestCryptoSignerOpts{opts crypto.SignerOpts}`
  - `ApplyCryptoSignerOpts(*crypto.SignerOpts)`
  - `WithCryptoSignerOpts(opts)` defaults nil to `crypto.SHA256`.
- **Dependencies:** `crypto`, `NoOpOptionImpl`.
- **Integration role:** Core hook for selecting hash/signature options in generic Go crypto flows.
- **Risks:** Default SHA-256 may not match all key/policy requirements; option order can override prior settings.
- **Study notes:** Cross-check with digest/hash/load options to understand final effective signer parameters in each backend path.

