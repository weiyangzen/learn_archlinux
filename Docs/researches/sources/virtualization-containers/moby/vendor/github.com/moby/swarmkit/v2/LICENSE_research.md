# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/LICENSE

Source group: `group-033766-7a6b7618a59f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/LICENSE`

### Purpose
Defines the legal terms (Apache License 2.0) under which vendored `swarmkit/v2` code is distributed inside this repository, including usage, modification, redistribution, patent grant, and liability limits.

### Important symbols / configuration
- Core legal definitions: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Rights granted:
  - Copyright license (Section 2)
  - Patent license with termination trigger on patent litigation (Section 3)
- Redistribution conditions (Section 4):
  - Must include license text
  - Must mark modified files
  - Must retain notices
  - Must carry `NOTICE` attributions where applicable
- Explicit trademark exclusion (Section 6), warranty disclaimer (Section 7), and liability limitation (Section 8).

### Dependencies
- Depends on presence/propagation of license and attribution artifacts in downstream distributions (`LICENSE`, possibly `NOTICE`).
- No runtime/software dependency; this is compliance metadata.

### Integration role in repo
- Serves as the governing license for the vendored SwarmKit subtree under `vendor/.../swarmkit/v2`.
- Enables lawful redistribution of the combined project when vendor code is shipped with binaries/source.

### Risks
- Compliance risk if redistribution requirements are missed (e.g., omitted license text, missing modification notices, missing NOTICE propagation).
- Legal risk if contributors assume trademark rights or warranties that this license explicitly denies.
- Patent risk exposure if organization initiates patent claims covered by Section 3 termination clause.

### Study notes
- For research mapping, treat this file as a **compliance control point**, not functional code.
- Cross-check whether parent distribution includes all third-party license notices for vendored components.
- If modifying vendored files, ensure change markers and attribution handling align with Section 4.

