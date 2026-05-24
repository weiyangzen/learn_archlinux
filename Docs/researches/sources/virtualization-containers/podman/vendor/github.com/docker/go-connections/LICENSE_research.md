# Research: sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/LICENSE

Source group: `group-035229-6b0c52ccf625`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/LICENSE`

### Purpose
Defines the legal terms for the vendored `github.com/docker/go-connections` code under **Apache License 2.0** (copyright notice: Docker, Inc., 2015).  
This is compliance/legal metadata, not executable source.

### Important Symbols / Configuration
- No code symbols or runtime configuration.
- Key legal constructs in Sections 1–9:
  - Definitions (`Work`, `Derivative Works`, `Contribution`, etc.)
  - Copyright grant
  - Patent grant with termination trigger on patent litigation
  - Redistribution conditions (include license, mark modified files, preserve notices, handle `NOTICE` if present)
  - Trademark limitation
  - Warranty disclaimer and liability limitation

### Dependencies
- No software/runtime dependencies.
- Compliance dependency on distribution workflow:
  - Must ship license text with redistributed source/binaries.
  - Must preserve required attribution and notice content.

### Integration Role
- Sits in Podman’s vendor tree as third-party license evidence.
- Supports legal redistribution of the vendored Docker `go-connections` package in source and binary artifacts.

### Risks
- Packaging/compliance risk if redistribution obligations are missed (license copy, change notices, attribution/NOTICE handling).
- Patent-license risk: rights terminate for covered work if licensee initiates qualifying patent litigation.
- Trademark misuse risk if product names/marks are used beyond allowed descriptive scope.

### Study Notes
- Treat this file as authoritative for this vendored component’s licensing.
- Cross-check whether a `NOTICE` file exists for this dependency and ensure release tooling propagates it correctly.
- For internal compliance docs, map Apache-2.0 obligations to concrete build/release steps (source bundles, binary notices, modification marking).

