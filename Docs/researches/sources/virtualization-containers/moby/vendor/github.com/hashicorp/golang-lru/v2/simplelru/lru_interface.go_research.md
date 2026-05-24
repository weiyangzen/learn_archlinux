# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/simplelru/lru_interface.go

Source group: `group-033493-7409e901f52c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/simplelru/LICENSE_list`
- **Purpose**: License text specifically covering `simplelru/list.go` (Go Authors-origin code).
- **Important terms/configuration**:
  - BSD-style 3-clause conditions: preserve copyright/conditions/disclaimer in source and binaries.
  - Non-endorsement clause: Google/contributors names cannot be used for promotion without permission.
  - “AS IS” warranty/liability disclaimer.
- **Dependencies**: Legal dependency for redistribution/compliance, not runtime code dependency.
- **Integration role**: Ensures vendored package remains legally distributable inside Moby/vendor tree.
- **Risks**:
  - Compliance risk if notices are stripped from source/binary distributions.
  - Attribution mismatch risk if file-level licensing is not tracked during vendoring updates.
- **Study notes**:
  - This file applies to a subset (`list.go`), while other files in the package use HashiCorp MPL-2.0 headers; mixed-license awareness is required.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/simplelru/lru.go`
- **Purpose**: Generic, non-thread-safe fixed-capacity LRU cache implementation with optional eviction callback.
- **Important symbols/configuration**:
  - `type LRU[K comparable, V any]`: core cache with `size`, `evictList`, `items`, `onEvict`.
  - `NewLRU(size, onEvict)`: validates `size > 0`.
  - `Add`: updates existing entries in-place; inserts new entry; evicts oldest when over capacity.
  - `Get` vs `Peek`/`Contains`: `Get` updates recency, others do not.
  - `Remove`, `RemoveOldest`, `Purge`, `Resize`: explicit eviction paths.
  - `Keys`/`Values`: oldest→newest ordering.
  - Internal helpers: `removeOldest`, `removeElement` centralize removal + callback.
- **Dependencies**:
  - `github.com/hashicorp/golang-lru/v2/internal` for `LruList`, `Entry`, list operations.
  - Go `errors` package for constructor validation error.
- **Integration role**:
  - Low-level LRU primitive likely wrapped by higher-level thread-safe or feature-rich caches in the same library.
  - Vendored in Moby to provide deterministic in-process eviction behavior without external cache service.
- **Risks**:
  - **Concurrency**: explicitly non-thread-safe; race/corruption risk if shared without locking.
  - **Resize edge case**: `Resize` does not reject non-positive sizes; zero/negative sizes imply aggressive/complete eviction behavior.
  - **Callback effects**: `onEvict` runs inline during removals/purge/add overflow; expensive or re-entrant callbacks can impact latency/logic.
  - **Ordering assumptions**: callers must rely on oldest→newest contract for `Keys`/`Values`.
- **Study notes**:
  - Complexity model: O(1) expected for add/get/remove due to map + linked list.
  - Good focal points for review: callback safety, external synchronization strategy, and behavior when resizing down drastically.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/v2/simplelru/lru_interface.go`
- **Purpose**: Defines generic `LRUCache[K,V]` interface contract for LRU operations.
- **Important symbols/configuration**:
  - `LRUCache` methods mirror implementation surface: mutation (`Add`, `Remove`, `RemoveOldest`, `Purge`, `Resize`), lookup (`Get`, `Contains`, `Peek`, `GetOldest`), inspection (`Keys`, `Values`, `Len`).
  - Method comments clarify recency semantics (`Get` updates, `Peek`/`Contains` do not).
- **Dependencies**: None beyond Go generics/type system; package-local abstraction.
- **Integration role**:
  - Enables decoupling consumers from concrete `LRU` type.
  - Supports substitution/mocking and alternative implementations that preserve API semantics.
- **Risks**:
  - Interface does not encode thread-safety guarantees; callers may assume safety incorrectly unless documented externally.
  - Behavioral compatibility risk for alternative implementations (ordering, eviction semantics) if not tested against contract.
- **Study notes**:
  - Treat this file as the semantic contract; verify concrete implementations against recency-update and ordering guarantees.

