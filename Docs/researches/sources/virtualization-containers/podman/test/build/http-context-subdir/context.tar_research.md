# Research: sources/virtualization-containers/podman/test/build/http-context-subdir/context.tar

Source group: `group-034800-6c05c2884809`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/build/http-context-subdir/context.tar`

- **Purpose**: Binary test fixture tarball for build-context handling over HTTP where the effective build context is inside a subdirectory (`context/`) rather than archive root.
- **Observed contents**:
  - Directory entry: `context/`
  - File entry: `context/Dockerfile`
  - `Dockerfile` content: `FROM scratch`
- **Important symbols/configuration**:
  - Tar path layout is the key signal: Dockerfile is not at archive root.
  - Archive metadata is deterministic-looking legacy `ustar` with root ownership fields, useful for stable fixture behavior.
- **Dependencies**:
  - Consumed by Podman/Buildah build tests that exercise remote HTTP tar contexts.
  - Behavior depends on tar extraction + context-root resolution logic in build pipeline (not on app code inside image, since Dockerfile is minimal).
- **Integration role**:
  - Complements sibling fixture `test/build/http-context/context.tar` (which has root-level `Dockerfile`) to validate subdir context semantics.
  - Supports regression coverage for “context in archive subdirectory” path handling, especially relevant to remote/rootless combinations.
- **Risks**:
  - If test harness assumes archive-root `Dockerfile`, this fixture can fail due to lookup path mismatches.
  - Rootless remote HTTP-context behavior has known instability in related buildah-bud test skips (`#17788` note in delta script), so failures may reflect environment/transport constraints, not fixture corruption.
- **Study notes**:
  - Minimal Dockerfile (`FROM scratch`) intentionally isolates context-path correctness from build instruction complexity.
  - No direct textual references to this exact filename were found in immediate `test/build` scripts, so fixture usage is likely indirect via upstream buildah test import/harness mapping.

