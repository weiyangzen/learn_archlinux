# Research: sources/graphics/vulkan-loader/LICENSES/MIT-Khronos-old.txt

Source group: `group-021901-ab2b9094a23d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/LICENSES/Apache-2.0.txt`

- **Purpose**: Canonical Apache License 2.0 text bundled for components in `vulkan-loader` that are Apache-2.0 licensed.
- **Important clauses / “symbols” to track**:
  - Definitions in Section 1 (`Work`, `Derivative Works`, `Contribution`, `Contributor`) set legal scope for reuse.
  - Section 3 patent grant includes **termination on patent litigation**.
  - Section 4 redistribution conditions require:
    - shipping license text,
    - marking modified files,
    - preserving notices,
    - carrying `NOTICE` attributions when present.
  - Sections 7–8: warranty disclaimer and limitation of liability.
- **Dependencies**: No code dependency; legal dependency on downstream packaging/compliance workflows (license files, notices, attribution handling).
- **Integration role**: Enables compliant redistribution of source/binaries and derivative works in this repo and downstream distros.
- **Risks**:
  - Missing `NOTICE` propagation or modification notices can create compliance gaps.
  - Teams may overlook patent-termination trigger in Section 3.
- **Study notes**:
  - Build/release pipelines should verify Apache text is shipped with artifacts.
  - Keep a mapping of which files/modules are Apache-2.0 vs other licenses for mixed-license audits.

## `sources/graphics/vulkan-loader/LICENSES/MIT-Khronos-old.txt`

- **Purpose**: Legacy Khronos MIT-style license text for older Khronos-sourced materials (2014–2020).
- **Important clauses / “symbols” to track**:
  - Standard MIT permissions: use/copy/modify/merge/publish/distribute/sublicense/sell.
  - Required condition: retain copyright + permission notice.
  - Khronos-specific warning: local modifications may diverge from Khronos normative standards; authoritative originals at Khronos registry URL.
  - Standard “AS IS” warranty/liability disclaimer.
- **Dependencies**: No runtime dependency; compliance dependency in source redistribution and notice retention.
- **Integration role**: Covers portions of vendored/generated Khronos materials where this legacy license still applies.
- **Risks**:
  - Misclassifying this as generic MIT and missing Khronos normative-warning context.
  - Editing licensed Khronos-derived files without tracking divergence from upstream registry artifacts.
- **Study notes**:
  - For header/spec-origin files, compare against Khronos registry when behavior/spec alignment matters.
  - Preserve exact license text in redistributions to avoid attribution defects.

