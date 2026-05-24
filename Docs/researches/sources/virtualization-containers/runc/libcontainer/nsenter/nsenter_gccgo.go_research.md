# Research: sources/virtualization-containers/runc/libcontainer/nsenter/nsenter_gccgo.go

Source group: `group-037043-34c9167abc19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/runc/libcontainer/nsenter/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/README.md)
- **Purpose:** Explains why `nsenter` is a cgo-based pre-Go-runtime hook used by runc to perform namespace setup safely (before Go creates multiple threads).
- **Important symbols/config:** `_LIBCONTAINER_INITPIPE` carries the bootstrap FD; `nsexec()` reads namespace paths, clone flags, uid/gid maps, console path, then does `setns(2)` + `clone(2)`.
- **Dependencies:** Linux namespace syscalls, cgo constructor behavior, parent process passing inherited FDs and env.
- **Integration role:** Documents required side-effect import (`import _ "…/nsenter"`) when using `libcontainer` directly; missing import breaks re-exec namespace join flow.
- **Risks:** If constructor does not run, container init proceeds without required namespace transitions; PID namespace entry still requires fork even without `CLONE_NEW*`.
- **Study notes:** Good high-level map for reading `nsexec.c`; keep in mind this file describes control flow assumptions that tests and Go glue rely on.

## [sources/virtualization-containers/runc/libcontainer/nsenter/escape.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/escape.c)
- **Purpose:** Escapes strings into JSON-safe form for logging.
- **Important symbols/config:** `need_escape()`, `hex()`, `escape_json_string(char *s)`; special handling includes control chars and `DEL` (`0x7f`) via `\u00xx`.
- **Dependencies:** `malloc/free/strdup`, optional `ESCAPE_TEST` assertions.
- **Integration role:** Called from logging path (`log.c`) before JSON log emission to avoid malformed structured logs.
- **Risks:** Ownership contract is strict (`s` must be heap-allocated, function may free/replace it); signed `char` behavior is handled but still subtle for non-ASCII bytes.
- **Study notes:** Two-pass design (count then emit) minimizes realloc churn and is assertion-checked for sync between counting and encoding logic.

## [sources/virtualization-containers/runc/libcontainer/nsenter/getenv.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/getenv.c)
- **Purpose:** Parses env vars as non-negative integers with strict validation.
- **Important symbols/config:** `getenv_int(const char *name)`; returns `-ENOENT` for missing/empty vars, otherwise parsed value.
- **Dependencies:** `getenv`, `strtol`, `errno` semantics via `bail(...)` from `log.h`.
- **Integration role:** Used by startup/logging code for FDs and log level (`_LIBCONTAINER_INITPIPE`, `_LIBCONTAINER_LOGPIPE`, `_LIBCONTAINER_LOGLEVEL`).
- **Risks:** Parse failures are fatal (`bail` exits), so malformed env immediately aborts init.
- **Study notes:** Small but security-relevant: avoids silently accepting partial numeric strings.

## [sources/virtualization-containers/runc/libcontainer/nsenter/getenv.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/getenv.h)
- **Purpose:** Declares `getenv_int` and its contract.
- **Important symbols/config:** Explicit API behavior around `-ENOENT` and fatal bailout on invalid/out-of-range values.
- **Dependencies:** Shared by `getenv.c`, `log.c`, and `nsexec.c`.
- **Integration role:** Centralizes env parsing semantics for early init code.
- **Risks:** Header comment says out-of-range bails, but implementation relies on `strtol` to `int` assignment details; worth cross-checking overflow handling paths.
- **Study notes:** Good place to verify expected behavior before editing env-driven logic.

## [sources/virtualization-containers/runc/libcontainer/nsenter/log.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/log.c)
- **Purpose:** Implements structured logging over an inherited pipe FD.
- **Important symbols/config:** `logfd`, `loglevel` (default `DEBUG`), `setup_logpipe()`, `write_log(level, fmt, ...)`, `current_stage` tag from `nsexec.c`.
- **Dependencies:** `getenv_int`, `escape_json_string`, `write(2)`, `asprintf/vasprintf`.
- **Integration role:** Provides stage-aware JSON line logs consumed by parent/test code when `_LIBCONTAINER_LOGPIPE` is present.
- **Risks:** Best-effort writes ignore short/failed writes (diagnostics loss); unvalidated `level` indexing into `level_str` assumes callers use valid constants.
- **Study notes:** Log message shape is fixed JSON with `level` and `msg`, useful for test decoding and external log parsing.

## [sources/virtualization-containers/runc/libcontainer/nsenter/log.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/log.h)
- **Purpose:** Defines log levels, APIs, and fatal macros.
- **Important symbols/config:** `PANIC..TRACE`, `setup_logpipe`, `write_log`, `bailx`, `bail`.
- **Dependencies:** `stdio`, `stdlib` exit behavior, `logfd` external state.
- **Integration role:** Used across nsenter C files for uniform fatal/error handling before Go runtime handoff.
- **Risks:** `bail/bailx` always terminate (`exit(1)`), so transient errors in early setup are unrecoverable by design.
- **Study notes:** `bail` appends `: %m` (errno string), which is key for low-level syscall diagnostics.

## [sources/virtualization-containers/runc/libcontainer/nsenter/namespace.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/namespace.h)
- **Purpose:** Provides `CLONE_NEW*` constants with compatibility fallbacks.
- **Important symbols/config:** `CLONE_NEWNS`, `CLONE_NEWUSER`, `CLONE_NEWPID`, `CLONE_NEWTIME`, etc.
- **Dependencies:** `<sched.h>` and Linux UAPI expectations.
- **Integration role:** Lets `nsexec.c` compile against environments missing newer namespace constants.
- **Risks:** Fallback constants must match kernel ABI exactly; wrong values would corrupt unshare/setns behavior.
- **Study notes:** This header is portability scaffolding, not business logic, but critical for cross-distro builds.

## [sources/virtualization-containers/runc/libcontainer/nsenter/nsenter.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/nsenter.go)
- **Purpose:** Linux (non-gccgo) cgo bridge that registers a constructor calling `nsexec()` before Go runtime init.
- **Important symbols/config:** Build tag `linux && !gccgo`; C constructor `init()` invokes `nsexec()`.
- **Dependencies:** cgo and linked C objects in package.
- **Integration role:** This file is the trigger point making nsenter side effects happen on package import.
- **Risks:** Any build/tag/cgo misconfiguration prevents constructor execution and breaks namespace setup path.
- **Study notes:** Minimal file, but semantically central to whole mechanism.

## [sources/virtualization-containers/runc/libcontainer/nsenter/nsenter_gccgo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/nsenter_gccgo.go)
- **Purpose:** gccgo-specific variant ensuring constructor linkage despite optimizer/linker behavior.
- **Important symbols/config:** Build tag `linux && gccgo`; exported `AlwaysFalse`; conditional call to `C.init()` in Go `init()`.
- **Dependencies:** gccgo bug workaround (`65134`) and cgo bridge.
- **Integration role:** Prevents constructor from being dropped in gccgo builds.
- **Risks:** If workaround removed/changed incorrectly, gccgo builds may silently skip pre-runtime `nsexec()`.
- **Study notes:** Pattern is intentionally odd; preserve unless gccgo behavior is revalidated.

## [sources/virtualization-containers/runc/libcontainer/nsenter/nsenter_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/nsenter_test.go)
- **Purpose:** Validates nsenter bootstrap behavior, namespace-path error handling, and child logging JSON format.
- **Important symbols/config:** Tests `TestNsenterValidPaths`, `InvalidPaths`, `IncorrectPathType`, `ChildLogging`; env `_LIBCONTAINER_INITPIPE=3`, optional `_LIBCONTAINER_LOGPIPE=4`.
- **Dependencies:** `libcontainer` netlink message types, `vishvananda/netlink/nl`, `golang.org/x/sys/unix`, socketpair-based IPC.
- **Integration role:** End-to-end-ish checks for cgo constructor path by re-executing current test binary (`nsenter-exec` prefix pattern).
- **Risks:** Test fragility around host namespace permissions/capabilities and process timing; helper `init()` exits early for prefixed argv.
- **Study notes:** `reapChildren` confirms PID JSON contract (`stage1_pid`, `stage2_pid`) from `nsexec.c`.

## [sources/virtualization-containers/runc/libcontainer/nsenter/nsexec.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/libcontainer/nsenter/nsexec.c)
- **Purpose:** Core pre-runtime namespace/bootstrap engine for runc init: parse config, join/unshare namespaces, set ID maps, coordinate multi-stage fork/clone, then return only final child to Go runtime.
- **Important symbols/config:** `nsexec()`, stage constants (`STAGE_PARENT/CHILD/INIT`), sync protocol enum (`SYNC_*`), netlink attrs (`CLONE_FLAGS_ATTR`, `NS_PATHS_ATTR`, `UIDMAP_ATTR`, etc.), global `current_stage`.
- **Dependencies:** Heavy Linux syscall surface (`setns`, `unshare`, `clone`, `prctl`, `/proc/*` writes, `setgroups`), logging/env helpers, namespace constants header.
- **Integration role:** Executes via cgo constructor; receives bootstrap over `_LIBCONTAINER_INITPIPE`; emits PID JSON and logs back to parent; implements rootless/userns/timens plumbing needed by higher-level `libcontainer` init flow.
- **Risks:** Complex staged control flow (setjmp/longjmp + double-fork + IPC) is hard to reason about; strict fatal-on-error behavior; netlink parsing trusts internal message shape; namespace ordering bugs can create subtle privilege/SELinux regressions.
- **Study notes:** Key conceptual model is 3-stage handshake:
  1. stage-0 supervises and writes uid/gid mappings,
  2. stage-1 performs setns/unshare and spawns final init child,
  3. stage-2 performs final credential/session setup then hands off to Go runtime.

