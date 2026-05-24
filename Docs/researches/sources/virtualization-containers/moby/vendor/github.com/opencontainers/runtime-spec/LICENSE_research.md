# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/LICENSE

Source group: `group-033864-1d1550dc2494`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/LICENSE`

### Purpose
Defines the legal terms for bundled `opencontainers/runtime-spec` code in this vendored tree. It is the Apache License 2.0 text plus copyright notice (Linux Foundation, 2015).

### Important Symbols / Configuration
- License scope terms: `Work`, `Derivative Works`, `Contribution`, `Contributor`, `Licensor`, `You`.
- Key operative sections:
  - `Section 2`: copyright grant.
  - `Section 3`: patent grant with termination trigger on patent litigation.
  - `Section 4`: redistribution conditions (`LICENSE` inclusion, modification notices, retention of notices, `NOTICE` handling).
  - `Sections 7-8`: warranty disclaimer and liability limitation.
- No runtime configuration or executable symbols; this is compliance metadata.

### Dependencies
- Legal dependency on Apache-2.0 obligations for any redistribution/modification of this vendored component.
- Potential dependency on a `NOTICE` file if present in upstream distribution (Section 4d).

### Integration Role
- Serves as the governing license artifact for this third-party vendored package within Moby’s source tree.
- Supports downstream packaging/compliance workflows by documenting redistribution and attribution requirements.

### Risks
- Compliance risk if redistributed binaries/sources omit required license text, change notices, or attributions.
- Patent-license termination risk if an adopting party initiates relevant patent litigation.
- Misinterpreting `NOTICE` requirements can cause incomplete attribution in derivative distributions.

### Study Notes
- Treat this file as non-functional but release-critical.
- When auditing vendored deps, cross-check:
  - presence of `LICENSE` in shipped artifacts,
  - whether local modifications are marked,
  - whether upstream `NOTICE` obligations exist and are propagated.

