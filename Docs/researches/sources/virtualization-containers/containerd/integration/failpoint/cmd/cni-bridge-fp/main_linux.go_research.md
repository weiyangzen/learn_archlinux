# Research: sources/virtualization-containers/containerd/integration/failpoint/cmd/cni-bridge-fp/main_linux.go

Source group: `group-028446-a67d0deb087b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/integration/failpoint/cmd/cni-bridge-fp/README.md`

**Purpose**
- Documents `cni-bridge-fp`, a wrapper CNI plugin used in integration testing.
- The plugin delegates normal networking work to the standard CNI `bridge` plugin, but can inject failpoints before delegation to simulate failures/panics deterministically.

**Important Symbols / Configuration**
- Failpoint JSON keys:
  - `cmdAdd`: failpoint script for CNI `ADD`
  - `cmdDel`: failpoint script for CNI `DEL`
  - `cmdCheck`: failpoint script for CNI `CHECK`
- Annotation-based activation (per pod):
  - `failpoint.cni.containerd.io/confpath: "/abs/path/to/file.json"`
- Runtime CNI capability path used by containerd:
  - `runtimeConfig.io.kubernetes.cri.pod-annotations`
- Behavior detail: failpoint strings are stateful counters/chains (e.g. `1*error(...) -> 1*panic(...)`) and are rewritten after each invocation.

**Dependencies**
- Assumes CNI bridge plugin exists in `CNI_PATH` (example uses `/opt/cni/bin`).
- Uses Linux network namespace tooling in demo (`ip netns`).
- Uses `jq` in examples for inspecting updated JSON (demo convenience, not runtime requirement).

**Integration Role**
- Serves as a test-only shim between containerd/CRI-driven CNI calls and the real bridge plugin.
- Enables pod-scoped fault injection via annotations, without changing containerd core behavior.

**Risks / Caveats**
- Failpoint file must persist and be writable; incorrect path or permissions break behavior.
- Stateful mutation means repeated tests can interfere if sharing the same failpoint JSON.
- Panics are intentionally supported; can terminate plugin process and surface as hard failures.
- Annotation key path is tied to current containerd capability plumbing; portability may be limited.

**Study Notes**
- The examples demonstrate expected counter depletion (`1*...` becomes `0*...`) and retry semantics.
- Good reference for how containerd passes pod annotations into CNI runtime config.


### FILE: `sources/virtualization-containers/containerd/integration/failpoint/cmd/cni-bridge-fp/main_linux.go`

**Purpose**
- Implements Linux CNI plugin binary `cni-bridge-fp`.
- Intercepts `ADD/DEL/CHECK`, optionally evaluates configured failpoint, then delegates to CNI `bridge` plugin.

**Important Symbols / Configuration**
- `const delegatedPlugin = "bridge"`: hardcoded downstream plugin.
- `netConf`:
  - Parses `runtimeConfig.io.kubernetes.cri.pod-annotations.failpoint.cni.containerd.io/confpath`.
- `failpointConf`:
  - `Add`, `Del`, `Check` JSON fields map to `cmdAdd/cmdDel/cmdCheck`.
- Command handlers:
  - `cmdAdd`, `cmdDel`, `cmdCheck` all call `handleFailpoint(...)` first.
- `handleFailpoint`:
  - No-op if annotation/path absent.
  - Creates `failpointControl`, obtains delegated eval function, executes it.
- `failpointControl.delegatedEvalFn`:
  - Reads relevant command failpoint string.
  - Parses via `failpoint.NewFailpoint(cmdKind, ...)`.
  - Captures `fp.DelegatedEval()` and rewrites updated serialized state via `fp.Marshal()`.
- `updateTx`:
  - Opens config file read-write, takes exclusive `flock`, reads/unmarshals JSON, applies update callback, atomically rewrites file.

**Dependencies**
- containerd internals:
  - `github.com/containerd/containerd/v2/internal/failpoint`
  - `github.com/containerd/continuity` (`AtomicWriteFile`)
- CNI libs:
  - `skel`, `version`, `invoke`
- OS/syscalls:
  - `syscall.Flock` for lock/unlock
- Standard libs:
  - JSON parsing, file IO, path validation

**Integration Role**
- Test harness plugin in containerd integration suite.
- Acts as deterministic fault gate before network setup/teardown/check, while preserving real bridge behavior on normal path.

**Risks / Caveats**
- `confPath` must be absolute (`newFailpointControl` enforces this).
- `updateTx` opens file with `os.O_RDWR` only: file must already exist.
- Lock + atomic rewrite pattern may have subtle lock-scope caveat:
  - lock is on original fd; write occurs via separate atomic replace path.
- Failpoint parse errors or malformed JSON fail the CNI command immediately.
- `cmdKind` switch has no default error path; unknown kinds silently produce no failpoint selection (currently only called with known constants).

**Study Notes**
- Core design is “evaluate then delegate”; failpoint errors/panics prevent delegate calls.
- State mutation is transactional and serialized by file lock to keep multi-invocation ordering deterministic.
- Good example of using pod annotations as a narrow control plane into CNI behavior for integration tests.

