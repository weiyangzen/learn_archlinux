# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-symlink/Dockerfile

Source group: `group-027466-703dfcb0cf6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-symlink/Dockerfile`

- **Purpose**: Minimal fixture to exercise `ADD` extraction semantics from a tar archive into an image filesystem.
- **Important symbols/config**:
  - `FROM scratch`: removes all base-image noise; only `ADD` effects matter.
  - `ADD foobar.tar /testsubdir`: forces archive extraction (not simple file copy), targeting `/testsubdir`.
- **Dependencies**:
  - Dockerfile parser/executor (`ADD` implementation in Buildah-compatible builder).
  - Tar extraction logic and path/symlink safety checks.
- **Integration role**: Entry point used by conformance tests for the `parent-symlink` case; validates whether archive extraction is safe and spec-compliant.
- **Risks**:
  - If `ADD` follows malicious symlinks during extraction, files can escape `/testsubdir`.
  - Because image is `scratch`, failures map directly to extractor behavior, so regressions here are high-signal.
- **Study notes**:
  - This fixture is intentionally tiny; most test intent is encoded in `foobar.tar`, not in Dockerfile logic.

## FILE: `sources/virtualization-containers/buildah/tests/conformance/testdata/add/parent-symlink/foobar.tar`

- **Purpose**: Crafted tarball to test parent-directory symlink traversal during `ADD` extraction.
- **Important symbols/config**:
  - Contains a `symldir1` symlink entry (typeflag `2`) whose link target appears to be `..` (parent).
  - Contains payload path `symldir1/etc/myfile` with content `hello`.
  - Includes Pax headers (`@PaxHeader`, `mtime=...`) but those are metadata, not core test logic.
- **Dependencies**:
  - Tar reader supporting ustar/PAX.
  - Symlink resolution policy in extraction code (must avoid writing outside destination root).
- **Integration role**: Security-focused fixture paired with the Dockerfile; probes whether extraction through `symldir1 -> ..` can place `etc/myfile` outside `/testsubdir`.
- **Risks**:
  - High path-traversal risk if extractor resolves symlink chains naively.
  - Binary fixture is hard to review in diffs; accidental regeneration can silently alter semantics.
- **Study notes**:
  - Best inspected via `tar -tvf` and symlink-target verification rather than raw bytes.
  - Key assertion to verify in tests: resulting image should not allow archive entries to escape the intended extraction directory.

