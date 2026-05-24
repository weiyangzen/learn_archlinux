# Research: sources/virtualization-containers/moby/daemon/internal/refstore/store_test.go

Source group: `group-032484-a7baf1c7d823`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/refstore/errors.go`
- **Purpose**: Defines internal error types for reference-store operations, with method markers that map to typed API error classes.
- **Important symbols**:
  - `type notFoundError string` with `NotFound()`.
  - `type invalidTagError string` with `InvalidParameter()`.
  - `type conflictingTagError string` with `Conflict()`.
  - `Error()` on each returns the underlying string message.
- **Dependencies**: No imports; relies on Go interface satisfaction patterns. Marker methods are consumed by upstream error-classification logic (validated in tests via `containerd/errdefs` predicates).
- **Integration role**: Gives `store.go` a way to return domain-specific errors that callers can branch on (`not found`, `invalid argument`, `conflict`) instead of string-matching.
- **Risks**:
  - Classification depends on marker-method conventions; removing/renaming methods would silently break `errdefs` typing behavior.
  - String-backed errors are easy to create inconsistently if not centralized.
- **Study notes**: This is a lightweight typed-error pattern: `errors.WithStack(...)` in callers preserves type while adding stack context.

### `sources/virtualization-containers/moby/daemon/internal/refstore/store.go`
- **Purpose**: Implements a persistent, thread-safe image-reference store (tag/digest -> image ID) backed by a JSON file.
- **Important symbols/configuration**:
  - `Store` interface: `AddTag`, `AddDigest`, `Get`, `Delete`, `References`, `ReferencesByName`.
  - `refStore` state:
    - `Repositories map[string]repository` (repo name -> ref string -> image digest).
    - `referencesByIDCache map[digest.Digest]map[string]reference.Named` (reverse index).
    - `mu sync.RWMutex`, `jsonPath`.
  - `ErrDoesNotExist` exported as `notFoundError`.
  - `NewReferenceStore`: absolute path normalization; creates file if absent.
  - Persistence: `save()` uses `json.Marshal(store)` + `atomicwriter.WriteFile(..., 0o600)`.
  - Canonicalization rules:
    - `favorDigest`: if both tag and digest are present, keep digest form.
    - `AddTag` rejects canonical refs (digest refs) and normalizes with `TagNameOnly`.
    - Repo-name guard rejects ambiguous `sha256` repository name.
  - Overwrite semantics:
    - Existing same mapping is a no-op.
    - Digest refs cannot be overwritten (even with `force=true`).
    - Tag refs require `force=true` to retarget.
  - Sorted output via `lexicalRefs` / `lexicalAssociations`.
- **Dependencies**:
  - `github.com/distribution/reference` for parsing/normalization/string forms.
  - `github.com/opencontainers/go-digest` for image IDs.
  - `github.com/moby/sys/atomicwriter` for atomic durable writes.
  - `github.com/pkg/errors` for stack-wrapped typed errors.
- **Integration role**: Core daemon-side reference index used by higher-level image/tag workflows; provides deterministic lookup/list/delete semantics and survives daemon restart through JSON reload.
- **Risks**:
  - `reload()` decodes into `&store` (pointer-to-pointer); works via JSON indirection but is non-idiomatic and easy to misread.
  - `ReferencesByName` returns `nil` if any stored ref string becomes unparsable (“should never happen”), potentially masking partial corruption.
  - Full-file rewrite on each mutation may become a bottleneck at very large reference counts.
  - In-memory cache consistency relies on all mutations going through guarded paths; external tampering of JSON file between operations is only picked up on next process init/reload call.
- **Study notes**:
  - This module enforces digest precedence for mixed tag+digest references, aligning add/get/delete behavior.
  - Reverse index (`referencesByIDCache`) is maintained incrementally and rebuilt during `reload()`.

### `sources/virtualization-containers/moby/daemon/internal/refstore/store_test.go`
- **Purpose**: Verifies persistence fidelity, reference normalization behavior, conflict/invalid/not-found error typing, sorted listing, and delete semantics.
- **Important symbols/configuration**:
  - `saveLoadTestCases` and `marshalledSaveLoadTestCases` validate exact JSON structure/content.
  - `TestLoad`/`TestSave`: round-trip and deterministic serialization checks.
  - `TestAddDeleteGet`: exercises:
    - name-only refs auto-tagging behavior,
    - idempotent re-add with same ID,
    - conflict on overwrite without force,
    - forced tag overwrite,
    - non-overwritable digest references,
    - lexical sort order of `References`/`ReferencesByName`,
    - `ErrDoesNotExist` for missing repo/tag.
  - `TestInvalidTags`: rejects `sha256` as ambiguous repo-name tag and rejects digest refs passed to `AddTag`.
- **Dependencies**:
  - `gotest.tools/v3/assert` and `cmp`.
  - `github.com/containerd/errdefs` for behavioral error-class assertions (`IsConflict`, `IsInvalidArgument`).
  - same `reference` and `digest` libraries as production code.
- **Integration role**: Acts as executable spec for API contracts, especially edge-case normalization and error typing expected by callers.
- **Risks**:
  - `TestSave` compares exact byte output; this is brittle if JSON marshal ordering/format ever changes.
  - Tests assume parsing and familiar-string behavior from `distribution/reference`; upstream library behavior shifts could alter expectations.
- **Study notes**:
  - Strong signal that callers depend on typed errors rather than message text.
  - Sorting guarantees are intentional API behavior, not incidental.

