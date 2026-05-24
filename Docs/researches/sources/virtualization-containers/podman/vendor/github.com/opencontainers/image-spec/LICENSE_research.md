# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/image-spec/LICENSE

Source group: `group-035419-6b9aa7f0bb10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/image-spec/LICENSE`

### Purpose
Defines the legal terms for the vendored `opencontainers/image-spec` component under **Apache License 2.0**. This governs use, modification, redistribution, contribution handling, patent grants, and liability disclaimers for this dependency inside Podman’s vendored tree.

### Important symbols / configuration
Key legal constructs (not code symbols):
- **Defined terms**: `License`, `Licensor`, `Legal Entity`, `Source`, `Object`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- **Core grants**:
  - Copyright license (broad reuse rights).
  - Patent license with **termination trigger** if patent litigation is initiated.
- **Redistribution conditions** (Section 4):
  - Include license copy.
  - Mark modified files.
  - Retain attribution/copyright/patent/trademark notices.
  - Propagate `NOTICE` content where required.
- **Warranty/liability**: “AS IS”, no warranties, limited liability.

### Dependencies
- No runtime/build dependency.
- Compliance dependency on downstream packaging/release processes: they must preserve license and required notices when redistributing binaries/source.

### Integration role
- Acts as a compliance artifact for vendored third-party code.
- Supports legal traceability for OCI image-spec content embedded in Podman source distribution.
- Should be bundled with source releases and reflected in any aggregated third-party notices.

### Risks
- **Compliance risk** if redistribution obligations (license text, notices, change markers) are missed.
- **Patent risk posture** changes if organization initiates related patent litigation (patent grant termination clause).
- **Documentation drift risk** if vendored dependency updates but license/notice inventory is not refreshed.

### Study notes
- Treat this file as authoritative for what is permitted in vendored modifications/distribution.
- Cross-check for a companion `NOTICE` file in the same vendored package when preparing releases.
- For research mapping: classify under “legal/compliance metadata,” not functional source behavior.

