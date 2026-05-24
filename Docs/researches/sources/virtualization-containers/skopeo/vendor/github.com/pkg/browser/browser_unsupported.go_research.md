# Research: sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_unsupported.go

Source group: `group-037380-c90e9076e6cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/LICENSE`
- **Purpose**: BSD 2-Clause-style license text for `github.com/pkg/browser`.
- **Important symbols/config**: N/A (legal file).
- **Dependencies**: N/A.
- **Integration role**: Defines redistribution/warranty terms for this vendored dependency inside Skopeo.
- **Risks**: Compliance risk if copyright/conditions are removed in source/binary redistribution.
- **Study notes**: Standard permissive license with disclaimer of liability and warranties.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/README.md`
- **Purpose**: Package-level API summary for opening files/readers/URLs in a browser.
- **Important symbols/config**: `Stdout`, `Stderr`, `OpenFile`, `OpenReader`, `OpenURL`.
- **Dependencies**: Mentions import path `github.com/pkg/browser`; generated via `godoc2md`.
- **Integration role**: Human-facing contract for how vendored package should be used.
- **Risks**: README may drift from actual implementation if vendored code changes without docs refresh.
- **Study notes**: “browser choice is client dependent” is a key behavior constraint.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser.go`
- **Purpose**: Core shared logic and public API wrappers.
- **Important symbols/config**:
  - `Stdout`, `Stderr`: overridable command output sinks.
  - `OpenFile(path)`: converts to absolute path, opens via `file://`.
  - `OpenReader(r)`: writes reader to temp `browser.*.html`, then opens it.
  - `OpenURL(url)`: delegates to OS-specific `openBrowser`.
  - `runCmd(prog,args...)`: `exec.Command(...).Run()` using `Stdout`/`Stderr`.
- **Dependencies**: `fmt`, `io`, `ioutil`, `os`, `os/exec`, `filepath`.
- **Integration role**: Shared cross-platform entrypoints used with per-OS backend files.
- **Risks**:
  - Temp files created by `OpenReader` are not deleted.
  - Uses deprecated `ioutil.TempFile` (works but legacy API).
  - `file://` URL construction is simple string concat (no URL escaping).
- **Study notes**: Error messages are prefixed with `browser:` for temp-file workflow failures.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_darwin.go`
- **Purpose**: macOS backend for browser launch.
- **Important symbols/config**: `openBrowser(url)` calls `runCmd("open", url)`.
- **Dependencies**: macOS `open` command availability.
- **Integration role**: OS-specific implementation selected by Go build constraints (filename suffix).
- **Risks**: Fails if `open` is unavailable/blocked in execution environment.
- **Study notes**: Minimal wrapper; all process I/O behavior comes from shared `runCmd`.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_freebsd.go`
- **Purpose**: FreeBSD backend using `xdg-open`.
- **Important symbols/config**: Detects `exec.ErrNotFound` and returns FreeBSD-specific install hint.
- **Dependencies**: `errors`, `os/exec`, external `xdg-open` (`xdg-utils` from ports).
- **Integration role**: Improves UX with actionable error text on missing opener.
- **Risks**: Assumes `xdg-open` is the desired launcher; no provider fallback list.
- **Study notes**: Pattern repeats across BSD variants with platform-tailored package-manager hint.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_linux.go`
- **Purpose**: Linux backend with provider fallback sequence.
- **Important symbols/config**:
  - Provider list: `xdg-open`, `x-www-browser`, `www-browser`.
  - Uses `exec.LookPath` to find first available provider.
  - Returns `*exec.Error{Err: exec.ErrNotFound}` if none found.
- **Dependencies**: `os/exec`, `strings`, external browser-opener tools.
- **Integration role**: Most resilient Unix backend due to multi-provider fallback.
- **Risks**:
  - Provider ordering is opinionated; may pick non-GUI/browser behavior in some environments.
  - No contextual hint on how to install missing providers.
- **Study notes**: This is the only backend with explicit multi-command discovery logic.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_netbsd.go`
- **Purpose**: NetBSD backend using `xdg-open`.
- **Important symbols/config**: Missing-command error rewritten with `pkgsrc(7)` guidance.
- **Dependencies**: `errors`, `os/exec`, external `xdg-open`.
- **Integration role**: NetBSD-specific compatibility and operator guidance.
- **Risks**: Same single-provider limitation as other BSD files.
- **Study notes**: Error text is OS-tailored; behavior otherwise mirrors FreeBSD/OpenBSD.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_openbsd.go`
- **Purpose**: OpenBSD backend using `xdg-open`.
- **Important symbols/config**: Missing-command error includes ports(8) install hint.
- **Dependencies**: `errors`, `os/exec`, external `xdg-open`.
- **Integration role**: OpenBSD-specific launcher implementation.
- **Risks**: No fallback opener commands; strict dependency on `xdg-open`.
- **Study notes**: Same structure as FreeBSD/NetBSD backend with different hint text.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_unsupported.go`
- **Purpose**: Fallback for unsupported OS targets.
- **Important symbols/config**:
  - Build tag: `!linux,!windows,!darwin,!openbsd,!freebsd,!netbsd`.
  - Returns `fmt.Errorf(...runtime.GOOS...)`.
- **Dependencies**: `fmt`, `runtime`.
- **Integration role**: Ensures compile-time completeness and runtime clarity on unsupported platforms.
- **Risks**: Feature unavailable on any unlisted OS (explicit hard failure).
- **Study notes**: Build tags are the key mechanism selecting this file.

### `sources/virtualization-containers/skopeo/vendor/github.com/pkg/browser/browser_windows.go`
- **Purpose**: Windows backend using WinAPI shell execution.
- **Important symbols/config**:
  - Calls `windows.ShellExecute(...)` with `SW_SHOWNORMAL`.
  - Converts URL via `windows.StringToUTF16Ptr`.
- **Dependencies**: `golang.org/x/sys/windows`.
- **Integration role**: Native Windows launcher path without external command dependency.
- **Risks**:
  - Behavior depends on Windows shell association/configuration.
  - Uses WinAPI return semantics; caller gets raw error from `ShellExecute`.
- **Study notes**: Unlike Unix backends, this path avoids `runCmd` and does not use `Stdout`/`Stderr`.

