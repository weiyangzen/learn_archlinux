# Research: sources/virtualization-containers/moby/vendor/github.com/mitchellh/hashstructure/v2/hashstructure.go

Source group: `group-033527-e0b2c5dc0a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/hashstructure/v2/LICENSE`
- **Purpose**: Standard MIT license grant/disclaimer for vendored `hashstructure/v2`.
- **Important terms**: Broad rights to use/modify/distribute/sublicense/sell; must retain copyright + permission notice.
- **Dependencies**: None (legal text).
- **Integration role**: Defines redistribution conditions for Moby’s vendored copy.
- **Risks**: Compliance risk if notice is removed from redistributed binaries/source bundles.
- **Study notes**: “AS IS” warranty/liability disclaimer is explicit; no copyleft obligations.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/hashstructure/v2/README.md`
- **Purpose**: High-level behavior and usage of library that hashes arbitrary Go values.
- **Important symbols/config**: `Hash(v, FormatV2, opts)`, `FormatV1` vs `FormatV2`, struct tags (`ignore`, `set`, `string`), optional custom hasher and `Hashable`.
- **Dependencies**: Refers users to GoDoc/API docs; example uses Go maps/slices/structs.
- **Integration role**: Documents why Moby vendors v2 (collision fixes over v1) and expected calling patterns.
- **Risks**: Misreading v1/v2 compatibility can produce inconsistent cache keys across components.
- **Study notes**: README emphasizes v2 for collision hardening; v1 compatibility is intentional but weaker.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/hashstructure/v2/errors.go`
- **Purpose**: Defines library-specific error types.
- **Important symbols/config**:
  - `ErrNotStringer{Field}` when `hash:"string"` is applied to non-`fmt.Stringer`.
  - `ErrFormat{}` when `Hash` gets invalid `Format`.
- **Dependencies**: `fmt` for formatted error text.
- **Integration role**: Enables callers to distinguish configuration misuse from runtime data issues.
- **Risks**: If callers only compare error strings (not types), handling can be brittle.
- **Study notes**: `ErrNotStringer` is only for explicit tag misuse; global `UseStringer` falls back silently.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/hashstructure/v2/hashstructure.go`
- **Purpose**: Core hashing engine using reflection, configurable options, and format-specific behavior.
- **Important symbols/config**:
  - `HashOptions`: `Hasher`, `TagName`, `ZeroNil`, `IgnoreZeroValue`, `SlicesAsSets`, `UseStringer`.
  - `Format`: `FormatV1`, `FormatV2` (v2 recommended; v1 retained for compatibility).
  - `Hash(...)`: validates format, applies defaults (`fnv.New64`, tag `"hash"`), constructs `walker`.
  - `walker.visit(...)`: recursive hashing across pointers/interfaces, numerics, `time.Time`, arrays, maps, structs, slices, strings.
  - Tag semantics in struct fields: `ignore`/`-`, `set`, `string`.
  - Mixing functions: `hashUpdateOrdered` (rehash pair), `hashUpdateUnordered` (XOR), `hashFinishUnordered` (rehash XOR result to avoid cancellation issues in nested unordered mixes).
- **Dependencies**: `encoding/binary`, `fmt`, `hash`, `hash/fnv`, `reflect`, `time`.
- **Integration role**: Provides deterministic structural hash keys for complex values (likely cache keys, dedup, change detection in higher-level systems).
- **Risks**:
  - `HashOptions`/hasher instance is **not concurrent-safe**; shared use across goroutines can corrupt results.
  - Panic paths in `hashUpdateOrdered`/`hashFinishUnordered` on `binary.Write` errors (rare, but non-error-returning behavior).
  - Unexported struct fields are ignored; changing exported zero-value fields still changes hashes.
  - `UseStringer` can alter stability if `String()` output changes across versions/locales.
  - Unknown reflect kinds return error (`fmt.Errorf("unknown kind...")`), so unsupported types must be handled by caller or `Hashable`.
- **Study notes**:
  - v2’s key improvement is hardening unordered aggregation (`hashFinishUnordered`) to reduce XOR cancellation collisions.
  - `ZeroNil` and `IgnoreZeroValue` materially affect hash equivalence classes; audit these in any caller contract.

## `sources/virtualization-containers/moby/vendor/github.com/mitchellh/hashstructure/v2/include.go`
- **Purpose**: Extension interfaces for caller-controlled inclusion/override during hashing.
- **Important symbols/config**:
  - `Includable.HashInclude(field, v)` for per-struct-field inclusion.
  - `IncludableMap.HashIncludeMap(field, k, v)` for per-map-entry inclusion.
  - `Hashable.Hash() (uint64, error)` to fully override struct hashing.
- **Dependencies**: None beyond language interfaces.
- **Integration role**: Allows domain objects to exclude volatile fields/map entries or supply canonical hash logic.
- **Risks**:
  - Custom inclusion logic can make hashes non-intuitive or inconsistent if rules are stateful.
  - `Hashable` bypasses field-level traversal entirely; mistakes there can hide meaningful changes.
- **Study notes**: Pointer receivers are supported via `CanAddr()` path in walker, so both value/pointer implementations can participate.

