# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sync/PATENTS

Source group: `group-029135-4532abd0ff33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/virtualization-containers/containerd/vendor/golang.org/x/sync/LICENSE

- **Purpose**
  - Defines the redistribution and warranty terms for vendored `golang.org/x/sync` code (BSD-3-Clause style Go project license text).

- **Important symbols/configuration**
  - No code symbols or runtime configuration.
  - Key legal conditions:
    - Preserve copyright + license text in source redistributions.
    - Reproduce notices/disclaimer in binary redistributions/docs.
    - No endorsement using Google LLC or contributor names without permission.

- **Dependencies**
  - Legal dependency only: downstream packaging/distribution processes must carry this notice.

- **Integration role**
  - Repository compliance artifact for vendored dependency licensing.
  - Supports containerd’s ability to redistribute vendor code in source/binary form.

- **Risks**
  - Compliance risk if notices are removed from source/binary distributions.
  - Branding/legal risk if project implies Google/contributor endorsement.
  - Warranty/liability is disclaimed; users cannot rely on fitness guarantees.

- **Study notes**
  - Treat as mandatory third-party attribution material in release pipelines/SBOM/license bundles.
  - No functional behavior impact; purely legal governance.

## sources/virtualization-containers/containerd/vendor/golang.org/x/sync/PATENTS

- **Purpose**
  - Adds Google’s patent grant for Go project implementations, including code incorporated from that implementation.

- **Important symbols/configuration**
  - No programmatic symbols/configuration.
  - Key grant terms:
    - Perpetual, worldwide, royalty-free license for necessarily infringed claims.
    - Limited to claims necessarily infringed by this implementation.
    - Excludes claims only triggered by further modification.
    - Patent grant terminates if licensee initiates qualifying patent litigation over this implementation.

- **Dependencies**
  - Legal dependency on honoring patent-termination condition and scope limitations.

- **Integration role**
  - Complements `LICENSE` by clarifying patent rights for vendored Go-origin code.
  - Important for enterprise/legal review of containerd vendor tree redistribution/use.

- **Risks**
  - Patent-rights termination risk if organization files relevant infringement litigation.
  - Misinterpretation risk: grant is narrow (necessarily infringed claims only), not blanket patent coverage.

- **Study notes**
  - Keep alongside `LICENSE` in compliance documentation.
  - For policy/legal review, read together with broader project licensing and corporate patent posture.

