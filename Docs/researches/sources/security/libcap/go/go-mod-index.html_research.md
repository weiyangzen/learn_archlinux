# Research: sources/security/libcap/go/go-mod-index.html

Source group: `group-026761-8ff51a97e8eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/libcap/go/.gitignore`
- **Purpose:** Ignores local build/test artifacts for Go package validation and helper binaries.
- **Important symbols/configuration:** Lists stamp files (`PSXGOPACKAGE`, `CAPGOPACKAGE`), generated source (`good-names.go`), built test tools (`compare-cap`, `psx-signals`, etc.), `vendor`, and `go.sum`.
- **Dependencies:** Mirrors Makefile targets; ignore list is coupled to names of binaries/scripts produced there.
- **Integration role:** Keeps repository clean while allowing many ad-hoc test executables in this directory.
- **Risks:** If target names change in `Makefile` without updating ignore rules, build artifacts may pollute commits.
- **Study notes:** This list is also an inventory of expected local test/program outputs.

## FILE: `sources/security/libcap/go/Makefile`
- **Purpose:** Orchestrates building/testing Go wrappers (`cap`, `psx`) against local libcap C libs, plus example/test programs.
- **Important symbols/configuration:**  
  - `IMPORTDIR=kernel.org/pub/linux/libs/security/libcap`  
  - `DEPS=../libcap/libcap.a ../libcap/libpsx.a`  
  - vendor symlink strategy under `vendor/$(IMPORTDIR)`  
  - stamp targets `PSXGOPACKAGE`, `CAPGOPACKAGE`  
  - `CGO_REQUIRED` switches cgo/non-cgo coverage.
- **Dependencies:** `../libcap`, `../psx`, `../cap`, `../goapps/*`, `../progs/tcapsh-static`, Go toolchain, cgo toolchain, optional sudo/setcap.
- **Integration role:** Acts as compatibility harness: validates Go API behavior, C interop, privilege transitions, and historical bug reproducers.
- **Risks:**  
  - Symlinked vendor layout can be brittle across environments/tools.  
  - Tests mutate process/file capabilities and may require elevated privilege.  
  - Behavior depends heavily on Go runtime version (`AllThreadsSyscall`, old deadlock cases).  
- **Study notes:** `sudotest` is the deepest end-to-end path; `good-names.go` target verifies generated names against checked-in `../cap/names.go`.

## FILE: `sources/security/libcap/go/b210613.go`
- **Purpose:** Minimal reproducer/guard for kernel bugzilla issue 210613.
- **Important symbols/configuration:** `cap.ModeNoPriv.Set()` is the single behavioral check.
- **Dependencies:** Go `cap` package only.
- **Integration role:** Built/executed in privileged test flow (`sudotest`) as a regression check.
- **Risks:** Assumes runtime supports secure mode transition semantics expected by libcap.
- **Study notes:** “PASS” means privilege drop API succeeded, not broad system validation.

## FILE: `sources/security/libcap/go/b215283.go`
- **Purpose:** Reproducer for bugzilla issue 215283 around launcher/capability/secbits interactions.
- **Important symbols/configuration:**  
  - `secbits = cap.SecbitNoRoot | cap.SecbitNoSetUIDFixup`  
  - preconditions: `Permitted` includes `SETPCAP`, `GetSecbits()==0`  
  - uses `cap.FuncLauncher(...).Launch(nil)` then sets securebits.
- **Dependencies:** `cap` package, privileged execution context.
- **Integration role:** `sudotest` scenario validating post-launch capability state and securebits behavior.
- **Risks:** Fails fast outside required privilege baseline; behavior is environment-sensitive (kernel/security config).
- **Study notes:** The launcher call to `cap.NewSet().SetProc()` intentionally strips caps during launch path.

