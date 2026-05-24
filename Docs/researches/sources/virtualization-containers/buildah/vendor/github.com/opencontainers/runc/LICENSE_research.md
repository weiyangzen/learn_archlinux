# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/LICENSE

Source group: `group-027792-7b029eeb8aef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/LICENSE`

- **Purpose**
  - Contains the full Apache License 2.0 text governing this vendored `runc` subtree, plus copyright attribution (`Copyright 2014 Docker, Inc.`).

- **Important symbols/configuration**
  - Legal definitions in Section 1 (`Work`, `Derivative Works`, `Contribution`, `Contributor`) define scope of rights/obligations.
  - Core grant terms:
    - Copyright license (Section 2).
    - Patent license with termination-on-patent-suit trigger (Section 3).
  - Redistribution conditions (Section 4): include license copy, mark modified files, retain notices, carry forward `NOTICE` attributions when applicable.
  - Warranty/liability posture: explicit “AS IS” disclaimer (Section 7) and liability limitation (Section 8).

- **Dependencies**
  - No runtime/code dependency.
  - Compliance dependency on accompanying `NOTICE` file when redistributing derivative works.

- **Integration role**
  - Serves as the legal basis allowing Buildah’s vendor tree to include and redistribute `github.com/opencontainers/runc` sources/binaries under Apache-2.0 terms.

- **Risks**
  - Distribution/compliance risk if license text or required notices are omitted in repackaging.
  - Legal exposure risk if modifications are redistributed without prominent change notices.
  - Patent-license termination risk if initiating patent litigation covered by Section 3.

- **Study notes**
  - Treat this as a compliance artifact, not implementation logic.
  - For audits, verify packaging keeps both `LICENSE` and `NOTICE`, and that modified vendored files are marked where required.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/NOTICE`

- **Purpose**
  - Provides attribution and legal notice content referenced by Apache-2.0 Section 4(d), including Docker copyright and export-control caution.

- **Important symbols/configuration**
  - Identifies product/name (`runc`) and origin attribution to Docker.
  - Includes export/legal guidance references (`bis.doc.gov`, Apache crypto/legal page).

- **Dependencies**
  - Tied to Apache-2.0 redistribution obligations in the sibling `LICENSE`.
  - No build/runtime dependency.

- **Integration role**
  - Must be preserved/propagated in redistributed derivative packages where notice display/copy is required.
  - Supports third-party attribution traceability for vendored `runc` content.

- **Risks**
  - Missing or dropped `NOTICE` in downstream distribution can create license non-compliance.
  - Export-control text signals potential regulatory review needs for some distribution targets.

- **Study notes**
  - Keep alongside license during vendoring updates.
  - In compliance checks, confirm NOTICE propagation path in source and binary distribution artifacts.

