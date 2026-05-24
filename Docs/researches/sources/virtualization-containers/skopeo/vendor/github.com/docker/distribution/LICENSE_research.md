# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/LICENSE

Source group: `group-037289-64181b5fe7fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/distribution/LICENSE`

### Purpose
Defines the third-party licensing terms for vendored `github.com/docker/distribution` code, using Apache License 2.0. This governs reuse, modification, redistribution, contribution handling, patent grants, and liability disclaimers.

### Important symbols / configuration
No code symbols or runtime configuration. Key legal constructs in this file:
- Definitions: `Work`, `Derivative Works`, `Contribution`, `Contributor`, `Source`, `Object`, `Legal Entity`.
- Grants:
  - Copyright license (broad, perpetual).
  - Patent license (with termination on patent litigation).
- Redistribution conditions:
  - Include license copy.
  - Mark modified files.
  - Retain attribution/copyright/patent/trademark notices.
  - Propagate `NOTICE` content when applicable.
- Warranty/liability:
  - Provided “AS IS”.
  - Broad limitation of liability.
- Trademark restriction:
  - No implied trademark rights beyond descriptive use.

### Dependencies
- Legally depends on presence/handling of accompanying attribution artifacts (notably `NOTICE` if included in the upstream distribution).
- No build/runtime/package dependency impact directly.

### Integration role
Acts as compliance metadata for vendored dependency distribution. It is part of the repository’s third-party license chain and must travel with redistributed source/object artifacts that include this vendored component.

### Risks
- Compliance risk if redistribution omits required license/notice text or modification markings.
- Patent posture risk if patent litigation is initiated, due to explicit patent-license termination clause.
- Process risk if downstream packaging strips legal files from vendor trees.

### Study notes
- Treat as canonical Apache-2.0 text; do not edit except for legal/packaging intent.
- For audits, verify whether a corresponding `NOTICE` file exists in this vendored subtree and ensure redistribution pipeline preserves required legal files.
- Map this file into SBOM/license-report tooling as `Apache-2.0` for `github.com/docker/distribution` vendored content.

