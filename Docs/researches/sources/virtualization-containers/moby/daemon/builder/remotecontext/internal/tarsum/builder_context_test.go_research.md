# Research: sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/builder_context_test.go

Source group: `group-032394-113249b846fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/builder_context.go`
- Purpose: Adds a build-context-specific mutation hook (`Remove`) on top of immutable-ish `TarSum` behavior, mainly for `.dockerignore` filtering workflows.
- Important symbols/configuration:
  - `BuilderContext` interface: embeds `TarSum` + `Remove(string)`.
  - `(*tarSum).Remove(filename string)`: removes all entries in `ts.sums` whose `Name()` matches.
- Dependencies: internal `tarSum` struct and `FileInfoSums` contents.
- Integration role: lets builder pipeline prune checksum entries after ignore evaluation without expanding the core `TarSum` interface globally.
- Risks:
  - In-place slice deletion while ranging can skip adjacent duplicates (index shift after `append(ts.sums[:i], ts.sums[i+1:]...)`).
  - Name matching is exact/case-sensitive here (unlike Windows-aware `GetFile`), which may diverge from other lookup semantics.
- Study notes: check caller expectations around duplicate-path removal and platform case behavior during ignore processing.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/builder_context_test.go`
- Purpose: Verifies `BuilderContext.Remove` behavior for non-existent and existent paths.
- Important symbols/configuration:
  - `TestTarSumRemoveNonExistent`: expects no size change after removing `""` and `"Anything"`.
  - `TestTarSumRemove`: expects one entry removed for `"etc/sudoers"`.
  - Uses real tar fixture and forces checksum population via `io.Copy(io.Discard, ts)`.
- Dependencies: `NewTarSum`, `Version0`, fixture archive under `testdata/.../layer.tar`.
- Integration role: guards builder ignore-related sum mutation correctness.
- Risks:
  - Only validates count deltas, not exact remaining members.
  - Does not exercise duplicate-name removal edge case (important given removal loop behavior).
- Study notes: add a duplicate-path fixture test to catch potential skip-on-delete behavior.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/fileinfosums.go`
- Purpose: Defines per-file checksum metadata interface/list plus lookup/sorting logic used by final TarSum assembly.
- Important symbols/configuration:
  - `FileInfoSumInterface` (`Name`, `Sum`, `Pos`), concrete `fileInfoSum`.
  - `FileInfoSums` helpers: `GetFile`, `GetAllFile`, `GetDuplicatePaths`, `SortByPos/Names/Sums`.
  - `SortBySums` uses duplicate-path detection to preserve archive order for colliding paths.
- Dependencies: `runtime.GOOS`, `strings.EqualFold`, `sort`.
- Integration role: deterministic ordering layer for checksum finalization, especially collision safety.
- Risks:
  - `GetAllFile`/duplicate checks are case-sensitive; `GetFile` is Windows-case-insensitive, so APIs are not fully symmetric.
  - `GetDuplicatePaths` returns later duplicates only, not first occurrence (intentional but subtle).
- Study notes: ordering semantics are central to avoiding false-equal hashes when tar contains path collisions.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/fileinfosums_test.go`
- Purpose: Unit tests for sorting and lookup behavior of `FileInfoSums`.
- Important symbols/configuration:
  - Synthetic dataset includes duplicate path `dup1` with positions 4 and 5.
  - Validates sort-by-sum/name/position and duplicate ordering by `Pos`.
  - Verifies `GetFile` first-match behavior and nil on missing key.
- Dependencies: `newFileInfoSums()` local fixture.
- Integration role: regression guard for deterministic checksum list ordering rules.
- Risks:
  - Tests do not cover Windows `EqualFold` branch.
  - Duplicate-path behavior in full `SortBySums` is indirectly tested but not deeply asserted for all positions.
- Study notes: good minimal coverage of collision ordering assumptions used by main checksum code.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/tarsum.go`
- Purpose: Core streaming TarSum implementation: reads tar stream, hashes normalized header+payload per file, emits (optionally gzipped) tar stream, computes final checksum string.
- Important symbols/configuration:
  - Constructors: `NewTarSum`, `NewTarSumHash`, `NewTarSumForLabel`.
  - Interfaces: `TarSum`, `THash`; default hash `DefaultTHash` (`sha256`).
  - `tarSum` state: readers/writers, hash state, `sums`, file tracking, buffer sizing (`8K/16K/32K` thresholds).
  - `Read`: drives tar iteration + per-file sum collection + output reserialization.
  - `Sum(extra []byte)`: sorts sums then hashes optional extra payload + per-file digests.
  - `standardHashConfigs`: only `sha256`/`sha512` accepted for label parsing.
- Dependencies: `archive/tar`, `gzip`, crypto hashes, header selector from versioning.
- Integration role: foundational checksum engine for build context/layer reproducibility and cache identity.
- Risks:
  - Mutable internal ordering: `Sum()` sorts `ts.sums` in place.
  - Error handling depends on streaming state transitions; partial reads can produce subtle behavior if callers misuse read lifecycle.
  - `NewTarSumHash` can accept weak custom hashes; security depends on caller policy (spec already frames algorithm as best-effort, non-attestation).
