# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/keyreadwriter.go

Source group: `group-033785-850bd0861929`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/auth.go`

- **Purpose:** TLS identity extraction + authorization helpers for CA/NodeCA RPCs (direct and manager-forwarded calls).
- **Important symbols/config:**
  - `LocalRequestKey`: context bypass for local in-process requests.
  - `AuthorizeOrgAndRole`, `authorizeOrg`: enforce OU role + organization + blacklist.
  - `AuthorizeForwardedRoleAndOrg`: dual-checks forwarder identity and forwarded identity.
  - `RemoteNodeInfo`, `RemoteNode`: normalized caller identity view (including forwarder).
- **Dependencies:** gRPC `peer`, `credentials.TLSInfo`, gRPC status/codes, Swarm `api.BlacklistedCertificate`, `forward.go` metadata helpers.
- **Integration role:** Primary gate used by certificate issuance paths (`server.go`) to determine renew vs join-token flow and reject unauthorized callers.
- **Risks:**
  - `intersectArrays` is O(n*m); fine for tiny OU lists but naive.
  - `LogTLSState` builds `verifiedChain` but does not log it (commented field), reducing forensic value.
  - Forwarded metadata trust is only safe if forwarder auth checks are always used (as done in server flows).
- **Study notes:** Read with `forward.go` and `server.go:IssueNodeCertificate` to understand direct vs forwarded auth path.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/certificates.go`

- **Purpose:** Core CA/certificate lifecycle logic: root/signer construction, CSR signing, remote issuance, chain validation, root download/create/save.
- **Important symbols/config:**
  - Constants: `DefaultNodeCertExpiration`, `CertBackdate`, rotation range bounds, min expiry.
  - `RootCA` + `LocalSigner`: trust roots, intermediates, signing key/cert.
  - `NewRootCA`, `newLocalSigner`, `ValidateCertChain`: strict cert/key/chain validation.
  - `RequestAndSaveNewCertificates`: retries remote issuance + validates returned cert + optional KEK update.
  - `GetRemoteCA`: TOFU-like fetch with digest verification guard.
- **Dependencies:** CFSSL (`csr/signer/initca/helpers`), gRPC CA APIs, `connectionbroker`, `keyreadwriter`, OpenContainers digest.
- **Integration role:** Foundation for bootstrap, renewal, root rotation transitions, and signing material normalization across managers/workers.
- **Risks:**
  - Heavy reliance on time correctness; skew can still cause temporary failures despite backdating.
  - `allowExpired` logic is complex; subtle validation behavior during historical-chain checks.
  - Network retry loops can delay startup/renewal under unstable control plane.
- **Study notes:** The RootCA comment block is critical; it defines chain invariants used throughout rotation and signing.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/config.go`

- **Purpose:** Security configuration assembly and runtime updates (TLS creds, root CA, join tokens, renewal helpers).
- **Important symbols/config:**
  - Roles/constants: `ManagerRole`, `WorkerRole`, `CARole`, token format params.
  - `SecurityConfig`: mutable root/cert state + client/server mutable creds + watcher queue.
  - `ParseJoinToken`/`GenerateJoinToken`: v1/v2 token parsing/generation with root digest + optional FIPS bit.
  - `CreateSecurityConfig`, `LoadSecurityConfig`, `DownloadRootCA`, `RenewTLSConfigNow`.
  - TLS hardening: `strongTLSCiphers`, TLS1.2 minimum.
- **Dependencies:** `connectionbroker`, `identity`, watch queue/events, cert functions from `certificates.go`.
- **Integration role:** Main node-side orchestrator for bootstrap, TLS credential refresh, and root updates pushed into transport creds.
- **Risks:**
  - Join-token parsing is strict length/base assumptions; malformed legacy/custom tokens fail hard.
  - Renewal path conditionally auto-updates roots only for workers on unknown authority errors.
  - Concurrency correctness depends on lock ordering (`renewalMu` vs `mu`) discipline.
- **Study notes:** Pair with `renewer.go` for scheduler behavior and with `server.go` for cluster-side token/root sources.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/external.go`

