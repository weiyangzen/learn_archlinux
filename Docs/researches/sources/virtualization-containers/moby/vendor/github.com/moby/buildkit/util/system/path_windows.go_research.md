# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/system/path_windows.go

Source group: `group-033699-19f76d623276`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/system/path.go`

- **Purpose**: Cross-OS path normalization utilities for BuildKit/Docker-style semantics (especially `WORKDIR`, `COPY`, `ADD`, and path validation across Linux/Windows clients/targets).
- **Important symbols/configuration**:
  - `DefaultPathEnvUnix`, `DefaultPathEnvWindows`, `DefaultPathEnv(os)` provide default executable `PATH` strings.
  - `NormalizePath(parent, newPath, inputOS, keepSlash)` is the core canonicalizer:
    - defaults `inputOS` to `"linux"`,
    - coerces separators with `ToSlash`,
    - removes/validates drive letters via `CheckSystemDriveAndRemoveDriveLetter`,
    - resolves relative paths against `parent`,
    - can preserve trailing slash semantics (`keepSlash`).
  - `NormalizeWorkdir(current, wd, inputOS)` wraps `NormalizePath` and converts to OS separators with `FromSlash`.
  - `IsAbs(pth, inputOS)` implements BuildKit-specific absolute-path logic (not raw Windows `filepath.IsAbs` behavior).
  - `CheckSystemDriveAndRemoveDriveLetter(path, inputOS, keepSlash)` enforces Windows rules:
    - only `C:` drive accepted,
    - UNC rejected,
    - strips drive letter,
    - preserves relative `C:somepath` meaning.
  - `cleanPath(..., keepSlash)` is `path.Clean`-style normalization with optional trailing slash retention.
- **Dependencies**: standard `path`, `strings`; external `github.com/pkg/errors`.
- **Integration role**: Shared low-level guardrail for path correctness before runtime-facing operations; keeps separator/drive handling consistent across mixed client/daemon OS combinations.
- **Risks/edge cases**:
  - Hard-coded system drive assumption (`C:` only) may reject legitimate non-default Windows setups.
  - UNC paths are intentionally unsupported.
  - Uses `path` (slash semantics) intentionally; misuse by callers expecting native `filepath` behavior can surprise.
  - `inputOS == ""` silently implies Linux.
- **Study notes**:
  - Key behavior is semantic normalization for container build context, not host-filesystem fidelity.
  - Read comments around `C:somepath` and UNC rejection; they explain most non-obvious decisions.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/system/path_unix.go`

- **Purpose**: Non-Windows implementation of absolute-path helpers for API symmetry.
- **Important symbols**:
  - `IsAbsolutePath(path string)` delegates to `filepath.IsAbs`.
  - `GetAbsolutePath(path string)` is a no-op passthrough on Unix.
- **Dependencies**: standard `path/filepath`.
- **Integration role**: Build-tagged (`//go:build !windows`) platform adapter so shared callers can invoke the same function names cross-platform.
- **Risks/edge cases**:
  - Minimal logic; correctness depends directly on Go stdlib behavior.
  - `GetAbsolutePath` name can be misleading on Unix since it does not force absolutization.
- **Study notes**:
  - This file is intentionally thin; most policy is centralized in `path.go`.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/system/path_windows.go`

- **Purpose**: Windows-specific absolute-path helpers, complementing generic normalization logic.
- **Important symbols/configuration**:
  - `DefaultSystemVolumeName = "C:"`.
  - `IsAbsolutePath(path)`:
    - `filepath.Clean`,
    - prepends `C:` when path starts with `\`,
    - then checks `filepath.IsAbs`.
  - `GetAbsolutePath(path)`:
    - `filepath.Clean`,
    - returns unchanged if already `C:...`,
    - otherwise prefixes `C:`.
- **Dependencies**: standard `path/filepath`, `strings`.
- **Integration role**: Platform shim for callers that need Windows-native absolute checks/prefixing behavior.
- **Risks/edge cases**:
  - Same `C:` assumption as generic logic; non-`C:` rooted environments may be problematic.
  - Prefixing rules are simple and may not cover all Windows path namespaces (device/UNC variants are handled/rejected elsewhere).
- **Study notes**:
  - Distinguish this file’s host-style helpers from `path.go`’s container-build semantic normalization.