- Study notes: understanding `Read` control flow around `io.EOF`, header transitions, and flushing is key for debugging checksum mismatches.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/tarsum_spec.md`
- Purpose: Formal algorithm/spec narrative for TarSum design goals, versioning, header/body inclusion, ordering rules, and checksum format.
- Important symbols/configuration:
  - Output format: `{version}+{cipher}:{hex}`.
  - Version differences:
    - `Version0`: includes `mtime`, no xattrs.
    - `Version1+`: excludes `mtime`, includes sorted `SCHILY.xattr.*`.
  - Duplicate path rule: preserve order of occurrence for same path when sorting by file sums.
  - Security warning: not cryptographic attestation.
- Dependencies: references historical commits and tar format behavior.
- Integration role: normative reference for implementation and regression tests.
- Risks:
  - If implementation and spec drift, reproducibility bugs become hard to diagnose across versions.
- Study notes: useful checklist when auditing mismatched sums: header set/order, xattrs, duplicate-path ordering, extra payload inclusion.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/tarsum_test.go`
- Purpose: Comprehensive integration/unit/benchmark suite for TarSum constructors, streaming behavior, version/hash variants, empty tar handling, collision semantics, and performance.
- Important symbols/configuration:
  - `testLayers` matrix covers fixtures, versions, gzip toggle, collision tars, custom hashes.
  - `sizedTar` generates synthetic tars for stress/algorithm checks.
  - `TestTarSums` validates expected digest strings + selected hash name.
  - `TestIteration` validates header-selection effects including xattrs/casing.
  - Benchmarks span real fixture and synthetic large/many-file tars, with and without gzip.
- Dependencies: `gotest.tools`, real testdata archives, stdlib tar/gzip/crypto.
- Integration role: primary regression net for deterministic behavior and backward compatibility.
- Risks:
  - Includes md5/sha1 test hashes (explicitly marked insecure) for extensibility checks; should never imply production endorsement.
  - Benchmark helper assumes `sizedTar(...realFile=true)` returns `*os.File`; panic risk if changed.
- Study notes: `testLayers` expected sums are strong fixtures for detecting subtle behavior changes in header selection/order.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/versioning.go`
- Purpose: Defines TarSum version model, checksum-label parsing, and version-specific tar header selection logic.
- Important symbols/configuration:
  - `Version` enum: `Version0`, `Version1`, `VersionDev`.
  - Maps: `tarSumVersions`, `tarSumVersionsByName`.
  - APIs: `VersionLabelForChecksum`, `GetVersionFromTarsum`, `GetVersions`, `WriteV1Header`.
  - Selectors:
    - `v0TarHeaderSelect`: baseline ordered header fields including `mtime`.
    - `v1TarHeaderSelect`: removes `mtime`, merges/sorts xattrs; `h.Xattrs` overrides same key from PAX.
  - `registeredHeaderSelectors`: `VersionDev` currently mapped to v1 selector.
- Dependencies: stdlib tar header structure, string parsing/sorting.
- Integration role: central compatibility contract that controls per-file digest input across algorithm versions.
- Risks:
  - `VersionDev` behavior is intentionally floating; can change semantics.
  - Selector registration omission for new version yields `ErrVersionNotImplemented`.
- Study notes: xattr precedence/sorting logic is a key detail for reproducibility across tar writers.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/versioning_test.go`
- Purpose: Verifies version label extraction/parsing, known version set, and v1 xattr selection precedence/order.
- Important symbols/configuration:
  - `TestVersionLabelForChecksum`, `TestGetVersion`, `TestGetVersions`.
  - `TestSelectXattrsV1` checks final sorted triplet and `Xattrs` over `PAXRecords` precedence.
- Dependencies: `gotest.tools`, `slices.Contains` (Go stdlib slices package).
- Integration role: protects external checksum label compatibility and internal header selection rules.
- Risks:
  - `GetVersions` test checks membership/length, not deterministic ordering (map iteration non-deterministic by design).
- Study notes: useful reference for expected xattr merge semantics when debugging cross-platform tar metadata issues.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/internal/tarsum/writercloser.go`
- Purpose: Small abstraction for output writer behavior with optional flush/close no-ops.
- Important symbols/configuration:
  - `writeCloseFlusher` interface (`WriteCloser` + `Flush`).
  - `nopCloseFlusher`: wraps plain `io.Writer` to satisfy interface when compression is disabled.
- Dependencies: `io`.
- Integration role: lets `tarSum` use a unified writer path for gzip and non-gzip output modes.
- Risks:
  - No-op `Flush`/`Close` is intentional; callers must not assume fsync-like semantics.
- Study notes: this abstraction simplifies `Read` logic by removing mode branching at call sites.

