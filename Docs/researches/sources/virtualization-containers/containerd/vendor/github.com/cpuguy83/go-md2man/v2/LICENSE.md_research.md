# Research: sources/virtualization-containers/containerd/vendor/github.com/cpuguy83/go-md2man/v2/LICENSE.md

Source group: `group-028831-87a28492057b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cpuguy83/go-md2man/v2/LICENSE.md`

### Purpose
Defines the upstream license terms for vendored `go-md2man/v2` code: MIT License (copyright 2014 Brian Goff).  
This is a legal/compliance artifact, not runtime logic.

### Important symbols/configuration
- No code symbols, APIs, or configuration keys.
- Key legal requirements:
  - Permission to use, modify, distribute, sublicense, and sell.
  - Must retain copyright + license notice in copies/substantial portions.
  - Provided “AS IS” with warranty/liability disclaimer.

### Dependencies
- No software/runtime dependencies.
- Compliance dependency: downstream redistribution processes must preserve this notice.

### Integration role
- Supports containerd vendor tree licensing hygiene.
- Enables lawful inclusion of `github.com/cpuguy83/go-md2man/v2` in source distributions and derived builds.

### Risks
- Primary risk is compliance failure if notice is removed from redistributed source/binaries/docs where required.
- No direct security or functional risk from this file itself.

### Study notes
- Treat as immutable legal text unless doing a deliberate vendor update.
- During audits, map this file to the corresponding vendored package and ensure attribution propagation in packaging/release artifacts.