- **Purpose:** External CFSSL integration for CSR signing and root cross-signing.
- **Important symbols/config:**
  - `ExternalCA`: mutable URL list + TLS client + intermediates append behavior.
  - `Sign`: tries URLs sequentially with request timeout.
  - `CrossSignRootCA`: builds CSR from existing root key/cert and requests `Profile: "CA"`.
  - `CertificateMaxSize`: response body cap (256KiB).
- **Dependencies:** CFSSL API types/config/signer, `ctxhttp`, Go `http/tls/x509`.
- **Integration role:** Preferred signer in `server.go` when configured; local signer is fallback.
- **Risks:**
  - Sequential URL attempts can increase latency under partial outages.
  - JSON shape assumptions (`result["certificate"]`) make integration brittle to non-CFSSL variants.
  - Non-200 and transport errors wrapped as `recoverableErr`, so failures may persist pending and retry indefinitely.
- **Study notes:** Error typing (`recoverableErr`) directly affects issuance state transitions in `server.go`.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/forward.go`

- **Purpose:** Encode/decode forwarded caller cert identity in gRPC metadata for manager-proxied requests.
- **Important symbols/config:**
  - Metadata keys: `forwarded_cert`, `forwarded_cert_cn`, `forwarded_cert_ou`, `forwarded_cert_org`, `remote_addr`.
  - `WithMetadataForwardTLSInfo`: always sets forwarded marker (even blank identity) to preserve proxy semantics.
  - `isForwardedRequest`, `forwardedTLSInfoFromContext`.
- **Dependencies:** gRPC `metadata`, `peer`; `certSubjectFromContext` from `auth.go`.
- **Integration role:** Enables `AuthorizeForwardedRoleAndOrg` and `RemoteNode` to distinguish direct vs proxied identity.
- **Risks:**
  - If any handler trusts forwarded fields without validating forwarder cert/role, metadata spoofing risk exists.
- **Study notes:** The “blank forwarded metadata” behavior is intentional and security-relevant.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/keyreadwriter.go`

- **Purpose:** Serialized read/write/migration/reencryption of node TLS key+cert files, with optional KEK encryption and custom PEM headers.
- **Important symbols/config:**
  - `KeyReadWriter` with single mutex guarding disk IO + in-memory KEK/header state.
  - `Write`, `Read`, `ViewAndRotateKEK`, `ViewAndUpdateHeaders`, `DowngradeKey`.
  - `KEKData{KEK, Version}`, `versionHeader = "kek-version"`.
  - Temp-file strategy (`.swarm-node.crt` style) to keep keypair consistency.
- **Dependencies:** `keyutils` formatter/encryption detection, `pkcs8`, `ioutils.AtomicWriteFile`, stdlib `pem/x509/tls`.
- **Integration role:** Underpins secure persistence for issuance/renewal flows and manager unlock-key rotations.
- **Risks:**
  - Corrupted/mismatched temp cert/key recovery paths are best-effort; may leave stale temp artifacts.
  - Wrong KEK yields `ErrInvalidKEK`; operationally sensitive during autolock/key rotation events.
  - Header merge excludes encryption headers except where explicitly preserved; custom header schemes must respect this.
