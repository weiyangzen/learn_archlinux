# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/internal/oci_util.go

Source group: `group-035697-1392823b3f43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/internal/oci_util.go`

### Purpose
Utility layer for parsing and validating OCI transport references in Podman’s vendored `go.podman.io/image` code. It separates filesystem location from image selector and enforces platform-specific path/scope rules.

### Important symbols and configuration
- `separator`, `alphanum`, `component`: regex fragments encoding OCI annotation/name token rules.
- `refRegexp`: validates image names (`component(/component)*`).
- `windowsRefRegexp`: splits `C:\path:tagOrIndex` safely on Windows.
- `ValidateImageName(image string) error`:
  - Accepts empty image name (`""`) as valid.
  - Rejects non-matching names with `Invalid image ...`.
- `SplitPathAndImage(reference string) (path, image string)`:
  - Dispatches by `runtime.GOOS`.
  - Non-Windows: `strings.Cut(reference, ":")`.
  - Windows: regex capture to avoid drive-letter colon ambiguity.
- `ValidateOCIPath(path string) error`:
  - Non-Windows: forbids any colon in path.
  - Windows: allows one colon (drive), rejects more.
- `ValidateScope(scope string) error`:
  - OS-specific absolute path checks.
  - Canonicalization check via `filepath.Clean(scope)`; rejects non-canonical inputs.
  - Non-Windows special-case: rejects `/` (must use empty generic scope instead).
- `parseOCIReferenceName(image string) (img string, index int, err error)`:
  - Supports `@<int>` source-index syntax.
  - Enforces non-negative integer.
- `ParseReferenceIntoElements(reference string) (dir, image string, index int, err error)`:
  - Main split/parse entrypoint returning path, image name, optional source index.

### Dependencies
- Standard library only: `errors`, `fmt`, `filepath`, `regexp`, `runtime`, `strconv`, `strings`.
- No direct external package dependencies inside this file.

### Integration role
Likely called by OCI transport/policy parsing paths before image lookup/copy operations. It acts as a guardrail around ambiguous reference formats, especially across Windows vs non-Windows path semantics, and normalizes policy scope behavior.

### Risks and edge cases
- `ValidateImageName` allowing empty image may be intentional for defaults, but can hide missing-input bugs if callers expect strictness.
- `strings.Cut(..., ":")` on non-Windows splits at first colon; references containing extra colons in path are invalidated later, so caller order matters.
- `ValidateScope` canonical check is strict (`cleaned != scope`), so harmless formatting differences are rejected; good for policy determinism but may surprise users.
- Windows parsing depends on `windowsRefRegexp` shape; unusual UNC or extended-length path formats may need separate handling (not visible here).

### Study notes
- Sentinel behavior: source index defaults to `-1` (no `@index` provided).
- Validation is layered:
  1. split reference,
  2. parse image/index,
  3. validate name/path/scope as needed by caller.
- Error messages are user-facing and specific; useful for tracing expected reference syntax quickly.

