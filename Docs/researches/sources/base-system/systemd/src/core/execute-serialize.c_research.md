# Research: sources/base-system/systemd/src/core/execute-serialize.c

Source group: `group-008611-363b1a65a33d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/core/execute-serialize.c`

**Purpose**
- Implements invocation-time wire-format serialization/deserialization for execution state passed from manager to child/executor.
- Covers five payload blocks in fixed order: `ExecContext`, `ExecCommand`, `ExecParameters`, `ExecRuntime`, `CGroupContext`.
- Uses blank-line end markers between blocks; top-level APIs rely on strict block order symmetry.

**Important symbols/config**
- Top-level API:
  - `exec_serialize_invocation(...)`
  - `exec_deserialize_invocation(...)`
- Block handlers:
  - `exec_context_{serialize,deserialize}`
  - `exec_command_{serialize,deserialize}`
  - `exec_parameters_{serialize,deserialize}`
  - `exec_runtime_{serialize,deserialize}`
  - `exec_cgroup_context_{serialize,deserialize}`
- Helpers:
  - `serialize_mount_options` / `deserialize_mount_options`
  - `exec_parameters_is_idle_pipe_set`
- Key patterns:
  - `serialize_*` helpers for types (`bool`, `usec`, `strv`, FDs, base64/hex blobs).
  - `startswith()` dispatch loop per line.
  - Duplicate/consistency guards (`-EINVAL` on repeated singleton fields, bounds checks against `nr_open`).

**Dependencies**
- Core parsing/serialization utilities: `serialize.h`, `parse-util.h`, `extract-word.h`, `string-util.h`, `strv.h`.
- FD transport: `fd-util.h` + `FDSet`, `serialize_fd(_many)` and deserializers.
- Domain modules: cgroup (`cgroup.h`), dynamic users, open file descriptors, image policy, namespace flags, rlimit, credentials, address families.
- Data model types from `execute.h` / `core-forward.h`.

**Integration role**
- Critical bridge between service configuration/runtime state and the executor child process.
- Encodes security/sandboxing controls (namespaces, seccomp, capabilities, filesystem restrictions), IO/logging setup, credentials, cgroup/resource controls, and transient runtime sockets.
- Preserves enough context for spawn-time behavior without full manager state rehydration.

**Risks / edge cases**
- Format coupling risk: any key rename/order change requires matching deserialize changes.
- Large attack surface from untrusted-ish input paths: mitigated by many checks, but parser complexity is high.
- Potential compatibility trap: deserializer accepts both `exec-context-private-non-blocking=` and `exec-context-non-blocking=`, serializer emits only the latter.
- Possible unit-consistency point to verify: `timer_slack_nsec` is serialized as nsec text but deserialized via `deserialize_usec(...)` cast.
- Some FD-deserialize failures are intentionally `continue` (soft-fail), which can mask missing optional runtime channels.
- Dynamic credential deserialize calls in `exec_runtime_deserialize` do not check return value inline; behavior depends on callee semantics.

**Study notes**
- Treat each block as an independent mini-protocol terminated by an empty line.
- For changes, update serialize+deserialize together and add duplicate/validation behavior intentionally.
- Pay extra attention to escaping/unescaping boundaries (`shell_escape`, `cunescape`, `extract_many_words`) and list/set accumulation semantics.
- Good next trace points: `exec_spawn()` call path and executor-side consumption of `ExecParameters`/`ExecRuntime`.

---

## FILE: `sources/base-system/systemd/src/core/execute-serialize.h`

**Purpose**
- Public interface for invocation serialization protocol used by core execution path.

**Important symbols**
- `exec_serialize_invocation(...)`
- `exec_deserialize_invocation(...)`
- Comment clarifies scope: for parent→child invocation transfer, not manager reexec/reload state persistence.

**Dependencies**
- `core-forward.h` for forward-declared types (`ExecContext`, `ExecCommand`, `ExecParameters`, `ExecRuntime`, `CGroupContext`, `FDSet`).

**Integration role**
- Contract boundary between callers (spawn orchestration) and `execute-serialize.c` implementation.
- Enforces single entry points for full payload round-trip.

**Risks / study notes**
- Header is stable but highly coupled to struct evolution in execution/cgroup/runtime types.
- Any protocol evolution should keep this API stable while updating implementation symmetry and compatibility handling.

