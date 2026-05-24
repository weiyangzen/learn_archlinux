# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/LICENSE

Source group: `group-034262-e294fbed0cff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/LICENSE`

### Purpose
Defines the redistribution and liability terms for vendored `golang.org/x/net` code (BSD-3-Clause style license text from Go Authors/Google).

### Important symbols / configuration
- No code symbols or runtime configuration.
- Key legal conditions:
  - Preserve copyright + license text in source redistributions.
  - Reproduce same notices in binary redistributions/docs.
  - Do not use Google/contributor names for endorsement without permission.
  - Software provided “AS IS” with broad warranty/liability disclaimer.

### Dependencies
- Legal dependency only: applies to all files in this vendored subtree.
- No build/runtime dependency impact.

### Integration role
- Required compliance artifact for shipping Moby with vendored `x/net`.
- Supports downstream redistribution (source/binary) under clear terms.

### Risks
- Compliance risk if notice text is removed from source/binary distributions.
- Branding/marketing risk if endorsement clause is violated.
- Liability expectations must align with “AS IS” disclaimer in product/legal docs.

### Study notes
- Treat as a package-level licensing boundary for `vendor/golang.org/x/net`.
- When auditing OSS obligations, pair this with repository-wide third-party notices.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/PATENTS`

### Purpose
Adds a patent grant from Google for the Go implementation components distributed with this vendored code.

### Important symbols / configuration
- No code symbols or runtime configuration.
- Key legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims triggered only by further modifications.
  - Patent license terminates if licensee initiates certain patent litigation alleging infringement by this implementation.

### Dependencies
- Legal companion to the license file for Go-distributed components.
- No technical/runtime dependency.

### Integration role
- Reduces patent uncertainty for consumers of vendored Go implementation code.
- Defines litigation-triggered termination condition relevant to enterprise legal review.

### Risks
- Misinterpreting scope (“necessarily infringed” only) can create false assurance.
- Termination-on-litigation clause may conflict with organizational patent strategy.
- Missing this file in compliance bundles can weaken legal completeness.

### Study notes
- Review together with `LICENSE`; both are part of the vendored legal package.
- For compliance documentation, record patent grant scope and termination trigger explicitly.

