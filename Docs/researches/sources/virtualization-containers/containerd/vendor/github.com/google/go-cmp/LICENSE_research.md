# Research: sources/virtualization-containers/containerd/vendor/github.com/google/go-cmp/LICENSE

Source group: `group-028879-805e7552868b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/google/go-cmp/LICENSE`

- **Purpose**
  - Defines the redistribution and liability terms for vendored `github.com/google/go-cmp` code in this repository.
  - It is a permissive BSD-style 3-clause license text (copyright 2017 Go Authors).

- **Important symbols / configuration**
  - No code symbols, runtime configuration, or build flags are defined here.
  - Key legal clauses:
    1. Preserve copyright + license text in source redistributions.
    2. Reproduce copyright + license text in binary redistribution docs/materials.
    3. Do not use Google/Contributor names for endorsement without prior permission.

- **Dependencies**
  - No technical dependencies.
  - Legal dependency: downstream distributions of containerd (or this repo’s artifacts) must comply with these notice conditions.

- **Integration role**
  - Part of vendor compliance metadata for third-party code under `vendor/github.com/google/go-cmp`.
  - Supports license scanning, attribution, and release packaging requirements.

- **Risks**
  - Compliance risk if notices are omitted from source/binary distributions.
  - Branding/legal risk if endorsement restriction is violated.
  - Standard warranty/liability disclaimer means maintainers cannot rely on upstream warranty coverage.

- **Study notes**
  - Treat as a required redistribution notice file, not functional source.
  - If generating SBOMs or NOTICE bundles, ensure this license is included for `go-cmp`.


