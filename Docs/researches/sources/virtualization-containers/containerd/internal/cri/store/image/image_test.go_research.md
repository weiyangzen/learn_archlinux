# Research: sources/virtualization-containers/containerd/internal/cri/store/image/image_test.go

Source group: `group-028476-76d9953f2f92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/store/image/fake_image.go`
- **Purpose**: Test/helper constructor that builds an in-memory `*Store` preloaded with `[]Image`.
- **Important symbols/config**:
  - `NewFakeStore(images []Image) (*Store, error)`: initializes via `NewStore(nil, nil, platforms.Default())`, fills `refCache`, then calls internal `s.store.add`.
  - Explicitly sets `images` getter and `provider` to `nil`, so it is not meant for live `Update` calls.
- **Dependencies**:
  - `platforms.Default()` from `github.com/containerd/platforms`.
  - Internal `Store` and `store.add`.
- **Integration role**:
  - Used by tests (e.g., `TestImageStore`) to seed deterministic store state without containerd/content backends.
- **Risks**:
  - Comment says “Update is not allowed,” but this is only implicit (nil interfaces would fail if `Update` is called).
  - Direct writes to `refCache` bypass lock; safe here because construction is single-threaded.
- **Study notes**:
  - Good example of constructing minimal fixtures around a complex store object by bypassing external dependencies.

### `sources/virtualization-containers/containerd/internal/cri/store/image/image.go`
- **Purpose**: Core CRI image metadata cache/index for containerd, with reference→image-ID resolution, pinned-state tracking, and truncated-ID lookup.
- **Important symbols/config**:
  - `type Image`: immutable-by-contract snapshot (`ID`, `References`, `ChainID`, `Size`, `ImageSpec`, `Pinned`).
  - `type Store`: outer cache with `refCache`, containerd `images` getter, `content` provider, single `platform`, and internal `store`.
  - `NewStore(...)`: initializes maps + `digestset` + pinned-ref map.
  - `Update(ctx, ref)` / `update(ref, img)`: reconcile one reference against containerd state (add/move/delete/pin/unpin).
  - `getImage(...)`: computes `RootFS`/`ChainID`, compressed usage, config digest ID, unmarshals OCI config JSON, derives `Pinned` from CRI label.
  - `Resolve(ref)`, `Get(id)`, `List()`: read APIs.
  - Internal `store` methods: `add`, `delete`, `get`, `list`, `pin`, `unpin`, `isPinned`; `digestSet.Lookup` enables short-ID resolution.
- **Dependencies**:
  - Containerd: `core/images`, `core/content`, `core/images/usage`, `errdefs`.
  - OCI: `go-digest`, `digestset`, image-spec `Image`, `identity.ChainID`.
  - Kubernetes `sets` for pinned refs.
  - Docker reference sorting + CRI util slice merge/subtract.
  - CRI labels package for pin semantics.
- **Integration role**:
  - Acts as CRI-facing image state cache between containerd image/content stores and higher-level runtime logic.
  - Encodes GC-protection semantics (`Pinned`) at per-reference granularity but exposes per-image aggregate.
- **Risks**:
  - **Lock layering complexity**: outer `Store` and inner `store` each lock independently; correctness depends on consistent call patterns.
  - **Nil dependency hazard**: `Update` requires non-nil `images`/`provider`; fake/test construction must avoid calling it.
  - **Platform limitation**: TODO indicates single-platform behavior; multi-platform images may be partially represented.
  - **Error-path sensitivity**: digest lookup failures map to `ErrNotFound`; callers relying on exact causes lose detail.
- **Study notes**:
  - Reconcile flow is centered on reference changes, not full image scans.
  - Pinned state is reference-scoped internally (`pinnedRefs`) and image-scoped externally (`Image.Pinned`).

### `sources/virtualization-containers/containerd/internal/cri/store/image/image_test.go`
- **Purpose**: Validates internal index behavior (`store`) and reconciliation behavior (`Store.update`) including pin/unpin rules.
- **Important symbols/config**:
  - `TestInternalStore`: add/get/list/delete, dedup refs, truncated-ID lookup (with and without `sha256:`), ambiguous prefix rejection.
  - `TestInternalStorePinnedImage`: lifecycle of pinned state across add/pin/unpin/delete.
  - `TestImageStore`: table-driven tests of `Store.update` transitions (new ref, moved ref, ref deletion, no-op deletion) using `NewFakeStore`.
- **Dependencies**:
  - `testify/assert`, `digestset`, `k8s.io/apimachinery/pkg/util/sets`, containerd `errdefs`.
- **Integration role**:
  - Serves as executable spec for cache semantics and pin behavior expected by CRI image management.
- **Risks/gaps**:
  - No concurrency tests despite lock-heavy implementation.
  - `getImage`/`Update(ctx, ref)` path with real containerd/content provider is not exercised here.
  - Ordering assumptions are normalized in tests (`sort.Strings`) rather than asserting stable order from production APIs.
- **Study notes**:
  - Tests encode key invariants: digest-prefix lookup support, reference-level pin tracking, and correct cleanup when refs disappear.

