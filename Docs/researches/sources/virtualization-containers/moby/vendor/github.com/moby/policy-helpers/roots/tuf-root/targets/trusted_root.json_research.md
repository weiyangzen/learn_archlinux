# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/targets/trusted_root.json

Source group: `group-033761-bd9e37d155fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/targets/trusted_root.json`

### Purpose
Defines the Sigstore trusted root bundle (JSON, media type `application/vnd.dev.sigstore.trustedroot+json;version=0.1`) vendored into Moby via `policy-helpers`.  
It is a trust anchor set for verifying transparency logs, Fulcio-issued cert chains, CT logs, and timestamp authority material.

### Important Symbols / Configuration
- `mediaType`: schema/version discriminator for trusted-root parsing.
- `tlogs[]`: Rekor log definitions.
  - Includes legacy `https://rekor.sigstore.dev` (ECDSA P-256 key) and newer `https://log2025-1.rekor.sigstore.dev` (Ed25519 key).
  - Each entry binds `baseUrl`, `hashAlgorithm`, `publicKey`, and `logId.keyId`.
- `certificateAuthorities[]`: Fulcio CA identities and cert chains.
  - Contains an older root/intermediate set with an explicit `validFor.end` (2022-12-31) and a newer chain without end date.
- `ctlogs[]`: Sigstore CT log keys/endpoints (`/test`, `/2022`) with validity windows.
- `timestampAuthorities[]`: Sigstore TSA endpoint and cert chain (`https://timestamp.sigstore.dev/api/v1/timestamp`), with start date in 2025.

### Dependencies
- Consumed by code that understands Sigstore trusted-root schema and validates:
  - key formats (`PKIX_ECDSA_P256_SHA_256`, `PKIX_ED25519`)
  - cert chains (X.509 parsing)
  - hash algorithm identifiers (`SHA2_256`)
  - validity windows (`validFor.start`/`end`)
- Operationally depends on remote services named in `baseUrl`/`uri` being reachable and consistent with listed keys.

### Integration Role
- Sits under `tuf-root/targets/`, indicating it is a TUF-distributed target artifact used to bootstrap/update Sigstore trust material.
- As a vendored file in Moby, it pins trust state at vendor-update time; runtime verification behavior is constrained by this snapshot.

### Risks
- Staleness risk: new key rotations/log migrations require repository/vendor updates; otherwise verification can fail for newer signatures.
- Expiry/window handling risk: old CA/CT entries include end dates; incorrect verifier logic could reject historical artifacts or accept invalid windows.
- Mixed-era key set (legacy + rotated logs) increases parser/selection complexity.
- Hardcoded service URLs mean service relocation/outage impacts verification unless updated.

### Study Notes
- Trace where this JSON is loaded and how entries are selected by time/log ID.
- Confirm verifier behavior for:
  - expired-but-historical chains
  - Ed25519 vs ECDSA key handling
  - multiple tlog/ctlog candidates
- Review update workflow for this vendored trusted root (how and when it is refreshed during dependency bumps).

