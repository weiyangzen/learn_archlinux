# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/timestamp.json

Source group: `group-033760-937e18185852`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/root.json`

- **Purpose**: Bootstrap trust anchor for this TUF repository (`_type: root`), defining root/targets/snapshot/timestamp keys, thresholds, and policy knobs.
- **Important symbols/config**:
  - `spec_version: "1.0"`, `version: 14`, `consistent_snapshot: true`.
  - Root/targets use 5 ECDSA keys with `threshold: 3` (multi-party signing).
  - Snapshot/timestamp use a single online key `0c8743...` with `threshold: 1`.
  - Custom `x-tuf-on-ci-*` fields define signing/expiry cadence.
  - One listed root signature is empty (`keyid 22f4ca...`), but threshold can still be met by others.
- **Dependencies**: Governs validation of `timestamp.json`, `snapshot.json`, and `targets.json`; depends on TUF client support plus custom `x-tuf-on-ci-*` extensions being non-breaking.
- **Integration role**: This is the pinned trust root vendored into `policy-helpers`, used to verify subsequent metadata before consuming Sigstore-related targets.
- **Risks**:
  - `expires: 2026-06-22T13:27:01Z` is near-term from current date (May 24, 2026).
  - Empty signature entries can be operationally confusing (even if threshold-valid).
  - Single online key for timestamp/snapshot is a concentration-of-risk point.
- **Study notes**: Verify client behavior for custom fields and confirm whether key ownership metadata (`x-tuf-on-ci-keyowner`) is informational only.

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/snapshot.json`

- **Purpose**: Snapshot metadata (`_type: snapshot`) pinning versions/hashes/lengths of top-level and delegated metadata files.
- **Important symbols/config**:
  - Signed by online key `0c8743...`.
  - `version: 164`, `expires: 2036-05-04T09:04:05Z`.
  - `meta` includes `targets.json`, delegated `registry.npmjs.org.json`, plus `rekor.json`, `revocation.json`, `staging.json`, `root.json`.
- **Dependencies**: Must match `timestamp.json`’s referenced snapshot version and hash/length checks in client update flow.
- **Integration role**: Prevents mix-and-match metadata attacks by pinning exact metadata set consumed after timestamp verification.
- **Risks**:
  - Very long expiry window (2036) increases stale-metadata exposure if timestamp freshness fails.
  - Apparent `meta.root.json.version: 2` vs local root `version: 14` should be validated (could be expected in this repo layout, but is a potential consistency red flag).
- **Study notes**: Confirm whether listed `root.json` in `meta` refers to top-level rotating root or a separate metadata track used by this policy set.

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/targets.json`

- **Purpose**: Targets metadata defining trusted artifacts (Sigstore keys/certs/configs) plus delegation policy.
- **Important symbols/config**:
  - `_type: targets`, `version: 13`, `expires: 2035-09-29T08:18:33Z`.
  - Root-style 5-key signer set with `threshold: 3`; one signature is empty (`a687e5...`).
  - Delegation: terminating role `registry.npmjs.org` with dedicated key `5e3a40...` (Azure KMS URI), `threshold: 1`, `paths: ["registry.npmjs.org/*"]`.
  - Targets include `rekor.pub`, `fulcio*.crt.pem`, `trusted_root.json`, signing configs, each with hash/length; some include `custom.sigstore` status/usage.
- **Dependencies**: Consumed after root/timestamp/snapshot checks; delegated metadata (`registry.npmjs.org.json`) must satisfy declared path+key rules.
- **Integration role**: Supplies actual trust material used by policy helpers for Sigstore verification decisions.
- **Risks**:
  - Long expiry period can hide stale trust data if freshness controls fail upstream.
  - Contains `status: "Expired"` for `fulcio.crt.pem`; client logic must correctly ignore/de-prioritize deprecated entries.
  - Delegation is terminating, so path policy mistakes can block fallback resolution.
- **Study notes**: Map each target file to the exact verifier code path (Fulcio cert chain, Rekor key, trusted root loader) to assess blast radius of bad metadata.

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/tuf-root/timestamp.json`

- **Purpose**: Freshness metadata (`_type: timestamp`) pointing clients to latest snapshot version.
- **Important symbols/config**:
  - Signed by online key `0c8743...`.
  - `version: 668`.
  - `meta.snapshot.json.version: 164`.
  - `expires: 2026-05-14T09:04:06Z`.
- **Dependencies**: First online-verified step in TUF update sequence; gates acceptance of snapshot/targets.
- **Integration role**: Anti-freeze control for vendored root pipeline; ensures clients don’t trust old snapshot indefinitely.
- **Risks**:
  - **Expired as of May 24, 2026** (10 days past expiry). Strict TUF clients should reject updates from this metadata set.
  - Single-key signing means timestamp key compromise directly impacts freshness guarantees.
- **Study notes**: Check how `policy-helpers` handles expired timestamp in vendored/offline scenarios; behavior here determines whether this is a hard failure or tolerated fallback.