- **Study notes:** Locking and atomic write order are central to crash-consistency guarantees.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/reconciler.go`

- **Purpose:** Root-rotation convergence controller: tracks nodes not yet reissued by target issuer and batches rotation requests.
- **Important symbols/config:**
  - `rootRotationReconciler` state: `currentIssuer`, `unconvergedNodes`, loop cancel/wg.
  - `IssuerFromAPIRootCA`, `hasIssuer`.
  - Batch cap `IssuanceStateRotateMaxBatchSize = 30`.
  - `finishRootRotation`: commits final root + regenerates join tokens when converged.
- **Dependencies:** store watchers/transactions, equality helpers, CA constructors/token generation.
- **Integration role:** Called from `server.go` cluster/node event loop to drive controlled rotation completion.
- **Risks:**
  - Eventual consistency design tolerates sequence conflicts, but long-lived churn can delay convergence.
  - If cluster root changes mid-loop, `errRootRotationChanged` aborts current loop and requires new cycle.
- **Study notes:** This is control-plane reconciliation logic, not cryptographic validation logic.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/renewer.go`

- **Purpose:** Background scheduler for node TLS renewal (automatic + forced), with expiry-aware jitter and exponential backoff.
- **Important symbols/config:**
  - `TLSRenewer` (`Renew()`, `Start()`, `SetExpectedRole()`).
  - `RenewTLSExponentialBackoff`: 5s base/factor, max 1h.
  - Uses `calculateRandomExpiry` (50–80% validity window) via `config.go`.
- **Dependencies:** `SecurityConfig`, `connectionbroker`, `RenewTLSConfigNow`, docker go-events backoff.
- **Integration role:** Maintains cert freshness and handles role-transition retries until issued role matches expected.
- **Risks:**
  - On persistent CA/auth failures, loop retries indefinitely (intended), potentially masking long outages unless monitored.
  - Forced renewal role mismatch keeps retrying and may delay steady state during orchestration changes.
- **Study notes:** Update channel returns `CertificateUpdate{Role,Err}`; consumers should treat errors as transient unless persistent.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/server.go`

- **Purpose:** gRPC CA/NodeCA server: join/renew gatekeeping, CSR signing, root/join-token updates, rotation reconciliation.
- **Important symbols/config:**
  - `Server` core fields: `localRootCA`, `externalCA`, `pending`, `joinTokens`, caches + locks.
  - RPCs: `IssueNodeCertificate`, `NodeCertificateStatus`, `GetRootCACertificate`, `GetUnlockKey`.
  - Control loops: `Run`, `evaluateAndSignNodeCert`, `signNodeCert`, root updater integration.
  - `RootCAFromAPI`: builds signer view from stable root or rotation state.
- **Dependencies:** store/watch APIs, auth helpers (`AuthorizeForwardedRoleAndOrg`), external/local signer paths, reconciliation module.
- **Integration role:** Central certificate authority engine for Swarm node lifecycle.
- **Risks:**
  - `pending` map is mutated/read from loop paths without its own lock (assumes single Run goroutine access; fragile if future concurrency changes).
  - Recoverable signer errors keep certs pending; large pending sets depend on ticker retries.
  - Join-token checks are constant-time compare (good), but token cache freshness depends on `UpdateRootCA` processing.
- **Study notes:** Read `IssueNodeCertificate` carefully: it defines the authoritative branch between authenticated renewals and token-based joins.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/transport.go`

- **Purpose:** Mutable gRPC TLS transport credentials that can hot-swap TLS configs/certs without restarting components.
- **Important symbols/config:**
  - `MutableTLSCreds` with lock-protected `*tls.Config` + cached cert subject.
  - `loadNewTLSConfig`, `Config`, identity helpers `Role/Organization/NodeID`.
  - `NewMutableTLS` enforces cert presence and subject fields; sets ALPN `h2`.
- **Dependencies:** Go `tls/x509`, gRPC `credentials`.
- **Integration role:** Used by `SecurityConfig` to atomically rotate client/server TLS creds after cert/root updates.
- **Risks:**
  - `ClientHandshake` mutates `ServerName` in shared config during dialing; lock limits races but config mutability is subtle.
  - `Role()/Organization()` index first element directly; safety relies on prior validation invariants.
- **Study notes:** Subject validation in `GetAndValidateCertificateSubject` is the guardrail that makes identity getters safe.

