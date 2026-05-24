# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/internal/oci_util.go

Source group: `group-037507-ec377b0ebd27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/internal/oci_util.go`

### Purpose
Utility helpers for OCI transport reference parsing/validation in vendored `go.podman.io/image` code. It normalizes how a reference is split into `path:image`, validates image names and policy scopes, and supports OS-specific path semantics (especially Windows drive letters).

### Important Symbols / Configuration
- `separator`, `alphanum`, `component`: regex building blocks matching OCI annotation/image-name-like components.
- `refRegexp`: validates image name format (`component(/component)*`).
- `windowsRefRegexp`: splits Windows refs of form `C:\path:tag-or-image`.
- `ValidateImageName(image)`: allows empty image; otherwise enforces `refRegexp`.
- `SplitPathAndImage(reference)`: OS dispatch.
  - Windows: `splitPathAndImageWindows` via `windowsRefRegexp`.
  - Non-Windows: first `:` split via `strings.Cut`.
- `ValidateOCIPath(path)`: colon rules differ by OS.
  - Windows: max one `:`.
  - Non-Windows: no `:`.
- `ValidateScope(scope)`: validates absolute scope path + canonical form (`filepath.Clean(scope) == scope`).
  - Windows absolute check: regex `^[a-zA-Z]:\\`.
  - Non-Windows absolute check: must start with `/`, and rejects `/` specifically (forces use of empty generic scope).
- `parseOCIReferenceName(image)`: supports special `@<index>` source-index syntax; rejects non-integer/negative.
- `ParseReferenceIntoElements(reference)`: returns `(dir, image, index)` by combining split + parse.

### Dependencies
- Stdlib only: `errors`, `fmt`, `filepath`, `regexp`, `runtime`, `strconv`, `strings`.
- Uses `runtime.GOOS` branches, so behavior is compile/runtime-platform dependent.

### Integration Role
Likely called by higher-level OCI transport/reference and policy code to:
- Interpret user-provided OCI refs,
- Enforce consistent path/image rules before image operations,
- Map references to either image-name mode or source-index mode (`@N`) for multi-source layouts.

### Risks / Edge Cases
- Non-Windows splitting on first `:` can misparse unusual refs containing colons in path-like inputs.
- Windows parsing depends on strict regex shape; non-matching refs fall back to `(reference, "")`, which can defer failure downstream.
- `ValidateImageName` accepts empty image intentionally; callers must ensure emptiness is semantically valid.
- Scope canonicalization rejects non-clean paths; may surprise users with equivalent-but-noncanonical input.
- Scope checks are string-based (not filesystem existence/permission checks).

### Study Notes
- This file combines syntax validation and semantic conventions; review callers to see where empty image or `@index` are permitted.
- Windows/non-Windows divergence is central; test matrices should include both platforms.
- The special rejection of non-Windows scope `/` is a policy design choice to avoid collision with default scope `""`.

