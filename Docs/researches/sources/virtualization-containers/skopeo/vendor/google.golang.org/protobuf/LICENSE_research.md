# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/LICENSE

Source group: `group-037744-0c1b2610d196`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/LICENSE`

### Purpose
Defines the upstream license terms (BSD-3-Clause style) for vendored `google.golang.org/protobuf` code used by Skopeo.

### Important symbols / configuration
- No code symbols or runtime configuration.
- Key legal conditions:
  - Preserve copyright + license text in source redistributions.
  - Reproduce notices in binary redistributions/docs.
  - No endorsement using Google/contributor names without permission.
  - Standard “AS IS” warranty and liability disclaimer.

### Dependencies
- Legal companion to vendored protobuf source; not a technical dependency.
- Typically paired with the `PATENTS` grant in Go-authored projects.

### Integration role
- Enables compliant redistribution of Skopeo binaries/source that include this vendored protobuf implementation.
- Acts as a compliance artifact in the vendor tree.

### Risks
- Compliance risk if notices are removed from redistributed source/binaries.
- Branding/legal risk if project marketing implies Google endorsement.

### Study notes
- Treat as mandatory third-party notice material in packaging/release pipelines.
- Map this file to SBOM/license-report entries as BSD-3-Clause-equivalent plus separate patent grant file.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/PATENTS`

### Purpose
Provides an additional Google patent license grant for the Go-project implementation distributed here.

### Important symbols / configuration
- No code symbols or runtime config.
- Key legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope limited to this implementation (not all downstream modifications).
  - Patent retaliation/termination clause if licensee initiates qualifying patent litigation.

### Dependencies
- Legal supplement to `LICENSE`; together define redistribution/IP posture for vendored protobuf code.

### Integration role
- Reduces patent uncertainty for normal use/redistribution of this specific implementation.
- Must be retained with vendor legal docs to preserve full grant context.

### Risks
- Misreading scope: patent grant does **not** automatically cover independent future modifications.
- Termination exposure if organization engages in covered patent litigation.

### Study notes
- Keep PATENTS text intact in third-party notices.
- For enterprise/legal review, flag retaliation clause and “necessarily infringed” scope limitations.

