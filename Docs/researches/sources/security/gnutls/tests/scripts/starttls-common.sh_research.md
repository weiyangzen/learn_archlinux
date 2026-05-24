# Research: sources/security/gnutls/tests/scripts/starttls-common.sh

Source group: `group-026734-b1fea7acd03c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/scripts/common.sh`

- **Purpose:** Shared test helper library for GnuTLS script-based tests; centralizes port allocation/probing, server lifecycle handling, temp-dir management, process termination, file/diff checks, and environment gating.
- **Important symbols/configuration:**
- `TZ=UTC` normalizes timezone-sensitive test output.
- `PFCMD` is the selected port-listing command (`ss` preferred, fallback `netstat`), set by `have_port_finder`.
- `GETPORT` is a shell snippet (string) that loops until a free randomized port is found via `check_if_port_in_use`.
- `PORT`, `SERV`, `CLI`, `VALGRIND`, `DEBUG`, `LOGFILE`, `abs_top_builddir`, `gnutls_cv_prog_faketime_works` are externally provided and expected by helpers.
- `reserve_port`/`unreserve_port` use lock directories under `$abs_top_builddir/tests/` to reduce port-collision races across tests.
- `launch_server`, `wait_server`, `wait_udp_server`, `terminate_proc` are the main process orchestration primitives.
- **Dependencies:**
- Runtime tools: `ss` or `netstat`, `grep`, `diff`, `egrep`, `tr`, `sed`, `date`, `mktemp`, `uname`, `cut`, `lscpu`, `kill`.
- Shell features used include `local`, arithmetic expansion, and `[[ ... =~ ... ]]` (not strictly POSIX).
- **Integration role:** Acts as the common substrate sourced by many `tests/scripts/*` test drivers; it standardizes skip behavior (`exit 77`), readiness checks, and cleanup semantics.
- **Risks / sharp edges:**
- `check_if_port_in_use` calls `reserve_port` but does not check failure; lock contention handling is implicit and can be fragile under heavy parallelism.
- Port matching via `grep "[\:\.]$PORT"` plus `grep -v ::` may mis-detect in some IPv6/format variants.
- `wait_for_file` returns `1` when file appears and `0` on timeout (inverted success convention), easy to misuse.
- Multiple functions set `trap`, which can overwrite caller traps when composed.
- Portability risk if executed under strict `/bin/sh` implementations lacking bash-like features (`local`, `[[ ... ]]`).
- **Study notes:**
- Treat `exit 77` as “test skipped / unsupported environment.”
- Read callers of `GETPORT` and `wait_for_file` carefully; both have non-obvious control-flow conventions.
- For debugging flaky tests, focus first on `wait_for_port`, lock-dir behavior, and trap interactions.

### `sources/security/gnutls/tests/scripts/starttls-common.sh`

- **Purpose:** Preflight/gating script for STARTTLS-related tests; validates required binaries and wraps valgrind execution configuration.
- **Important symbols/configuration:**
- Requires executable `SERV` and `CLI`; otherwise skips (`exit 77`).
- Skips on Windows-like env (`WINDIR` non-empty).
- If `VALGRIND` is set, rewrites it to run via `${LIBTOOL:-libtool} --mode=execute ... --error-exitcode=15`.
- Requires `/usr/bin/socat` specifically, then locates `chat` via `which chat` plus fixed `/sbin` paths; exports `CHAT` variable when found.
- **Dependencies:**
- External commands/files: `libtool`, `valgrind` (optional), `/usr/bin/socat`, `which`, `chat`.
- **Integration role:** Common STARTTLS test bootstrap that enforces environment prerequisites before test logic runs, preventing false failures on missing tooling.
- **Risks / sharp edges:**
- Hard-coded `socat` path (`/usr/bin/socat`) can fail on valid systems where it is elsewhere.
- `which chat` usage and fixed path list may miss nonstandard installs.
- Script uses `/bin/sh`; behavior is mostly portable, but dependency discovery is distro-layout sensitive.
- **Study notes:**
- Frequent `exit 77` here means “infra missing,” not protocol failure.
- When tests skip unexpectedly, verify `SERV`, `CLI`, `socat`, and `CHAT` resolution first.

