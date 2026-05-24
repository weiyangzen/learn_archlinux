# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tuf/repository/staging_root.json

Source group: `group-033961-16b37ae7e81c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tuf/repository/root.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tuf/repository/root.json)

- **Purpose:** Vendored TUF `root` metadata for Sigstore production trust bootstrap in `sigstore-go`.
- **Important symbols/configuration:** `spec_version: 1.0`, `version: 13`, `consistent_snapshot: true`, root-level expiry `2026-01-22T13:05:59Z`, root/targets threshold `3-of-5`, snapshot/timestamp threshold `1-of-1`, ECDSA P-256 keys, `x-tuf-on-ci-*` fields (owner, signing/expiry periods, online KMS URI).
- **Dependencies:** TUF metadata verification flow, ECDSA signature verification, canonical JSON handling, and online signer infra for snapshot/timestamp (`gcpkms:` URI).
- **Integration role:** Acts as initial trust anchor for validating subsequent TUF metadata (`timestamp` -> `snapshot` -> `targets`) in Sigstore client update paths.
- **Risks:** Metadata is expired as of **May 24, 2026** (expiry was **January 22, 2026**), which can break strict clients; one signature entry has empty `sig`; one signature keyid (`6f26...`) is not present in current `signed.keys`, which may trigger edge-case handling differences across implementations.
- **Study notes:** Production root is stricter than staging (higher thresholds), and snapshot/timestamp are intentionally online and single-key, concentrating operational/security risk in that key lifecycle.

## FILE: [sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tuf/repository/staging_root.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tuf/repository/staging_root.json)

- **Purpose:** Vendored TUF `root` metadata for Sigstore staging environment.
- **Important symbols/configuration:** `spec_version: 1.0`, `version: 12`, `consistent_snapshot: true`, expiry `2025-12-26T13:27:03Z`, root threshold `2-of-4`, targets threshold `1-of-4`, snapshot/timestamp threshold `1-of-1`, online signer via `gcpkms:` in `c347...`.
- **Dependencies:** Same TUF/ECDSA verification stack as production, with CI metadata hints via `x-tuf-on-ci-*`.
- **Integration role:** Separate trust root for staging repository operations/testing; allows environment isolation from production root keys/policies.
- **Risks:** Metadata is expired as of **May 24, 2026** (expiry was **December 26, 2025**); two root signature entries are blank despite listed root keyids, suggesting partial-signing state or stale vendored metadata; targets threshold `1` is weaker than production and should not be treated as production-equivalent assurance.
- **Study notes:** Clear policy differences from production (lower thresholds, different key set/owners) indicate this file is for non-production trust and should be audited for accidental production usage paths.

