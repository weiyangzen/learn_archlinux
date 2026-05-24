# Research: sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/LICENSE

Source group: `group-033261-04b3a74a9e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/LICENSE`

- **Purpose**: Full text of the Apache License 2.0 governing the vendored `go-systemd/v22` code.
- **Important symbols/configuration**: No code symbols; legal clauses define key terms (`Work`, `Derivative Works`, `Contribution`) and obligations (redistribution conditions, NOTICE handling, patent termination on litigation).
- **Dependencies**: Legally paired with the adjacent `NOTICE` file and any downstream distribution process that ships this vendored component.
- **Integration role**: Establishes the license terms that Moby must satisfy when redistributing this vendor subtree (source or binaries), especially preserving copyright/attribution notices.
- **Risks**:
  - Missing license copy in redistribution artifacts.
  - Failing to mark modified files when local patches are applied.
  - Failing to propagate NOTICE attributions where required.
  - Patent-license termination exposure if patent litigation is initiated over the work.
- **Study notes**: For compliance mapping, Section 4 (Redistribution), Section 3 (Patent license), and Section 7/8 (warranty/liability disclaimers) are the highest-impact clauses.

## File: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/NOTICE`

- **Purpose**: Attribution notice required/expected alongside Apache-2.0-licensed CoreOS-origin software.
- **Important symbols/configuration**: No executable symbols or runtime config; contains ownership/attribution text (`CoreOS Project`, `Copyright 2018 CoreOS, Inc`).
- **Dependencies**: Depends on Apache-2.0 redistribution flow defined in the companion `LICENSE`.
- **Integration role**: Supplies attribution content that downstream derivative distributions may need to include in NOTICE/documentation/display contexts per Apache-2.0 Section 4.
- **Risks**:
  - Dropping this NOTICE in packaged outputs can create attribution non-compliance.
  - Inconsistent NOTICE aggregation across many vendored dependencies can cause audit drift.
- **Study notes**: Treat as compliance metadata; verify build/release pipelines preserve third-party NOTICE material for vendored components.

