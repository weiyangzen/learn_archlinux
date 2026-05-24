# Research: sources/virtualization-containers/moby/vendor/golang.org/x/time/LICENSE

Source group: `group-034346-77ee0dc29dc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/time/LICENSE`

- **Purpose**: Standard permissive copyright license for the vendored `golang.org/x/time` code (BSD-3-Clause style text used by Go project components).
- **Important terms / configuration points**:
  - Source redistributions must retain copyright + conditions + disclaimer.
  - Binary redistributions must reproduce the same notices in docs/materials.
  - No endorsement use of “Google LLC” or contributors’ names without prior permission.
  - Broad “AS IS” warranty disclaimer and liability limitation.
- **Dependencies**: No code/runtime dependencies; this is a legal dependency for redistribution/compliance workflows.
- **Integration role in repo**: Provides required third-party licensing terms for this vendored package within Moby’s `vendor/` tree.
- **Risks**:
  - Compliance risk if notices are stripped from source or binary distributions.
  - Branding/legal risk if project messaging implies Google/contributor endorsement.
- **Study notes**:
  - Treat as a canonical upstream license artifact; keep intact during vendoring updates.
  - Ensure release packaging includes third-party license aggregation that preserves this text.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/time/PATENTS`

- **Purpose**: Additional patent grant from Google for “this implementation” of Go-project code.
- **Important terms / configuration points**:
  - Grants perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims triggered only by further modifications.
  - **Termination clause**: patent rights terminate if recipient initiates/joins certain patent litigation alleging infringement by this implementation.
- **Dependencies**: Legal/compliance dependency only; no executable effect.
- **Integration role in repo**: Complements `LICENSE` by documenting patent rights conditions for the same vendored Go component.
- **Risks**:
  - Legal exposure if users assume broader patent coverage than actually granted.
  - Patent license termination risk in adversarial litigation scenarios.
- **Study notes**:
  - Keep paired with LICENSE when redistributing vendored Go code.
  - For policy review, evaluate compatibility of termination clause with organizational litigation posture.

