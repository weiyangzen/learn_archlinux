# Research: sources/virtualization-containers/moby/vendor/github.com/moby/sys/reexec/reexec_linux.go

Source group: `group-033845-3c4b0601f41d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/reexec/LICENSE`

**Purpose**
- Declares Apache License 2.0 terms for vendored `github.com/moby/sys/reexec` code.

**Important Terms / Configuration Impact**
- Grants broad copyright and patent rights (Sections 2–3), with patent grant termination on patent litigation.
- Redistribution conditions (Section 4): include license text, preserve notices, mark modified files, include NOTICE attributions when applicable.
- Warranty/liability disclaimers (Sections 7–8): software is provided “AS IS.”
- Trademark use is restricted (Section 6).

**Dependencies**
- No code/runtime dependency; legal/compliance dependency for distribution and modification workflows.

**Integration Role**
- Governs how this vendored package can be used, modified, and redistributed within the larger Moby/container stack.

**Risks**
- Compliance risk if redistributed binaries/source omit required license/notice or change attribution handling.
- Legal exposure if downstream assumes warranty contrary to disclaimer terms.

**Study Notes**
- For internal use, low friction.
- For shipping products, verify OSS attribution pipeline includes Apache-2.0 text and any required NOTICE content.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/reexec/reexec.go`

**Purpose**
- Implements busybox-style self-reexecution hooks so one binary can dispatch alternate init paths by `argv[0]`.
- Supports Go process-model workarounds where fork/exec behavior needs controlled reentry.

**Important Symbols / Configuration**
- `registeredInitializers map[string]func()`: global registry keyed by reexec name.
- `Register(name, initializer)`: registers handler; panics on duplicate name.
- `Init() bool`: looks up `os.Args[0]`; runs handler if present; returns whether handled.
- `Command(args ...string)`: returns platform-specific `*exec.Cmd` via `command(...)`.
- `Self() string`: Linux uses `/proc/self/exe`; non-Linux falls back to `naiveSelf()`.
- `naiveSelf()`: resolves `os.Args[0]` via `exec.LookPath` and `filepath.Abs`.

**Dependencies**
- Stdlib only: `fmt`, `os`, `os/exec`, `path/filepath`, `runtime`.
- Depends on OS-specific `command` implementation (`reexec_linux.go` vs `reexec_other.go`).

**Integration Role**
- Central API consumed by callers that:
  1. Register named bootstrap handlers early.
  2. Call `Init()` at process start to intercept reexec invocations.
  3. Spawn reexec children via `Command(...)`.

**Risks**
- Global mutable map is not synchronized; concurrent registration would race.
- `Register` panic on duplicate names can hard-fail startup.
- `Init` keying strictly on `os.Args[0]` is brittle if caller sets unexpected argv0.
- Non-Linux path resolution may differ across invocation contexts (PATH/relative cwd changes).

**Study Notes**
- Pattern assumes explicit process-start ordering: register first, then `Init()` early.
- Linux `/proc/self/exe` behavior is a deliberate robustness choice for upgraded/replaced binaries.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/reexec/reexec_linux.go`

**Purpose**
- Linux-specific constructor for reexec command with parent-death signaling.

**Important Symbols / Configuration**
- `command(args ...string) *exec.Cmd`:
  - `Path: Self()`
  - `Args: args`
  - `SysProcAttr.Pdeathsig = syscall.SIGTERM`

**Dependencies**
- `os/exec`, `syscall`.
- Relies on Linux kernel behavior for `Pdeathsig`.

**Integration Role**
- Ensures child gets `SIGTERM` when creating OS thread dies, reducing orphaned subprocess risk in daemon/container workflows.

**Risks**
- Behavior is thread-lifetime-sensitive (matches Go runtime caveat in `reexec.go` docs); incorrect thread management can produce surprising child termination behavior.
- Linux-only semantic; portability expectations must be guarded by build tags.

**Study Notes**
- This file is the key operational difference versus non-Linux builds.
- Useful to trace when debugging unexpected child exits in Linux process supervisors.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/reexec/reexec_other.go`

**Purpose**
- Non-Linux fallback for command creation.

**Important Symbols / Configuration**
- Build tag `//go:build !linux`.
- `command(args ...string) *exec.Cmd` sets only `Path` and `Args`; no `SysProcAttr` tuning.

**Dependencies**
- `os/exec`.

**Integration Role**
- Provides cross-platform compatibility for the same `Command(...)` API without Linux-specific process attributes.

**Risks**
- No parent-death signal equivalent here; child lifecycle behavior diverges from Linux.
- Cross-platform tests must account for differing process cleanup semantics.

**Study Notes**
- Minimal implementation by design.
- Any platform-specific lifecycle guarantees beyond Linux would need additional per-OS files.

