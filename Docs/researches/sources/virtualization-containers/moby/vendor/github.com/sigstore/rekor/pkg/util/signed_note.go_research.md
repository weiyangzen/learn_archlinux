# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/util/signed_note.go

Source group: `group-033952-7d7abeba635f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/util/checkpoint.go`

- **Purpose:** Defines Rekor checkpoint payload format (origin, tree size, root hash), parsing/serialization, and wrapping as a signed note.
- **Important symbols/config:**
  - `Checkpoint{Origin, Size, Hash, OtherContent}`: core log commitment structure.
  - `Checkpoint.String` / `MarshalCheckpoint`: canonical text form (`origin\nsize\nbase64hash\n...`).
  - `UnmarshalCheckpoint`: parses only checkpoint body and stops at first empty line (intentionally discards trailing signature material).
  - `SignedCheckpoint`: composition of `Checkpoint` + `SignedNote`.
  - `CreateAndSignCheckpoint(...)`: builds origin as `"<hostname> - <treeID>"`, signs via sigstore signer with `options.WithContext(ctx)`.
  - Validators: `CheckpointValidator`, `SignedCheckpointValidator`.
- **Dependencies:**
  - Standard libs: `bytes`, `encoding/base64`, `strconv`, `strings`, `context`, etc.
  - Internal coupling: `SignedNote` type from `signed_note.go`.
  - External: `github.com/sigstore/sigstore/pkg/signature` + `options`.
- **Integration role:** Utility boundary between transparency-log state (tree size/hash) and signed-note distribution/verification format.
- **Risks:**
  - No semantic checks on hash length/algorithm; only base64 decode success.
  - `UnmarshalCheckpoint` requires newline shape (`len(split)>=4`), so non-canonical formatting can fail.
  - `Origin` formatting is free-form string; parsing consistency depends on producers.
- **Study notes:**
  - Implementation is aligned to transparency-dev checkpoint conventions.
  - `SignedCheckpoint.UnmarshalText` parses signed note first, then checkpoint payload from `Note`.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/util/fetch.go`

- **Purpose:** Returns an `io.ReadCloser` from either remote URL (`GET`) or in-memory bytes.
- **Important symbols/config:**
  - `FileOrURLReadCloser(ctx, url, content)`:
    - If `url != ""`: HTTP client with fixed `30s` timeout, context-aware request.
    - Accepts only `2xx`; otherwise returns formatted fetch error.
    - Else wraps `content` using `io.NopCloser(bytes.NewReader(...))`.
- **Dependencies:** `net/http`, `context`, `io`, `time`, `bytes`.
- **Integration role:** Shared artifact-ingestion helper for client/CLI-style flows where data may be inline or URL-hosted.
- **Risks:**
  - Explicit SSRF warning in comment; unsafe for server-request paths.
  - On non-2xx, response body is not closed before return (potential resource leak).
  - No size limits/content-type checks; caller must enforce policy.
- **Study notes:**
  - Caller must always close returned reader.
  - Security posture depends on call-site trust boundaries.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/util/sha.go`

- **Purpose:** Normalizes hash strings with/without `sha*:` prefix and infers `crypto.Hash`.
- **Important symbols/config:**
  - `PrefixSHA(sha string)`: adds prefix based on raw string length (40/64/96/128 => SHA1/256/384/512).
  - `UnprefixSHA(sha string) (crypto.Hash, string)`:
    - Handles explicit prefixes (`sha1`, `sha256`, `sha384`, `sha512`).
    - Falls back to length-based inference if no prefix.
    - Invalid input => `crypto.Hash(0), ""`.
- **Dependencies:** `crypto`, `strings`, `fmt`.
- **Integration role:** Bridges inconsistent digest representations across APIs/storage.
- **Risks:**
  - No hex validation; inference is length-only.
  - Inputs with unexpected colon structure (`a:b:c`) are treated as invalid implicitly.
  - SHA-1 is accepted (legacy compatibility vs stronger-hash preference).
- **Study notes:**
  - `PrefixSHA` preserves already-prefixed values exactly.
  - Unknown lengths return original string with empty prefix (effectively unchanged).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/util/signed_note.go`

- **Purpose:** Implements textual signed-note format: signing, parsing, serialization, and signature verification.
- **Important symbols/config:**
  - `SignedNote{Note, Signatures}` where signatures are `x/mod/sumdb/note.Signature`.
  - `Sign(identity, signer, opts)`:
    - Signs raw `Note`.
    - Computes key hint (`uint32` from first 4 bytes of SHA-256 of PKIX public key).
    - Appends signature metadata.
  - `Verify(verifier)`:
    - Computes message SHA-256 digest for RSA/ECDSA via `options.WithDigest`.
    - Uses raw message verify for Ed25519.
  - `String`/`MarshalText`: emits note text + blank line + signature lines (`— name base64(hashHint||sig)`).
  - `UnmarshalText`: parses format but **does not cryptographically verify** signatures.
  - `getPublicKeyHash`: PKIX marshal + SHA-256 + big-endian uint32 hint.
- **Dependencies:**
  - Crypto stack: RSA/ECDSA/Ed25519, SHA-256, X.509.
  - External sig abstractions: `github.com/sigstore/sigstore/pkg/signature`, `options`.
  - Format type: `golang.org/x/mod/sumdb/note`.
- **Integration role:** Core signing container used by `SignedCheckpoint` and likely other Rekor note-bearing artifacts.
- **Risks:**
  - `Verify` comment says “one of the signatures”, but implementation effectively requires every parsed signature to match verifier key hash and verify; mixed-signature bundles will fail early.
  - `UnmarshalText` uses `%s` for signer name; whitespace in names is unsupported.
  - Parsing success != trust; callers must invoke `Verify`.
- **Study notes:**
  - Uses Unicode em dash (`\u2014`) as required signature-line marker.
  - Signature block must be separated from note by a blank line and end with trailing newline.

