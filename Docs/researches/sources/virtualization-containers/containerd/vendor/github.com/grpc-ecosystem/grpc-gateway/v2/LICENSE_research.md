# Research: sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/LICENSE

Source group: `group-028890-36303ff4feb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/grpc-ecosystem/grpc-gateway/v2/LICENSE`

### Purpose
Defines the upstream license terms for vendored `grpc-gateway/v2` code inside the `containerd` vendor tree. This is a permissive redistribution license (BSD-3-Clause style).

### Important symbols / configuration
No code symbols or runtime configuration.  
Key legal clauses:
- Must retain copyright + conditions in source redistributions.
- Must reproduce notices in binary redistributions/docs.
- No endorsement using “Gengo, Inc.” or contributor names without permission.
- Standard “AS IS” warranty disclaimer and liability limitation.

### Dependencies
No technical dependencies.  
Legal dependency: downstream consumers/distributors must comply with notice and attribution requirements when shipping source/binaries containing this vendored component.

### Integration role
Acts as the license record for third-party code under:
`vendor/github.com/grpc-ecosystem/grpc-gateway/v2`.  
Important for repository-wide OSS compliance, SBOM/license scanning, and release packaging.

### Risks
- Omitting this notice in redistributed binaries/docs can create license compliance issues.
- Using upstream names in marketing/endorsement language can violate the non-endorsement clause.
- If license metadata automation misses vendored paths, compliance reporting may be incomplete.

### Study notes
- Treat this as BSD-3-Clause in compliance tooling.
- Verify release artifacts include third-party notices covering vendored dependencies.
- Cross-check whether the project has a consolidated `THIRD_PARTY_NOTICES`/license manifest that references this component.

