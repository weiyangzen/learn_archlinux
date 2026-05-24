# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/internal/oci_util.go

Source group: `group-027976-1894ce4dc7c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/internal/oci_util.go`

**Purpose**
- Provides OCI reference parsing/validation helpers used by internal OCI transport logic.
- Handles OS-specific path/reference semantics (Windows vs non-Windows).
- Separates responsibilities across:
  - image-name validation
  - path/image splitting
  - scope validation
  - `@index` source-index parsing

**Important symbols / configuration**
- Regex components for OCI image-name tokens:
  - `separator`, `alphanum`, `component`
  - `refRegexp` enforces `component(/component)*`
- Windows reference split regex:
  - `windowsRefRegexp = ^([a-zA-Z]:\\.+?):(.*)$`
- Key functions:
  - `ValidateImageName(image string) error`
  - `SplitPathAndImage(reference string) (path, image string)`
  - `ValidateOCIPath(path string) error`
  - `ValidateScope(scope string) error`
  - `ParseReferenceIntoElements(reference string) (dir, image string, index int, err error)`
- `parseOCIReferenceName` supports image selection by `@<non-negative-int>`.

**Dependencies**
- Standard library only: `errors`, `fmt`, `filepath`, `regexp`, `runtime`, `strconv`, `strings`.
- No external imports in this file.

**Integration role**
- Likely called by higher-level OCI transport/reference handlers before filesystem/image operations.
- Enforces canonical scope (`filepath.Clean(scope) == scope`) to prevent ambiguous policy matching.
- Encodes transport syntax decisions:
  - non-Windows: `path:image` split via first `:`
  - Windows: special handling for `C:\...:image`

**Risks / edge cases**
- `ValidateImageName` explicitly allows empty image; callers must decide if empty is acceptable.
- `SplitPathAndImageNonWindows` uses first `:`; malformed inputs with extra colons rely on later validation.
- Windows split regex requires backslash-style absolute path; UNC/alternate path forms may fail.
- `ValidateScope` rejects non-canonical paths; valid-but-unclean user input is hard-failed (with suggestion).
- Scope `/` is intentionally rejected on non-Windows to avoid collision with default empty scope.
- `parseOCIReferenceName` treats any `@...` as index mode; cannot represent image names beginning with `@`.

**Study notes**
- Cross-read callers of `ParseReferenceIntoElements` and `ValidateScope` to confirm expected empty-image behavior.
- Check transport docs/tests for accepted Windows path variants (drive-letter vs UNC).
- Verify whether annotation-spec-inspired `refRegexp` exactly matches project’s intended OCI image-name subset.

