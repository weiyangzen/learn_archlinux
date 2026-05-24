# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/gitsign/gitsign.go

Source group: `group-033667-63c052abfe4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/gitsign/gitsign.go`

**Purpose**
- Provides signature parsing and verification for Git objects in BuildKit’s vendored git utilities.
- Supports two detached signature formats: armored PGP and SSH signature PEM (`BEGIN SSH SIGNATURE`).

**Important symbols / configuration**
- `type Signature`:
  - `PGPSignature *packet.Signature`
  - `SSHSignature *sshsig.Signature`
  - Acts as a tagged container: only one field is expected to be set.
- `VerifySignature(obj, pubKeyData, policy)`:
  - Entry point.
  - Fails if `obj.Signature` is empty.
  - Parses signature format, then dispatches to PGP or SSH verification path.
- `verifyPGPSignature(...)`:
  - Uses `pgpsign.VerifyArmoredDetachedSignature` over `obj.SignedData` and `obj.Signature`.
  - Accepts `policy *pgpsign.VerifyPolicy` for verification rules.
- `verifySSHSignature(...)`:
  - Enforces SSH signature constraints:
    - `sig.Version == 1`
    - hash algorithm in `{SHA256, SHA512}`
    - `sig.Namespace == "git"`
  - Parses authorized key via `ssh.ParseAuthorizedKey(pubKeyData)`.
  - Verifies with `sshsig.Verify(...)` using signature-declared hash/namespace.
- `ParseSignature(data)` + `parseSignatureBlock(data)`:
  - Format detection by PEM header prefix.
  - PGP parsed via `pgpsign.ParseArmoredDetachedSignature`.
  - SSH parsed by PEM decode then `sshsig.ParseSignature`.

**Dependencies**
- Internal:
  - `gitobject.GitObject` (requires `Signature` and `SignedData` fields).
  - `pgpsign` utility package and `VerifyPolicy`.
- External:
  - `github.com/ProtonMail/go-crypto/openpgp/packet` (PGP signature type)
  - `github.com/hiddeco/sshsig` (SSH signature parse/verify)
  - `golang.org/x/crypto/ssh` (authorized key parsing)
  - `github.com/pkg/errors` (wrapped errors)

**Integration role**
- Sits at trust-validation boundary for signed git metadata/content in BuildKit git flows.
- Normalizes two signing ecosystems (PGP + SSH) behind one API, letting upstream callers provide key bytes and optional PGP policy.

**Risks / edge cases**
- Format detection relies on exact string prefix; leading whitespace/newlines can cause “invalid signature format”.
- `VerifySignature` assumes parseable signature directly from `obj.Signature`; malformed mixed content fails early.
- SSH verification trusts signature-declared hash (after allowlist check), not caller-selected hash.
- Public key parsing expects authorized-key format; other encodings will fail.
- No explicit checks here for signer identity/trust model beyond cryptographic validity (delegated partly to PGP policy).

**Study notes**
- Good file to trace when debugging “object is signed but verification fails”: inspect `obj.SignedData`, `obj.Signature`, and key encoding first.
- Compare caller behavior around `pgpsign.VerifyPolicy` to understand trust guarantees for PGP path.
- If extending formats (e.g., minisign/X.509), `ParseSignature`/dispatch is the primary insertion point.

