# Research: sources/virtualization-containers/containerd/internal/cri/store/label/label_test.go

Source group: `group-028477-778cc83b75f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/store/label/label.go`

**Purpose**
- Implements an in-memory, concurrency-safe SELinux label-level reference store.
- Deduplicates reserve/release operations by MLS/MCS `level` so identical levels are reserved once and released when last user exits.

**Important symbols / configuration**
- `type Store`:
  - Embeds `sync.Mutex` for thread safety.
  - `levels map[string]int`: refcount per SELinux level (e.g. `c1,c2`).
  - `Releaser func(string)` / `Reserver func(string)`: injectable hooks; default to SELinux library calls.
- `NewStore()`:
  - Initializes `levels`.
  - Wires defaults: `selinux.ReleaseLabel`, `selinux.ReserveLabel`.
- `Reserve(label string) error`:
  - Parses via `selinux.NewContext(label)`.
  - Extracts `context["level"]`; ignores empty level.
  - Calls `Reserver` only on first sight of a level; increments refcount.
- `Release(label string)`:
  - Parses label, extracts level, no-op on parse failure/empty/unknown.
  - Refcount transitions:
    - `count == 1`: call `Releaser`, remove key.
    - `count > 1`: decrement.
    - `count < 1`: defensive cleanup.

**Dependencies**
- Standard lib: `sync`.
- External: `github.com/opencontainers/selinux/go-selinux` (`NewContext`, `ReserveLabel`, `ReleaseLabel`).

**Integration role**
- Internal CRI utility layer for SELinux process label lifecycle accounting.
- Prevents duplicate low-level reserve calls for shared category levels across containers/pods while ensuring eventual release.

**Risks / edge cases**
- `Reserve` returns parse errors; callers must handle or risk leaked intent to reserve.
- `Release` swallows parse errors and unknown levels silently (safe but can hide misuse).
- Correctness depends on balanced Reserve/Release at call sites.
- Hook functions are mutable; unsafe overrides in production could break SELinux bookkeeping.

**Study notes**
- Core design is “refcount by `level`”, not by full label string.
- Empty level short-circuit is intentional: no accounting for unlabeled/irrelevant contexts.
- Good test seam via injectable `Reserver`/`Releaser`.

---

### `sources/virtualization-containers/containerd/internal/cri/store/label/label_test.go`

**Purpose**
- Verifies store refcount semantics, SELinux-context parsing behavior, and resilience to invalid/unbalanced operations.

**Important symbols / configuration**
- `TestAddThenRemove`:
  - Skips unless SELinux enabled (`selinux.GetEnabled()`).
  - Replaces hooks to count calls and assert expected label content (`:c1,c2`).
  - Confirms:
    - Two reserves with same level -> one map entry, count `2`.
    - Releaser called once after two releases.
- `TestJunkData`:
  - Exercises empty label, malformed label, unknown release, and over-release.
  - Confirms no hook calls on ignored/invalid inputs.
  - Confirms over-release does not double-call releaser.

**Dependencies**
- `testing`
- `github.com/opencontainers/selinux/go-selinux` (feature gate)
- `github.com/stretchr/testify/assert` (assertions)

**Integration role**
- Guards contract for CRI SELinux label tracking; especially critical for preventing duplicate reserve/release system interactions.
- Documents expected behavior for malformed input handling.

**Risks / limitations**
- Tests are environment-gated; skipped on systems without SELinux enabled, reducing CI coverage portability.
- Minimal concurrency testing despite mutex-protected implementation.
- Assertions focus on counts and one level path; broader context variants not covered.

**Study notes**
- Hook injection makes behavior testable without invoking real reserve/release side effects.
- `selinux.NewContext` behavior is indirectly validated (bad format must error).
- Useful candidate for future table-driven + race/concurrency tests.

