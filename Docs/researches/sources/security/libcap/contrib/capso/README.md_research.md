# Research: sources/security/libcap/contrib/capso/README.md

Source group: `group-026755-f2a194e2c40a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/contrib/capso/.gitignore`
- **Purpose**: Keeps locally built artifacts out of version control.
- **Important entries**:
  - `capso.so`: built shared object with file capability.
  - `bind`: demo executable.
- **Integration role**: Confirms this directory is intended for local build/test of a capability-enabled `.so`.
- **Risks**:
  - No ignore for `capso.o`; object file may appear as untracked noise.
- **Study notes**:
  - Artifact names align with `Makefile` targets (`bind`, `capso.so`).

### `sources/security/libcap/contrib/capso/Makefile`
- **Purpose**: Builds demo binary and capability-bearing shared object, linking against libcap.
- **Important symbols/config**:
  - `CFLAGS += -fPIC $(CAPSO_DEBUG)` enforces PIC for `.so`.
  - `bind: bind.c capso.so` links demo against generated `capso.so` and `-lcap`.
  - `capso.o` compile defines:
    - `LIBCAP_VERSION="libcap-$(VERSION).$(MINOR)"`
    - `SHARED_LOADER="$(cat ../../libcap/loader.txt)"`
  - `capso.so` link uses `-ldl` and entry override `-Wl,-e,__so_start`.
  - Post-link: `sudo setcap cap_net_bind_service=p $@`.
- **Dependencies**:
  - `../../Make.Rules`, `../../libcap/loader.txt`, headers in `../../libcap`, system linker/cap tooling.
- **Integration role**:
  - Demonstrates libcap’s “shared object executable entry” flow by producing an `.so` callable both as library and helper executable.
- **Risks**:
  - Build is not hermetic: requires `sudo` during `make` (CI/unprivileged builds fail).
  - Runtime coupling to local `../../libcap` build tree.
- **Study notes**:
  - `loader.txt` and `execable.h` are key to understanding how `.so` self-exec entry is wired.

### `sources/security/libcap/contrib/capso/README.md`
- **Purpose**: Describes the demo concept: using file capabilities on a shared library to perform privileged operations for an unprivileged parent.
- **Important content**:
  - `capso.so` should carry `cap_net_bind_service=p`.
  - Demo program `bind` uses library API to bind port `80`.
  - References upstream writeup URL for behavior walkthrough.
- **Dependencies**:
  - Assumes libcap support for executing `.so` binaries.
- **Integration role**:
  - Serves as conceptual map for why this contrib sample exists and what security property it illustrates (file capabilities vs setuid patterns).
- **Risks**:
  - README-level guidance omits operational hardening details; users may treat demo pattern as production-ready.
- **Study notes**:
  - Typo present (“bahalf”); this is explanatory text, not normative build logic.

### `sources/security/libcap/contrib/capso/bind.c`
- **Purpose**: Minimal unprivileged consumer app for `bind80()` API.
- **Important symbols/config**:
  - Calls `bind80("127.0.0.1")`, then `listen()`, sleeps 60s, closes socket.
- **Dependencies**:
  - `capso.h` API, socket syscalls, libc stdio/unistd.
- **Integration role**:
  - Validates end-to-end: library fallback helper obtains privileged bind and returns usable FD.
- **Risks**:
  - Demo-style error handling (`exit(1)` on failure), fixed address/port, no service loop.
- **Study notes**:
  - Good sanity target after capability setup (`netstat` check in output hints intended test flow).

### `sources/security/libcap/contrib/capso/capso.c`
- **Purpose**: Core implementation of a dual-use shared object:
  - library API `bind80()`
  - executable helper entry (`SO_MAIN`) that can run with file capability and pass a bound socket FD back.
- **Important symbols/configuration**:
  - `bind80(const char *hostname)`: first tries direct bind (`try_bind80`), then fallback helper launch.
  - `try_bind80()`: resolves host/port `80`, creates socket, sets `SO_REUSEADDR`, binds.
  - `where_am_i()`: uses `dladdr` to locate current `.so` path.
  - `cap_new_launcher` / `cap_launch` + callback `set_fd3`: launches self as child and prepares FD 3 IPC channel.
  - Unix `socketpair` + `sendmsg/recvmsg` with `SCM_RIGHTS`: transfers bound socket descriptor.
  - `SO_MAIN(...)` (from `execable.h`): helper mode raises `CAP_NET_BIND_SERVICE` effective flag, performs bind, sends FD to parent.
  - `fake_exploit()` under `ALLOW_EXPLOIT`: intentionally unsafe demo hook (env-triggered `execv`) to illustrate capability behavior.
- **Dependencies**:
  - libcap runtime APIs (`cap_get_proc`, `cap_set_proc`, `cap_set_ambient`, launcher APIs).
  - dynamic linking (`dladdr`, `-ldl`), Unix domain sockets, ancillary data APIs.
  - `../../libcap/execable.h` contract for executable `.so` entry.
- **Integration role**:
  - Demonstrates privilege separation pattern: non-privileged app asks capability-marked helper for one privileged operation and receives only the needed FD.
- **Risks**:
  - Security demo code includes explicit exploit simulation path (`ALLOW_EXPLOIT` + env var).
  - Minimal validation of received ancillary data before dereference (`CMSG_FIRSTHDR` assumptions).
  - Helper execution environment uses inherited `environ`; potential env-surface concerns in real deployments.
  - Complex cleanup/goto paths increase maintenance risk.
- **Study notes**:
  - This file is the primary artifact to study alongside `libcap` launcher internals and `execable.h`.
  - Key architectural idea: capability on `.so` file + self-exec helper avoids setuid-root broad privilege model.

### `sources/security/libcap/contrib/capso/capso.h`
- **Purpose**: Public header exposing the single API `bind80`.
- **Important symbols**:
  - `extern int bind80(const char *hostname);`
- **Dependencies**:
  - Consumed by `bind.c`; implemented in `capso.c`.
- **Integration role**:
  - Defines narrow interface for privileged bind service.
- **Risks**:
  - API contract is minimal (no structured error reporting beyond `<0`).
- **Study notes**:
  - Header intentionally small; behavior/semantics are defined by `capso.c` and README rather than richer interface docs.

