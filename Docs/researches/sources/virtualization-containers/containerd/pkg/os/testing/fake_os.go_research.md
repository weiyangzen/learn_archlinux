# Research: sources/virtualization-containers/containerd/pkg/os/testing/fake_os.go

Source group: `group-028535-2ba7eec5bfb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/os/testing/fake_os.go`

- **Purpose**
  - Provides `FakeOS`, a test double for `github.com/containerd/containerd/v2/pkg/os.OS`.
  - Lets tests avoid real filesystem/mount/hostname side effects while still observing call flow and simulating failures.

- **Important symbols and behavior**
  - `type FakeOS struct`:
    - Function hooks (`MkdirAllFn`, `StatFn`, `MountFn`, etc.) for per-method custom behavior.
    - `calls []CalledDetail` records every invocation (`Name`, `Arguments`).
    - `errors map[string]error` stores injected per-operation errors.
    - Embedded `sync.Mutex` guards `calls`/`errors`.
  - `var _ osInterface.OS = &FakeOS{}`: compile-time interface conformance check.
  - `InjectError`, `InjectErrors`, `ClearErrors`: test controls for failure simulation.
  - `getError(op)` is **one-shot**: returns and deletes stored error for that op.
  - Each fake method pattern:
    1. record call via `appendCalls`
    2. consume injected error for that method name
    3. call hook function if set
    4. otherwise return harmless zero/default (`nil`, `""`, input path, empty `mount.Info`).

- **Dependencies**
  - Stdlib: `maps`, `os`, `sync`.
  - containerd: `core/mount` (`containerdmount.Info`) and `pkg/os` interface.

- **Integration role**
  - Sits in test-only OS abstraction layer; used by higher-level containerd tests that depend on OS/mount operations.
  - Enables asserting both behavior (which calls happened) and resilience paths (injected transient errors).

- **Risks / caveats**
  - `GetCalls()` shallow-copies the call slice; argument payloads (notably `[]byte` from `WriteFile`) can still alias mutable data.
  - Hook function fields are not mutex-protected for concurrent mutation/read; safe if configured before concurrent use.
  - Default success/zero returns can hide missing test setup (e.g., `Stat` returns `(nil, nil)`, `Hostname` returns `("", nil)`).
  - Error injection keyed by string method names is typo-prone and not compile-time safe.

- **Study notes**
  - For deterministic tests, set hooks explicitly for methods whose return values matter.
  - Use `InjectError("MethodName", err)` to model one-time failures and retry logic.
  - Validate expected side effects through `GetCalls()` ordering and argument checks.

