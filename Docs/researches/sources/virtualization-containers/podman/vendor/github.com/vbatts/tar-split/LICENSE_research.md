# Research: sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/LICENSE

Source group: `group-035513-798ed446272f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/LICENSE`

**Purpose**
- Declares the upstream license terms for vendored `github.com/vbatts/tar-split` code in Podman’s dependency tree.
- The text is a permissive 3-clause BSD-style license (copyright notice, redistribution conditions, no-endorsement clause, warranty/liability disclaimer).

**Important Symbols / Configuration**
- No code symbols, APIs, or runtime configuration.
- Key legal clauses:
  - Retain copyright + license text in source redistributions.
  - Reproduce notice/conditions/disclaimer in binary redistributions.
  - Do not use author/contributor names for endorsement without permission.
  - Software is provided “AS IS” with broad warranty/liability disclaimer.

**Dependencies**
- No technical dependencies.
- Compliance dependency: downstream packaging/distribution processes must preserve required notices.

**Integration Role**
- Serves as legal metadata for a vendored third-party component under `vendor/`.
- Supports license auditing, attribution, and redistribution compliance for Podman builds that include `tar-split`.

**Risks**
- Primary risk is compliance failure (e.g., omitting notices in redistributed binaries/docs).
- Potential policy mismatch if a consuming organization has stricter license rules around attribution or third-party endorsements.

**Study Notes**
- Treat this as a legal artifact, not implementation logic.
- In repo-wide research, map this file to dependency inventory entries for `vbatts/tar-split` and ensure packaging docs include required BSD-3-style notices.