## FILE: `sources/security/libcap/go/cgo-required.sh`
- **Purpose:** Runtime probe deciding whether cgo-backed `psx` path is required.
- **Important symbols/configuration:** Greps `go doc syscall` for `AllThreadsSyscall`; prints `1` when missing (cgo required), else `0`.
- **Dependencies:** `go` tool availability and docs output format.
- **Integration role:** External helper likely feeding `CGO_REQUIRED` decision in build/test scripts.
- **Risks:** Heuristic depends on doc text presence, not direct compile/runtime feature check.
- **Study notes:** Encodes compatibility workaround for older Go releases lacking robust all-thread syscall support.

## FILE: `sources/security/libcap/go/compare-cap.go`
- **Purpose:** Deep interoperability test between Go `cap` package and C `libcap`.
- **Important symbols/configuration:**  
  - cgo includes `sys/capability.h`; links `-L../libcap -lcap`.  
  - Key flows: text/binary import-export parity, mode parity (`cap_get_mode`), IAB parity, file caps ops (`SetFile`/`SetFd`), process mode transitions.
- **Dependencies:** cgo toolchain, local `libcap` static/shared artifacts, sufficient privileges for file/process capability mutation.
- **Integration role:** Core sanity/compatibility executable in `test`; exercises both API surfaces and serialized forms.
- **Risks:**  
  - Mutates file capabilities on `os.Args[0]` (test binary), requiring careful execution context.  
  - Privileged branches may skip partially, reducing coverage when unprivileged.  
  - Contains a likely formatting bug: `log.Fatal("uid=99 did not take: got=%d", u)` (uses `Fatal` not `Fatalf`).
- **Study notes:** The randomized-ish loop over capability bits is a strong regression net for parse/string/export consistency across Go/C.

## FILE: `sources/security/libcap/go/go-mod-index.html`
- **Purpose:** Go module discovery landing page with `go-import` metadata.
- **Important symbols/configuration:** `<meta name="go-import" content="kernel.org/pub/linux/libs/security/libcap git https://git.kernel.org/...">`.
- **Dependencies:** Hosted at module path domain for `go get` metadata resolution.
- **Integration role:** Bridges module path to canonical git repo; also redirects humans to project page.
- **Risks:** If metadata or redirect target drifts, module resolution/docs discoverability break.
- **Study notes:** Machine-facing line is the `go-import` meta tag; refresh redirect is secondary.

## FILE: `sources/security/libcap/go/go.mod`
- **Purpose:** Local module file for building test programs in this directory.
- **Important symbols/configuration:** `module main`, `go 1.11`, requires `cap` and `psx` at `v1.2.78`.
- **Dependencies:** Module versions are pinned; Makefile overlays with vendored symlink tree.
- **Integration role:** Primarily build harness metadata, not the published module identity for `cap`/`psx`.
- **Risks:** Old `go 1.11` baseline may affect modern tooling behavior; version pins must align with source tree during local validation.
- **Study notes:** Makefile’s `-mod=vendor` path and handcrafted `vendor/modules.txt` are central, not normal `go mod vendor`.

## FILE: `sources/security/libcap/go/iaber.go`
- **Purpose:** Tests IAB (Inheritable/Ambient/Bounding) setting across exec.
- **Important symbols/configuration:**  
  - Parses IAB text from argv (`cap.IABFromText`)  
  - Applies with `iab.SetProc()`  
  - Re-execs self via `syscall.Exec` to inspect post-exec behavior.
- **Dependencies:** `cap` package, privilege to `SetUID(1)` and manipulate capability vectors.
- **Integration role:** Used in `sudotest` with expected pass/fail IAB combinations.
- **Risks:** Hardcoded UID transition to `1` can fail in restricted environments; exec replaces process and logs can be sparse if failure occurs early.
- **Study notes:** Behavior verification is mostly external (exit code and calling script expectations), not internal assertions.

## FILE: `sources/security/libcap/go/mismatch.go`
- **Purpose:** Minimal program expected to reveal inconsistent syscall results via `psx` path.
- **Important symbols/configuration:** single call `psx.Syscall3(SYS_GETTID, ...)`.
- **Dependencies:** `psx` package and underlying all-thread syscall machinery.
- **Integration role:** Built/run in tests where success criterion is *failure/panic behavior* (`./mismatch || exit 0 ; exit 1` pattern in Makefile).
- **Risks:** Semantics are intentionally counterintuitive; easy to misread as ordinary success test.
- **Study notes:** This is a negative/regression test for mismatch detection logic, not an API usage sample.

