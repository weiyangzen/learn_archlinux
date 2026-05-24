# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/docker-image-spec/LICENSE

Source group: `group-037336-f27689950d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/docker-image-spec/LICENSE`

### Purpose
Apache License 2.0 text governing use, modification, redistribution, patent grants, and liability disclaimers for this vendored `docker-image-spec` component.

### Important symbols / configuration
No executable symbols or runtime configuration. Key legal constructs:
- Definitions (`License`, `Work`, `Derivative Works`, `Contribution`, `Contributor`)
- Copyright grant (Section 2)
- Patent grant + patent-termination trigger on litigation (Section 3)
- Redistribution conditions (Section 4: include license, mark modifications, retain notices, handle `NOTICE`)
- Warranty disclaimer and liability limitation (Sections 7–8)

### Dependencies
No code dependencies. Compliance dependency is procedural: downstream distribution must preserve required license/notice artifacts.

### Integration role
Acts as the legal license source for this vendored subtree under `skopeo/vendor/...`. It supports packaging/distribution compliance for binaries and source releases that include this dependency.

### Risks
- Missing license inclusion in redistributed artifacts can create compliance violations.
- Failing to preserve attribution/NOTICE requirements in modified redistributions is a common legal risk.
- Patent-litigation clause can terminate patent rights for litigating parties.

### Study notes
- Treat this file as immutable legal text; do not edit unless explicitly updating upstream licensing.
- When auditing OSS compliance, pair this file with any sibling `NOTICE` files and release packaging scripts.
- For internal forks, ensure modified files are clearly marked per Section 4(b).

