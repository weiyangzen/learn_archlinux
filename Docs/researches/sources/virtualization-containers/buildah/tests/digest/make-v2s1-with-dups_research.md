# Research: sources/virtualization-containers/buildah/tests/digest/make-v2s1-with-dups

Source group: `group-027589-e4303178fb9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/digest/README.md`
- **Purpose**: Documents a pre-test image-generation workflow for `digest.bats` fixtures. Emphasizes these scripts are manual, infrequent maintenance tools, not runtime test helpers.
- **Important symbols/configuration**:
  - Canonical generator script: `make-v2sN`.
  - Invocation mode is name-driven via symlinks (`make-v2s1`, `make-v2s2`, `make-v2s1-with-dups`).
  - Extension pattern: add symlink + add matching branch logic in `make-v2sN` + add test coverage in `digest.bats`.
- **Dependencies**: Operational dependency on the symlink layout and human workflow (run/verify/publish/update tests).
- **Integration role**: Defines provenance for external test images (typically pushed to Quay) that downstream digest tests reference by tag/SHA.
- **Risks**:
  - Fixture drift if generated images are not regenerated when script logic changes.
  - Manual publication/tag update steps are error-prone.
- **Study notes**:
  - Key design choice is “single script, multiple behaviors by basename.”
  - README and script together form the maintenance contract for adding new digest test image types.

## `sources/virtualization-containers/buildah/tests/digest/make-v2s1`
- **Purpose**: Bash tool to build a local image fixture with chosen schema behavior (v2s1/v2s2) and optional duplicate-layer manifest mutation, then print publication instructions.
- **Important symbols/configuration**:
  - `ME`, `schemaversion`, `dup`, `IMGNAME` derive behavior from invoked filename.
  - `set -e` hard-fails on command errors.
  - For schema 1: `buildah push --format v2s1 dir:...` then `buildah pull` round-trip to preserve schema.
  - Duplicate mode mutates `manifest.json` with `jq` by prepending `fsLayers[0]` and `history[0]`.
  - Verification reads `buildah inspect ... | jq .Manifest`, `eval echo` into JSON, checks `.schemaVersion`.
- **Dependencies**:
  - Required tools: `buildah`, `git`, coreutils (`expr`, `mktemp`, `tr`, etc.).
  - Optional-but-important: `jq` (without it, verification is skipped).
  - Optional external path for dup publishing: patched `skopeo` from referenced gist.
- **Integration role**:
  - Produces canonical local fixtures `localhost/testdigest_v2s*`.
  - Instructs maintainers to push to `quay.io/libpod/...` and update `test/digest.bats` tags/SHAs.
- **Risks**:
  - `buildah rm -a` is broad cleanup and can remove unrelated local containers.
  - `eval echo` on manifest string is brittle and potentially unsafe if input is unexpected.
  - Duplicate-layer generation depends on manual JSON surgery and nonstandard skopeo behavior.
  - Output notes indicate transient Quay push failures; workflow is non-deterministic.
- **Study notes**:
  - Script encodes historical limitation: Buildah cannot directly *create* v2s1, only convert via push format.
  - README metadata embedding (`Created`, user, git state) helps trace fixture provenance.

## `sources/virtualization-containers/buildah/tests/digest/make-v2s1-with-dups`
- **Purpose**: Same generator logic, intended to be invoked under a basename that triggers duplicate-layer mode.
- **Important symbols/configuration**:
  - Duplicate mode gate is regex `.*-dup`; resulting suffix is `_with_dups`.
  - Leaves temp directory in duplicate mode for manual copy/publish.
- **Dependencies**: Same as `make-v2s1`; duplicate path additionally relies on `jq` for manifest rewriting.
- **Integration role**: Creates edge-case fixture for digest tests validating behavior with duplicated schema1 layers.
- **Risks**:
  - Name-matching inconsistency: README names symlink `make-v2s1-with-dups`, but code checks `-dup`; this works only if basename contains `dup` substring as expected.
  - Same cleanup and `eval` risks as other variants.
- **Study notes**:
  - In this snapshot, content is effectively identical to `make-v2sN`; behavior comes from invocation name, not file body differences.

## `sources/virtualization-containers/buildah/tests/digest/make-v2s2`
- **Purpose**: Same shared generator, typically invoked to produce schema2 fixture without conversion flags.
- **Important symbols/configuration**:
  - `schemaversion=2` path leaves `push_flags` empty.
  - Otherwise follows identical layer creation, metadata, cleanup, reload, and optional dup mutation flow.
- **Dependencies**: Same toolchain (`buildah`, `git`, optional `jq`).
- **Integration role**: Supplies schema2 control fixture for digest-related tests and SHA/tag updates in `digest.bats`.
- **Risks**:
  - If `jq` missing, schema verification is skipped but script still reports actionable push steps.
  - Shared script-wide destructive cleanup (`buildah rm -a`) remains operationally risky.
- **Study notes**:
  - Useful baseline for comparing schema1 conversion path versus native schema2 behavior.

## `sources/virtualization-containers/buildah/tests/digest/make-v2sN`
- **Purpose**: Canonical implementation behind symlink-driven variants; central source of truth for fixture creation logic.
- **Important symbols/configuration**:
  - Basename parsing drives all modes (`v2s1`, `v2s2`, optional dup).
  - Two-layer image construction (`interim1`, `interim2`) with embedded script + README metadata.
  - Dir transport (`buildah push dir:` then `pull`) used both for cleanup and schema-format handling.
- **Dependencies**:
  - Core runtime: `buildah`, shell utils, `git`.
  - Verification/manipulation: `jq`.
  - External publish for dup-case requires patched `skopeo`.
- **Integration role**:
  - Fixture factory for digest test assets used across repository test workflows.
  - Human-facing output is part of release/maintenance pipeline (push/public/tag/SHA update steps).
- **Risks**:
  - Behavior tightly coupled to naming conventions and symlink hygiene.
  - Manual post-generation publication introduces repeatability gaps.
  - Temporary directory persistence in dup mode can accumulate artifacts.
- **Study notes**:
  - Treat this file as the only logic file to modify when introducing new fixture variants; sibling names are invocation aliases.

