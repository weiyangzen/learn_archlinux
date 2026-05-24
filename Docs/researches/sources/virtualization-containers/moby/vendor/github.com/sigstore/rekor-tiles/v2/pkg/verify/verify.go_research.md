# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/verify/verify.go

Source group: `group-033933-6d318798fe86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/verify/verify.go`

**Purpose**  
Provides verification helpers for Rekor transparency-log artifacts: checkpoint signature validation, entry inclusion proof validation, and log consistency proof validation. It is a thin orchestration layer over Merkle-proof and signed-note libraries.

**Important symbols / configuration**
- `VerifyInclusionProof(entry, cp)`  
  Computes RFC6962 leaf hash from `entry.CanonicalizedBody`, safely converts `entry.LogIndex` via `safeint.NewSafeInt64`, then verifies inclusion with `proof.VerifyInclusion`.
- `VerifyCheckpoint(unverifiedCp, verifier)`  
  Parses and verifies a checkpoint envelope signature via `f_log.ParseCheckpoint` and primary verifier identity (`verifier.Name()`).
- `VerifyWitnessedCheckpoint(unverifiedCp, verifier, otherVerifiers...)`  
  Same as above but also validates witness co-signatures; returns parsed `Note` with verified signatures.
- `VerifyLogEntry(entry, verifier)`  
  End-to-end entry check: checkpoint signature first, then inclusion proof.
- `VerifyConsistencyProof(...)`  
  Verifies latest checkpoint signature, then Merkle consistency between `(oldSize, oldRootHash)` and new checkpoint root/size.
- `VerifyConsistencyProofWithCheckpoints(...)`  
  Convenience wrapper that verifies both old/new checkpoints and then consistency.
- Hashing/proof behavior is fixed to `rfc6962.DefaultHasher`.

**Dependencies**
- Rekor protobuf types: `github.com/sigstore/protobuf-specs/.../rekor/v1`
- Integer safety guard: `github.com/sigstore/rekor-tiles/v2/internal/safeint`
- Checkpoint parsing/signature verification: `github.com/transparency-dev/formats/log`
- Merkle verification: `github.com/transparency-dev/merkle/proof`, `.../rfc6962`
- Signed-note verifier interface: `golang.org/x/mod/sumdb/note`

**Integration role**
- Acts as a reusable verification API likely consumed by clients/monitors/witnesses interacting with Rekor tiles.
- Separates “authenticity of checkpoint” from “cryptographic proof validity,” then composes both in higher-level helpers.

**Risks / edge cases**
- `VerifyInclusionProof` trusts `entry.InclusionProof.Hashes` and `cp.Size` shape; malformed/empty proofs are delegated to underlying proof library errors.
- `LogIndex` conversion is guarded, but callers must ensure semantic consistency between entry data and checkpoint provenance.
- Error wrapping in checkpoint functions uses `%v` (not `%w`), reducing downstream error unwrapping.
- `VerifyConsistencyProof` verifies only new checkpoint signature; old checkpoint authenticity is caller responsibility unless using `...WithCheckpoints`.

**Study notes**
- Read `f_log.ParseCheckpoint` behavior to understand required note format and multi-signer verification semantics.
- Confirm expected witness policy (how many/which `otherVerifiers` are required) is enforced by caller logic, not this file.
- Track how Rekor entry `CanonicalizedBody` is produced upstream; inclusion validity depends on exact canonicalization bytes.

