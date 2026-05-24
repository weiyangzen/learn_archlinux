# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/LICENSE

Source group: `group-034062-04be7907ef20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/LICENSE`

- **Purpose**: Declares the licensing model for vendored `zmap/zcrypto` code inside Moby, including a mixed-license breakdown rather than a single uniform license.
- **Important symbols/configuration**: No code symbols; key legal mappings are:
  - University of Michigan original ZCrypto: **Apache-2.0**
  - Google-authored/fork-maintained files: **ISC**
  - `util/isURL.go` (from `asaskevich/govalidator`): **MIT**
  - Full license texts for all three are embedded in this file.
- **Dependencies / provenance cues**:
  - Mentions forks of Go standard library packages.
  - Mentions BoringSSL test runner-derived code.
  - Explicit third-party attribution for `govalidator` URL utility.
- **Integration role in repository**:
  - Acts as the authoritative compliance artifact for this vendored subtree under `vendor/`.
  - Supports downstream redistribution by providing required license text and attribution context in one place.
- **Risks / compliance concerns**:
  - Mixed-license subtree increases chance of incorrect blanket attribution if consumers assume all files are Apache-2.0.
  - Apache-2.0 redistribution conditions (including retaining notices and handling `NOTICE` when present) must be respected in derivative distributions.
  - File-level origin tracking is required to correctly apply ISC/MIT vs Apache obligations.
- **Study notes**:
  - Treat this as a **license map + full texts** document.
  - For audits, pair it with per-file headers in the vendored source to confirm which files are Google/MIT exceptions.
  - Key practical takeaway: this subtree is permissive-licensed overall, but not license-uniform.

