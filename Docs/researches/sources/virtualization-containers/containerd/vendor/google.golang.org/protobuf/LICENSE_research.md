# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/LICENSE

Source group: `group-029261-0a0255bf8cbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/LICENSE`

**Purpose**
- Defines the redistribution and liability terms for the vendored `google.golang.org/protobuf` code (BSD-3-Clause-style license text).

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Key legal conditions:
  - Preserve copyright + license text in source redistributions.
  - Reproduce copyright + license text in binary redistributions/docs.
  - No endorsement use of Google/contributor names without permission.
  - Broad “AS IS” warranty/liability disclaimer.

**Dependencies**
- Not a code dependency; this is a legal dependency for compliant distribution of the vendored module.

**Integration role**
- Lives under containerd’s vendored protobuf tree, indicating containerd redistributes this third-party code and must carry its license terms with releases.

**Risks**
- Compliance risk if license text/attribution is omitted in source or binary distributions.
- Branding/legal risk if project messaging implies Google endorsement.

**Study notes**
- Treat as a third-party notice artifact required for release/legal review.
- When packaging containerd or derived binaries, ensure NOTICE/license bundles include this file’s terms.

---

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/PATENTS`

**Purpose**
- Adds Google’s patent license grant for “this implementation” (Go project-distributed works), including protobuf code in this vendored subtree.

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Key legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims triggered only by further modifications.
  - Patent-retaliation termination: license ends if recipient initiates qualifying patent litigation.

**Dependencies**
- Legal companion to LICENSE; relevant to downstream users/distributors of the vendored implementation.

**Integration role**
- Provides explicit patent-rights context for this vendored dependency, reducing uncertainty for normal use/redistribution while setting litigation-triggered termination conditions.

**Risks**
- Legal risk if modifications create patent exposure outside granted scope.
- License-termination risk for organizations that initiate covered patent claims.

**Study notes**
- Review together with LICENSE during compliance checks.
- For enterprise/legal due diligence, flag the retaliation clause and modification-scope limitation.

