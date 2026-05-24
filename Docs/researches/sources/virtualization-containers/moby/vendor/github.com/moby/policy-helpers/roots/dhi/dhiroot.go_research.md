# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/dhi/dhiroot.go

Source group: `group-033759-9b349696a019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/dhi/dhi.pub`

- **Purpose**: Embedded trust anchor public key (PEM-encoded EC key) used by DHI root helper code to verify signatures.
- **Important symbols/configuration**: Contains one `BEGIN PUBLIC KEY` block; key material appears to be P-256/SPKI-formatted PEM consumed by Sigstore cryptoutils.
- **Dependencies**: Not executable itself; loaded via Go `//go:embed` in `dhiroot.go`.
- **Integration role**: Acts as the static root of trust for DHI verification path. Any artifact/signature verification routed through `dhiVerifier` ultimately depends on this key.
- **Risks**: Hardcoded key can become stale on upstream key rotation; compromise or incorrect replacement of this file would silently alter trust decisions.
- **Study notes**: Track upstream key-rotation policy and release notes; compare this PEM against upstream canonical source during vendor updates.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/dhi/dhiroot.go`

- **Purpose**: Builds a `root.TrustedMaterial` wrapper that adds DHI signature verification while delegating transparency/timestamp trust data to an existing Fulcio trusted root.
- **Important symbols/configuration**:
- `pubkeyPEM` via `//go:embed dhi.pub` injects static public key.
- `dhiEpoch = 1743595200` (`2025-04-02`) gates key validity start time.
- `TrustedRoot(fulcioTrustedRoot)` constructs verifier and returns `dhiTrustedMaterial`.
- `dhiTrustedMaterial` implements `root.TrustedMaterial`.
- `dhiVerifier.ValidAtTime` enforces `t.Unix() >= dhiEpoch`.
- **Dependencies**:
- `github.com/sigstore/sigstore/pkg/cryptoutils` for PEM parsing.
- `github.com/sigstore/sigstore/pkg/signature` for verifier creation.
- `github.com/sigstore/sigstore-go/pkg/root` for trust-material interfaces/types.
- `github.com/pkg/errors` for wrapped error context.
- **Integration role**:
- Supplies DHI public key verifier via `PublicKeyVerifier`.
- Reuses Fulcio root’s `TimestampingAuthorities()` and `RekorLogs()`.
- Explicitly disables `FulcioCertificateAuthorities()` and `CTLogs()` by returning `nil`, indicating this trust material is for key-based verification path rather than cert-chain/CT-based validation.
- **Risks**:
- Epoch-gating may reject legitimate historical signatures before `2025-04-02`, and will require maintenance if policy dates change.
- Hardcoded key + comment (“may need update if key rotation occurs”) means operational dependence on timely vendor refresh.
- Returning `nil` for Fulcio CAs/CT logs may surprise callers expecting full trust surfaces from `root.TrustedMaterial`.
- **Study notes**:
- Verify expected caller behavior when `FulcioCertificateAuthorities`/`CTLogs` are `nil`.
- Confirm whether `PublicKeyVerifier(_ string)` intentionally ignores key hint/ID.
- Check upstream tests around epoch boundary and rotation handling to understand intended trust semantics.

