# Research: sources/multimedia/sof/submanifests/sof-ci-jenkins/zephyr-override-template.yml

Source group: `group-026092-2a3bb5eb7210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/submanifests/sof-ci-jenkins/zephyr-override-template.yml`

### Purpose
Template submanifest for West that lets SOF Linux CI (`sof-ci/jenkins`) override the `zephyr` project revision dynamically (typically via `sed`) without editing the main manifest.

### Important symbols / configuration
- `manifest.projects[]`: Defines a project override entry.
- `name: zephyr`: Targets the existing Zephyr project from `west.yml`.
- `url: https://github.com/zephyrproject-rtos/zephyr`: Explicit upstream source.
- `revision: =sof_zephyr_revision_override=`: Placeholder token meant to be replaced with a branch/tag/SHA.
- `import.name-allowlist`:
  - `hal_xtensa`
  - `hal_nxp`  
  Restricts imported Zephyr modules to reduce CI checkout/update cost.
- Comments document generation flow and ordering behavior:
  - Generated file example: `submanifests/50-sof-ci-jenkins-zephyr-override.yml`
  - West reads `submanifests/*.yml` in sorted order, so numeric prefix affects precedence.

### Dependencies
- West manifest/submanifest processing semantics (including sort order and project override behavior).
- CI scripting that performs placeholder substitution (`sed` in comments).
- Availability of the specified Zephyr git revision and allowed modules.

### Integration role
Acts as a CI-only manifest layer injected into submanifest processing to pin Zephyr to a test-specific revision while minimizing fetched module surface. It is a controlled override mechanism between Jenkins job parameters and West workspace resolution.

### Risks
- Placeholder not substituted: leaves invalid revision token and breaks fetch/update.
- Wrong submanifest filename ordering: override may not apply as intended.
- Non-fetchable revision (typo/deleted branch/private ref): CI failure.
- Overly narrow `name-allowlist`: downstream jobs may fail if additional modules become required.
- Drift risk if `url` or project naming no longer matches upstream/main manifest assumptions.

### Study notes
- Verify West override precedence with multiple submanifests in lexical order.
- Track which Zephyr modules CI actually needs; revisit allowlist when CI scope changes.
- Confirm Jenkins job always emits this file with deterministic prefix and cleanup behavior.


