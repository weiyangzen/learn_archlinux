# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/replace/symlink-with-directory/Dockerfile.3

Source group: `group-027576-ded0a41d382f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/replace/symlink-with-directory/Dockerfile`
- **Purpose:** Baseline replacement-order case for `symlink-with-directory` behavior: copy `tree1` first, then `tree2` onto root (`/`).
- **Important symbols/config:**  
  - `FROM scratch`: empty image state, isolates filesystem-merge behavior.  
  - `COPY tree1/ /` then `COPY tree2/ /`: second copy is expected to win on path conflicts.
- **Dependencies:** Requires build context directories `tree1/` and `tree2/`; relies on Buildah/OCI copy+overwrite semantics.
- **Integration role:** Conformance fixture validating how later `COPY` handles paths where a symlink/directory type conflict exists.
- **Risks:** Engine differences in conflict resolution (replace vs fail), especially for symlink-to-directory transitions at root.
- **Study notes:** Pair with `Dockerfile.2` to isolate **ordering effects** only.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/replace/symlink-with-directory/Dockerfile.2`
- **Purpose:** Inverse of the first fixture: copy `tree2` first, then `tree1` onto `/`.
- **Important symbols/config:** Same minimal setup (`FROM scratch`), but reversed `COPY` order.
- **Dependencies:** Same as above (`tree1/`, `tree2/`, container builder copy semantics).
- **Integration role:** Confirms behavior is deterministic with opposite precedence (last `COPY` should control conflicting paths).
- **Risks:** Non-deterministic or implementation-specific handling could make result differ from `Dockerfile`.
- **Study notes:** Compare final filesystem against `Dockerfile` to detect asymmetry bugs.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/replace/symlink-with-directory/Dockerfile.3`
- **Purpose:** Tests symlink/directory replacement under a **non-root target prefix** (`/tree/`) with order `tree2` then `tree1`.
- **Important symbols/config:**  
  - `COPY tree2/ /tree/`  
  - `COPY tree1/ /tree/`
- **Dependencies:** Same source trees; adds dependency on destination path creation/normalization for `/tree/`.
- **Integration role:** Verifies that replacement logic is consistent when conflict occurs in a nested destination rather than `/`.
- **Risks:** Path-prefix behavior may differ from root case (auto-created dirs, trailing slash handling, symlink traversal rules).
- **Study notes:** Compare with `Dockerfile.4` for order effects within the same `/tree/` destination.

### `sources/virtualization-containers/buildah/tests/conformance/testdata/replace/symlink-with-directory/Dockerfile.4`
- **Purpose:** Inverse order of `.3`: copy `tree1` then `tree2` into `/tree/`.
- **Important symbols/config:** Same nested destination, reversed precedence.
- **Dependencies:** Same input trees and builder copy semantics.
- **Integration role:** Completes a 2x2 matrix: `{root, /tree/} × {tree1→tree2, tree2→tree1}` for conformance coverage.
- **Risks:** If root and nested behavior diverge, this file helps expose scope/path-resolution regressions.
- **Study notes:** Together with the other three fixtures, this is designed to isolate only two variables: destination scope and copy order.

