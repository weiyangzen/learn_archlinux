# Research: sources/virtualization-containers/containerd/contrib/apparmor/apparmor_fuzzer_test.go

Source group: `group-028354-bacc580d696c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/contrib/apparmor/apparmor.go`
- **Purpose**: Linux-only AppArmor helpers that integrate with containerd OCI spec option flow. Sets a specific profile or ensures/loading a generated default profile, then assigns it to `spec.Process.ApparmorProfile`.
- **Important symbols/config**:
  - `WithProfile(profile string) oci.SpecOpts`: directly sets `s.Process.ApparmorProfile`.
  - `WithDefaultProfile(name string) oci.SpecOpts`: calls `LoadDefaultProfile(name)` first, then sets profile name.
  - `LoadDefaultProfile(name string)`: checks `isLoaded`, generates profile data via `loadData`, writes temp file under `XDG_RUNTIME_DIR`, calls `generate` and `load`.
  - `DumpDefaultProfile(name string)`: renders template to string for inspection/debugging.
- **Dependencies**:
  - Internal package functions from `template.go`: `isLoaded`, `loadData`, `generate`, `load`.
  - containerd OCI APIs (`oci.SpecOpts`, container object) and OCI runtime spec (`specs.Spec`).
  - OS temp-file + env usage (`os.CreateTemp`, `XDG_RUNTIME_DIR`).
- **Integration role**: Adapter layer between containerd spec mutation and AppArmor profile lifecycle (generate/load/use).
- **Risks**:
  - Assumes `s.Process` is non-nil before assignment.
  - `XDG_RUNTIME_DIR` may be unset/invalid; temp creation can fail.
  - Runtime dependence on kernel/AppArmor state and parser availability.
- **Study notes**: This file is orchestration glue; profile content and parser interactions live in `template.go`.

---

### `sources/virtualization-containers/containerd/contrib/apparmor/apparmor_fuzzer_test.go`
- **Purpose**: Fuzz harness for `LoadDefaultProfile` robustness on Linux builds.
- **Important symbols/config**:
  - `FuzzLoadDefaultProfile`: writes fuzz bytes to a temp file, then calls `LoadDefaultProfile("fuzz_file")`.
- **Dependencies**:
  - Go fuzzing (`testing.F`), temp filesystem (`t.TempDir`, `os.CreateTemp`), production API (`LoadDefaultProfile`).
- **Integration role**: Crash-resistance signal for profile loading path.
- **Risks**:
  - Input bytes are not directly passed into parser path in a controlled way; coverage may be shallow for true parser/content edge cases.
  - Errors are mostly ignored in setup, so many fuzz cases may short-circuit.
- **Study notes**: Good as a safety net, but not a strong semantic validator of generated profile correctness.

---

### `sources/virtualization-containers/containerd/contrib/apparmor/apparmor_test.go`
- **Purpose**: Linux test for default profile generation/dump path.
- **Important symbols/config**:
  - `TestDumpDefaultProfile`: skips if `apparmor_parser --version` fails; then calls `DumpDefaultProfile`.
- **Dependencies**:
  - `aaParser` from `template.go`, plus `DumpDefaultProfile`.
- **Integration role**: Environment-aware smoke test ensuring template generation works when parser tooling exists.
- **Risks**:
  - Not asserting profile contents; mostly verifies no error.
  - Test behavior depends on host availability of `apparmor_parser`.
- **Study notes**: Useful for quick compatibility checks, limited as regression detector for template detail changes.

---

### `sources/virtualization-containers/containerd/contrib/apparmor/apparmor_unsupported.go`
- **Purpose**: Non-Linux fallback stubs (`//go:build !linux`) that explicitly fail.
- **Important symbols/config**:
  - `WithProfile` and `WithDefaultProfile` both return `errors.New("apparmor is not supported")`.
- **Dependencies**:
  - Same API signatures as Linux version for cross-platform compile compatibility.
- **Integration role**: Prevents silent no-op behavior on unsupported platforms; forces caller to handle unsupported AppArmor.
- **Risks**:
  - Message is generic; callers may need platform-aware handling for better UX.
- **Study notes**: Build-tag split maintains identical public API while changing behavior by OS.

---

### `sources/virtualization-containers/containerd/contrib/apparmor/template.go`
- **Purpose**: Core Linux implementation for constructing/loading AppArmor profiles from a template, with host macro detection and daemon-profile context.
- **Important symbols/config**:
  - `defaultTemplate`: full AppArmor policy template, including signal, `/proc`, `/sys`, mount, ptrace restrictions.
  - `data` struct: `Abi`, `Name`, `Imports`, `InnerImports`, `DaemonProfile`, `RootlessKit`.
  - `cleanProfileName`: strips suffix (e.g., `" (enforce)"`), defaults empty to `"unconfined"`.
  - `loadData(name)`: fills template data; checks macro files under `/etc/apparmor.d`, reads `/proc/self/attr/current`, resolves `rootlesskit` path.
  - `generate`: executes text/template.
  - `load`: invokes `apparmor_parser -Kr <path>`.
  - `isLoaded`: scans `/sys/kernel/security/apparmor/profiles` for existing profile prefix match.
- **Dependencies**:
  - OS/kernel files (`/etc/apparmor.d`, `/proc/self/attr/current`, `/sys/kernel/security/apparmor/profiles`).
  - External binary `apparmor_parser`; optional `rootlesskit`.
  - `github.com/containerd/log` for debug logging.
- **Integration role**: Implements the actual profile model + load mechanics used by `LoadDefaultProfile` in `apparmor.go`.
- **Risks**:
  - Heavy host-environment coupling (filesystem paths, securityfs availability, parser binary).
  - Prefix matching in `isLoaded` assumes profile format includes `"name "` prefix.
  - Template policy drift risk: comment notes code is copied from Docker/Moby and should be kept upstream-aligned.
- **Study notes**:
  - This is the critical file for security posture; template edits should be reviewed as policy changes.
  - `-Kr` parser flags are part of load semantics; worth checking AppArmor parser docs when debugging load issues.

---

### `sources/virtualization-containers/containerd/contrib/apparmor/template_test.go`
- **Purpose**: Unit test for profile-name normalization logic.
- **Important symbols/config**:
  - `TestCleanProfileName`: validates empty/default behavior and stripping of enforcement suffix.
- **Dependencies**:
  - `github.com/stretchr/testify/assert`.
  - `cleanProfileName` from `template.go`.
- **Integration role**: Guards a small but important sanitization helper used when deriving daemon profile names.
- **Risks**:
  - Narrow scope; does not cover broader `loadData` behavior or unusual profile string formats beyond tested cases.
- **Study notes**: Fast deterministic test; useful anchor when refactoring profile-name parsing logic.

