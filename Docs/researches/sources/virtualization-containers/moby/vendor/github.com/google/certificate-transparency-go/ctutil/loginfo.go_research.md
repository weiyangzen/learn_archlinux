# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/ctutil/loginfo.go

Source group: `group-033418-097fa2af1af3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/ctutil/ctutil.go`

**Purpose**
- Utility layer for Certificate Transparency (CT) leaf-hash computation and SCT signature verification.
- Normalizes handling across three certificate cases: plain X.509, precertificate, and cert with embedded SCT.

**Important symbols / behavior**
- `LeafHashB64(...)`: wraps `LeafHash`, returns Base64 leaf hash for CT `get-proof-by-hash`.
- `LeafHash(...)`: builds a `ct.MerkleTreeLeaf` via `createLeaf`, then hashes with `ct.LeafHashForLeaf`.
- `VerifySCT(...)`: creates `ct.SignatureVerifier` from a public key, then delegates to `VerifySCTWithVerifier`.
- `VerifySCTWithVerifier(...)`: verifies SCT signature against a constructed `ct.LogEntry`.
- `createLeaf(...)`: central decision point:
  - validates `chain` and `sct`
  - optional embedded-SCT presence check via `ContainsSCT`
  - selects `ct.X509LogEntryType` vs `ct.PrecertLogEntryType`
  - uses `ct.MerkleTreeLeafForEmbeddedSCT` or `ct.MerkleTreeLeafFromChain`
- `ContainsSCT(...)`: marshals SCT with CT TLS encoding and byte-compares with certificate SCT list entries.

**Dependencies**
- CT core/types: `github.com/google/certificate-transparency-go` (`ct`)
- CT TLS marshaling: `.../tls`
- X.509 model: `.../x509`
- Go crypto/base64/sha256 primitives.

**Integration role**
- Reusable building block for any component that must:
  - derive deterministic CT leaf hashes from cert/SCT inputs
  - verify SCT signatures using log public keys/verifiers.
- Upstream functions in `loginfo.go` use similar primitives for inclusion proof checks.

**Risks / edge cases**
- `ContainsSCT(nil, ...)` and `ContainsSCT(..., nil)` return `(false, nil)`, which may mask caller mistakes.
- Embedded mode assumes correct chain shape (issuer required); failures are deferred to CT helper calls.
- Function docs explicitly note `LeafHash` does **not** verify SCT validity; misuse could treat computed hash as trust signal.
- SCT matching is strict byte equality on TLS-marshaled form; canonicalization differences would fail match.

**Study notes**
- Understand RFC6962 leaf construction differences between X.509 and precert entries.
- Trace how SCT timestamp is injected into leaf before hashing/signature verification.

---

## `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/ctutil/loginfo.go`

**Purpose**
- Encapsulates per-log CT verification state and operations:
  - log client + verifier setup from log list metadata
  - SCT signature verification
  - inclusion proof verification against current/specified STH.

**Important symbols / configuration**
- `type LogInfo`: `Description`, `Client`, `MMD`, `Verifier`, `PublicKey`, plus mutex-protected `lastSTH`.
- `NewLogInfo(...)`:
  - normalizes log URL to `https://`
  - creates CT client with `jsonclient.Options{PublicKeyDER: log.Key, UserAgent: "ct-go-logclient"}`
- `newLogInfo(...)`: parses PKIX pubkey and builds `ct.SignatureVerifier`; converts `log.MMD` seconds to `time.Duration`.
- `type LogInfoByHash map[[sha256.Size]byte]*LogInfo` and `LogInfoByKeyHash(...)`:
  - indexes logs by SHA-256 of public key bytes.
- `LastSTH` / `SetSTH`: synchronized accessor/mutator for cached STH.
- `VerifySCTSignature(...)`: rewrites leaf timestamp to SCT timestamp, then verifies SCT signature.
- Inclusion APIs:
  - `VerifyInclusionLatest`: uses cached STH or fetches once.
  - `VerifyInclusion`: always fetches latest STH.
  - `VerifyInclusionAt`: computes leaf hash, fetches proof (`GetProofByHash`), verifies via `proof.VerifyInclusion(rfc6962.DefaultHasher, ...)`.

**Dependencies**
- CT client stack: `client`, `jsonclient`, `loglist3`
- CT crypto/types: `ct`, `x509`
- Merkle proof verification: `github.com/transparency-dev/merkle/proof`, `.../rfc6962`
- Concurrency/time/network: `sync`, `context`, `net/http`, `time`.

**Integration role**
- Acts as a runtime bridge between static log-list metadata and active CT proof verification workflows.
- Designed for higher-level scanners/validators that need per-log verification and optional STH caching.

**Risks / edge cases**
- `LastSTH()` returns pointer directly; external mutation could bypass lock discipline.
- `VerifyInclusionLatest` may use stale cached STH; no freshness/MMD enforcement logic despite storing `MMD`.
- `logInfoByKeyHash` overwrites map entries if duplicate key hashes appear in input list.
- All inclusion checks depend on successful remote log calls (`GetSTH`, `GetProofByHash`), so network/log availability is a hard dependency.

**Study notes**
- Distinguish trust checks:
  - SCT signature validity (`VerifySCTSignature`)
  - append-only inclusion at a specific tree size/root (`VerifyInclusionAt`).
- Review how `treeSize` and `rootHash` are supplied to understand time-of-check guarantees.

