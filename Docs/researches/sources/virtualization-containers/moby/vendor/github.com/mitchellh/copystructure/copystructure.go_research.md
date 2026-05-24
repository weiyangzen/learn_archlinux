# Research: sources/virtualization-containers/moby/vendor/github.com/mitchellh/copystructure/copystructure.go

Source group: `group-033526-8b1ce1c2d9f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/copystructure/LICENSE`

- **Purpose**: Declares upstream licensing for vendored `copystructure` code under MIT.
- **Important terms/configuration**: Permission to use/modify/distribute/sublicense/sell; requires preserving copyright + license text in substantial copies.
- **Dependencies**: None (legal text).
- **Integration role**: Enables Moby to vendor and redistribute this package with minimal copyleft obligations.
- **Risks**: Compliance risk if license notice is removed from redistributed artifacts.
- **Study notes**: Standard MIT warranty/liability disclaimer; no unusual clauses.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/copystructure/README.md`

- **Purpose**: High-level package description and minimal onboarding.
- **Important symbols/configuration**: Centers `Copy` API as the deep-copy entrypoint; points usage to GoDoc.
- **Dependencies**: Mentions `go get github.com/mitchellh/copystructure`.
- **Integration role**: Documentation artifact for vendored source provenance and developer orientation.
- **Risks**: README is sparse; behavior details (tags, locking, copier maps, unexported fields) are not described here, so readers must inspect code.
- **Study notes**: Treat README as summary only; canonical behavior is in `copystructure.go`.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/copystructure/copier_time.go`

- **Purpose**: Registers special handling for `time.Time`.
- **Important symbols/configuration**: `init()` adds `Copiers[reflect.TypeOf(time.Time{})] = timeCopier`; `timeCopier` returns the value directly.
- **Dependencies**: `reflect`, `time`, and package-global `Copiers`.
- **Integration role**: Ensures `time.Time` is copied via explicit copier path rather than reflective field-walk.
- **Risks**: Mutating global `Copiers` is concurrency-sensitive if callers also modify maps at runtime (documented in package).
- **Study notes**: `time.Time` is value-type safe for direct return; this copier mainly enforces a deterministic fast path.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/copystructure/copystructure.go`

- **Purpose**: Implements deep-copy engine using reflection and `reflectwalk` traversal, with configurable special-copy and shallow-copy behavior.
- **Important symbols/configuration**:
  - `Copy(v)` delegates to `Config{}.Copy(v)`.
  - `Config` fields: `Lock`, `Copiers`, `ShallowCopiers`.
  - Global registries: `Copiers map[reflect.Type]CopierFunc`, `ShallowCopiers map[reflect.Type]struct{}`.
  - Struct tag key `copy` with values `shallow` and `ignore`.
  - `Must(v, err)` panic helper.
  - `errPointerRequired` when `Lock=true` and input is non-pointer.
  - Internal `walker` holds traversal state, stack values/containers, pointer depth counts, interface type tracking, and acquired locks.
  - `ifaceKey` + `ifaceTypes` handle pointer/interface reconstruction correctness (notably for nested pointer/interface cases).
- **Dependencies**: `errors`, `reflect`, `sync`, external `github.com/mitchellh/reflectwalk`.
- **Integration role**: Core vendored utility for safe-ish deep cloning of complex Go values used by upstream components needing copy isolation.
- **Risks**:
  - Unexported struct fields are not copied (can produce partial semantic copies).
  - Global copier maps are unsafe to write concurrently with copy operations unless externally synchronized.
  - Reflection-heavy logic can be costly on large graphs.
  - Locking mode can deadlock if custom lockers have problematic lock ordering/behavior; package avoids direct `sync.Mutex`/`sync.RWMutex` locking but still locks other `sync.Locker` types.
  - Tag misuse (`copy:"shallow"`/`ignore`) can accidentally retain aliasing or drop data.
- **Study notes**:
  - Copy result normalization handles typed nils by constructing zero of input type when internal result is nil.
  - `replacePointerMaybe()` is a key correctness hotspot for pointer/interface shape preservation.
  - `lock()` prefers `RLocker()` when available and excludes direct mutex locking to reduce contention hazards during traversal.