## FILE: `sources/security/libcap/go/mknames.go`
- **Purpose:** Generates Go capability name/constants source from C header plus per-capability docs.
- **Important symbols/configuration:** flags `--header`, `--textdir`; emits `NamedCount`, const block, `names` and `bits` maps.
- **Dependencies:** `cap_names.h`, docs files like `<textdir>/<index>.txt`, `gofmt` in Makefile pipeline.
- **Integration role:** Produces `good-names.go`; output diffed against `../cap/names.go` to enforce sync with upstream capability names/docs.
- **Risks:**  
  - Strict doc format assumption (`line starts with "Allows "`) can break generation.  
  - Uses deprecated `ioutil` APIs (functional but legacy).  
  - Header parsing is quote-based and simplistic.
- **Study notes:** This tool encodes documentation into generated comments, not just symbol lists.

## FILE: `sources/security/libcap/go/ok.go`
- **Purpose:** Trivial zero-exit binary for launcher/chroot tests.
- **Important symbols/configuration:** immediate `os.Exit(0)`.
- **Dependencies:** none beyond standard library.
- **Integration role:** Target process for `try-launching` chroot/exec checks.
- **Risks:** Must be built as intended by harness (comment indicates static-link expectation).
- **Study notes:** Serves as deterministic “known-good command” in privilege-transition scenarios.

## FILE: `sources/security/libcap/go/psx-fd.go`
- **Purpose:** Reproducer for historical Go deadlock around psx/all-thread syscall and fd operations.
- **Important symbols/configuration:** concurrent `r.Read(...)` goroutine + `psx.Syscall3(SYS_PRCTL, PR_SET_KEEPCAPS, ...)`.
- **Dependencies:** `psx` package, syscall `prctl`, scheduler/runtime behavior.
- **Integration role:** Run under timeout in tests; comment in Makefile documents known failures on older Go.
- **Risks:** Intentionally timing-sensitive (`Sleep(500ms)`), so flaky characteristics are expected across runtimes/platforms.
- **Study notes:** Useful for runtime compatibility matrix work rather than core feature validation.

## FILE: `sources/security/libcap/go/psx-signals.go`
- **Purpose:** Ensures psx syscall mechanism coexists with Go signal handling.
- **Important symbols/configuration:** toggles `PR_SET_KEEPCAPS` repeatedly via `psx.Syscall3`; watches `os.Interrupt` channel for unexpected delivery.
- **Dependencies:** `psx`, signal subsystem, `syscall` PRCTL support.
- **Integration role:** Standard test executable (`test` target) and optional cgo-variant comparison.
- **Risks:** Signal behavior can vary by environment/test harness interference.
- **Study notes:** Validation criterion is absence of stray signals during toggling window.

## FILE: `sources/security/libcap/go/try-launching.go`
- **Purpose:** Exercises `cap.Launcher` API across normal and privileged launch scenarios.
- **Important symbols/configuration:**  
  - Checks `cap.LaunchSupported` gate.  
  - Scenario table drives args, expected failure, chroot, uid/gid/groups, mode (`ModeNoPriv`), IAB text.  
  - Uses `SetChroot`, `SetUID`, `SetGroups`, `SetMode`, `SetIAB`, then `Launch` and `Wait4`.
- **Dependencies:** `cap` package, local binaries (`go/ok`, `progs/tcapsh-static`), privilege/capability state.
- **Integration role:** Major integration/regression test for launcher thread-safety and process-attribute application.
- **Risks:**  
  - Path derivation from cwd string slicing (`LastIndex("/")`) is brittle.  
  - Outcome depends on UID and bounding set (`SYS_ADMIN`) at runtime.  
  - Parallel child launches increase nondeterminism in constrained environments.
- **Study notes:** Includes negative expectations (`fail` flag), so some launch failures are intended and required.

