# Research: sources/virtualization-containers/runc/tests/cmd/seccompagent/gen-seccomp-example-cfg.sh

Source group: `group-037061-7367989f0d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/tests/cmd/seccompagent/README.md`

**Purpose**
- Documents a test/example seccomp user-notification agent for `runc`.
- Shows a full manual flow to build agent + `runc`, run the agent, generate config, and run a demo container.

**Important Symbols / Configuration**
- Socket path expectation: `/run/seccomp-agent.socket`.
- Demo behavior:
- `chmod*` syscalls fail with `ENOMEDIUM`.
- `mkdir` target name is rewritten with `-foo` suffix.
- Config generation depends on `gen-seccomp-example-cfg.sh`.

**Dependencies**
- Build target support for `seccompagent`.
- `docker` (to create/export busybox rootfs), `runc`, `tar`, shell tools.
- Root privileges (`sudo`) for agent startup in example flow.

**Integration Role**
- Serves as operator-facing and contributor-facing usage spec for integration-test behavior.
- Anchors expected observable container output used during manual validation.

**Risks**
- Explicit warning: example agent may behave badly on crafted messages.
- Behavior changes can break integration tests that rely on exact semantics.
- Steps assume specific host/container tooling availability.

**Study Notes**
- Output transcript is effectively an assertion of intended syscall mediation.
- `/dev/shm` is chosen because it is tmpfs in the sample config, simplifying demo effects.

---

## `sources/virtualization-containers/runc/tests/cmd/seccompagent/gen-seccomp-example-cfg.sh`

**Purpose**
- Produces/patches `config.json` for seccomp-notify demo and tests.
- Supports both standalone usage and BATS integration test context.

**Important Symbols / Configuration**
- `BATS_RUN_TMPDIR` gate:
- Unset: runs `runc spec` and `set -e`.
- Set: assumes test harness provided config path/state.
- `update_config()` uses `jq` + `awk` to rewrite `./config.json`.
- Injected seccomp block:
- `defaultAction: SCMP_ACT_ALLOW`.
- `listenerPath: /run/seccomp-agent.socket`.
- `listenerMetadata: "foo"`.
- Architectures: `X86`, `X32`, `X86_64`.
- Notify syscalls: `chmod`, `fchmod`, `fchmodat`, `mkdir`.
- Process command asserts mediated behavior (`mkdir`, `chmod`, `stat`, `ls`, explanatory echo).

**Dependencies**
- `bash`, `jq`, `awk`, `runc`.
- Compatibility with BATS env var contract.

**Integration Role**
- Canonical fixture generator for seccomp-agent integration tests and manual demo.
- Encodes the exact seccomp listener wiring expected by `seccompagent.go`.

**Risks**
- Custom `update_config` is intentionally not shared with integration helpers; possible drift risk.
- Hardcoded socket path and arch list can fail on mismatched environments.
- `jq`/`awk` rewrite pattern is brittle if config format assumptions change.

**Study Notes**
- Script balances test-harness compatibility with standalone reproducibility.
- Listener metadata (`foo`) is deliberately used later as mkdir suffix material.

---

## `sources/virtualization-containers/runc/tests/cmd/seccompagent/seccompagent.go`

**Purpose**
- Linux+seccomp-only example daemon handling seccomp user notifications from `runc`.
- Intercepts selected syscalls and either emulates or rejects them for test validation.

**Important Symbols / Configuration**
- Build tag: `//go:build linux && seccomp`.
- Flags:
- `-socketfile` default `/run/seccomp-agent.socket`.
- `-pid-file` optional pid output.
- FD/state handling:
- `handleNewMessage`, `parseStateFds`, `closeStateFds`.
- Expects `specs.SeccompFdName` in OCI process state FDs.
- Syscall mediation:
- `notifHandler` loop with `NotifReceive` / `NotifRespond`.
- `mkdir`: read pathname from traced process memory (`readArgString` via `/proc/<pid>/mem`), append metadata suffix, create path via `runMkdirForContainer`.
- `chmod`/`fchmod`/`fchmodat`: forced failure `ENOMEDIUM`.
- TOCTOU protection:
- Re-validates notification ID (`NotifIDValid`) before sensitive steps.
- Metadata sanitization:
- `filepath.Base`, fallback to `"agent-generated-suffix"` if still unsafe.

**Dependencies**
- `github.com/seccomp/libseccomp-golang` (notify API).
- `github.com/opencontainers/runtime-spec/specs-go`.
- `github.com/opencontainers/runc/internal/linux`.
- `github.com/cyphar/filepath-securejoin`.
- `golang.org/x/sys/unix`, `logrus`, stdlib net/json/path tooling.

**Integration Role**
- Runtime endpoint for integration tests exercising seccomp notify plumbing in `runc`.
- Validates end-to-end behavior: fd passing, metadata transport, syscall interception, response semantics.

**Risks**
- Marked as example-only; crafted messages may trigger undesirable behavior.
- `readArgString` assumes readable `/proc/<pid>/mem` and max 4096 buffer; long/nonstandard inputs may truncate.
- Several failures map to `ENOSYS`, which may hide root causes during debugging.
- Background goroutine per accepted seccomp fd can accumulate if many containers connect and persist.

**Study Notes**
- Secure path construction is deliberate: suffixing plus `SecureJoin` and metadata normalization reduce path traversal risk.
- `NotifRespFlagContinue` default is overridden (`Flags=0`) for handled syscalls, ensuring agent decision is authoritative.

---

## `sources/virtualization-containers/runc/tests/cmd/seccompagent/unsupported.go`

**Purpose**
- Fallback binary entrypoint when not built on Linux or without `seccomp` build tag.

**Important Symbols / Configuration**
- Build tag: `//go:build !linux || !seccomp`.
- `main()` prints a single support/build-tag guidance message.

**Dependencies**
- Only Go stdlib `fmt`.

**Integration Role**
- Provides explicit, user-visible failure mode for unsupported build contexts.
- Prevents silent build/runtime confusion when seccomp-specific code is excluded.

**Risks**
- No operational logic; only risk is user confusion if tag requirements are overlooked.

**Study Notes**
- Complements `seccompagent.go` build constraints to keep platform behavior deterministic.

