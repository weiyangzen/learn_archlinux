# Research: sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.7

Source group: `group-027460-d34607126729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Dockerfile.1` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.1`)
```dockerfile
FROM scratch
ADD . .
```

- **Purpose:** Baseline `ADD` behavior test for copying build context root into image root when both source/destination are relative (`.`).
- **Important symbols/config:** `FROM scratch` removes base-image effects; `ADD . .` exercises directory copy semantics (not explicit archive path).
- **Dependencies:** Depends on test fixture contents in the build context directory (`archive/` tree).
- **Integration role:** Conformance input for Buildah `ADD` handling in archive-focused testdata set.
- **Risks:** Result is sensitive to exact context contents and hidden files; path normalization differences across implementations may surface.
- **Study notes:** Good control case to compare against tar auto-extraction cases (`Dockerfile.3`, `.6`).

---

## `Dockerfile.2` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.2`)
```dockerfile
FROM scratch
ADD sub/ /
```

- **Purpose:** Tests copying a specific subdirectory to filesystem root.
- **Important symbols/config:** Trailing slash on `sub/` implies directory-content semantics; destination `/` is absolute root.
- **Dependencies:** Requires `sub/` to exist in fixture context.
- **Integration role:** Validates directory-to-root mapping and path flattening/retention rules in `ADD`.
- **Risks:** Implementations can differ on whether top-level `sub` directory itself is created vs only its contents.
- **Study notes:** Compare output tree with `.1` and `.5` to isolate trailing-slash destination/source behavior.

---

## `Dockerfile.3` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.3`)
```dockerfile
FROM scratch
ADD sub/subdirectory.tar.gz /
```

- **Purpose:** Tests `ADD` auto-extraction of local tar archive into root.
- **Important symbols/config:** `.tar.gz` source is key trigger for archive unpack behavior; destination `/`.
- **Dependencies:** Requires `sub/subdirectory.tar.gz` fixture and deterministic tar contents/metadata.
- **Integration role:** Core archive conformance case for Buildah vs Dockerfile spec-compatible behavior.
- **Risks:** Metadata handling (mtime, perms, ownership, symlinks) may vary; gzip/tar parsing edge cases can cause divergence.
- **Study notes:** Primary “archive semantics” case; compare with `.6` (same archive, different destination).

---

## `Dockerfile.4` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.4`)
```dockerfile
FROM scratch
ADD / /
```

- **Purpose:** Negative/edge-path test for absolute source path usage in `ADD`.
- **Important symbols/config:** Source `/` is absolute, which is atypical because Dockerfile `ADD` sources are normally from build context.
- **Dependencies:** Depends on parser/validator behavior more than fixture files.
- **Integration role:** Likely ensures implementation rejects or safely handles invalid/unsafe source paths.
- **Risks:** If mis-handled, could imply host-path escape/security issue; behavior may intentionally be error-producing.
- **Study notes:** Treat as validation/security conformance case, not normal build success case.

---

## `Dockerfile.5` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.5`)
```dockerfile
FROM scratch
ADD sub/ sub/
```

- **Purpose:** Tests relative-to-relative directory add where destination is explicit subpath.
- **Important symbols/config:** Both paths are relative; destination `sub/` may create or merge directory tree under root.
- **Dependencies:** Requires source `sub/` fixture.
- **Integration role:** Confirms relative destination resolution from image root and directory creation semantics.
- **Risks:** Potential ambiguity around nesting (`/sub/...` vs `/sub/sub/...`) depending on how source directory name is preserved.
- **Study notes:** High-value comparison with `.2` for destination-root vs destination-subdir behavior.

---

## `Dockerfile.6` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.6`)
```dockerfile
FROM scratch
ADD sub/subdirectory.tar.gz /sub/
```

- **Purpose:** Tests archive auto-extraction into a non-root destination directory.
- **Important symbols/config:** Archive source plus destination `/sub/` should force creation/use of target dir before unpack.
- **Dependencies:** Same tar fixture as `.3`; depends on destination-path creation behavior.
- **Integration role:** Complements `.3` to verify destination remapping for extracted archive contents.
- **Risks:** Differences in whether archive root folder is preserved, and how collisions under `/sub/` are handled.
- **Study notes:** Compare extracted tree against `.3` to isolate destination-prefix effects.

---

## `Dockerfile.7` (`sources/virtualization-containers/buildah/tests/conformance/testdata/add/archive/Dockerfile.7`)
```dockerfile
FROM scratch
ADD sub/* /sub/
```

- **Purpose:** Tests wildcard source expansion in `ADD` into explicit destination directory.
- **Important symbols/config:** `sub/*` introduces glob expansion behavior prior to add/copy logic.
- **Dependencies:** Depends on fixture entries under `sub/` and deterministic glob matching.
- **Integration role:** Ensures Buildah handles wildcard inputs consistently in conformance scenarios.
- **Risks:** Glob ordering, inclusion of hidden files, and treatment of directories vs files may vary by implementation.
- **Study notes:** Compare with `.5` (no glob) to distinguish directory-copy semantics from expanded multi-source semantics.

