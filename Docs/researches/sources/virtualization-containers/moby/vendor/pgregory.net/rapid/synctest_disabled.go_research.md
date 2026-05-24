# Research: sources/virtualization-containers/moby/vendor/pgregory.net/rapid/synctest_disabled.go

Source group: `group-034543-3d524b75f4d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/.gitattributes`
- Purpose: Enforces LF line endings for Go source files in this vendored package.
- Key config: `*.go eol=lf`.
- Integration role: Keeps cross-platform checkouts consistent so generated/shrunk artifacts and diffs stay stable.
- Risk/study note: Minimal risk; only affects working-tree normalization, not runtime behavior.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/.gitignore`
- Purpose: Ignores editor files, test binaries/profiles, generated docs/visualization, and local testdata.
- Key config: ignores `/rapid.test*`, `cpu.prof`, `mem.prof`, `/testdata/`, `/vis-*.html`.
- Integration role: Prevents noisy artifacts from entering vendor history during upstream development.
- Risk/study note: Ignoring `/testdata/` is notable because rapid failfiles are written there during failing runs.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/CONTRIBUTING.md`
- Purpose: Contributor workflow guidance.
- Key guidance: report any issue (API/docs/workflow), discuss non-trivial changes via issue first, avoid stylistic-only PRs.
- Integration role: Sets maintainer expectations that affect upstream patch acceptance.
- Risk/study note: Explicitly ignores some `golint` style refactors; useful when proposing vendor sync changes.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/LICENSE`
- Purpose: MPL 2.0 license text for the vendored library.
- Key legal points: file-level copyleft, source availability obligations for covered files, patent clauses, termination conditions.
- Integration role: Governs redistribution/modification of vendored rapid code in moby.
- Risk/study note: Changes to covered source files may trigger MPL obligations when redistributed.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/README.md`
- Purpose: User-facing overview of rapid (Go property-based testing library).
- Key symbols/config: `Check`, generators (`SliceOf`, `MapOf`, `OneOf`, etc.), `MakeFuzz`, flags `-rapid.*`, env `RAPID_*`.
- Dependencies: Claims stdlib-only dependency footprint.
- Integration role: Explains intended usage patterns and compatibility expectations (“stable” major behavior).
- Risk/study note: Notes tradeoff vs fuzzing (`testing.F.Fuzz`) and that rapid focuses on structured generation + shrinking.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/TODO.md`
- Purpose: Upstream design backlog and known limitations.
- Key themes: generator coverage expansion, shrinking quality/performance, misalignment handling, caching, rejection behavior, wild research ideas.
- Integration role: Helps interpret current design compromises in code (especially shrink and repeat behavior).
- Risk/study note: “same traceback” shrinking constraint and misalignment concerns are explicitly acknowledged technical debt.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/collections.go`
- Purpose: Collection generators for slices/maps with optional distinctness/key derivation.
- Key symbols: `ID`, `SliceOfN`, `SliceOfNDistinct`, `MapOfN`, `MapOfNValues`, internal `sliceGen`/`mapGen`.
- Dependencies: `newRepeat`, `assertValidRange`, base `Generator` and `T`.
- Integration role: Core structured-data generation used by properties and shrink recording.
- Risk/study note: Distinctness uses rejection (`repeat.reject()`); high collision rates can cause invalid data/early stop pressure.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/combinators.go`
- Purpose: Generator combinators and composition primitives.
- Key symbols: `Custom`, `Deferred`, `Map`, `Filter`, `SampledFrom`, `OneOf`, `Permutation`, `Ptr`, `find`.
- Dependencies: `invalidData` panic protocol, `newRepeat`, index/range utilities.
- Integration role: Enables user-defined and recursive generators while preserving shrink metadata via grouped draws.
- Risk/study note: `Custom` must consume built-in generators; otherwise assertions fail. `find` has bounded retries (`small=5`), so restrictive filters can fail quickly.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/data.go`
- Purpose: Bitstream abstraction, PRNG-backed/random-replay streams, and draw/group recording.
- Key symbols: `bitStream`, `randomBitStream`, `bufBitStream`, `recordedBits`, `groupInfo`, `jsf64ctx`.
- Dependencies: stdlib `maphash`, `math/bits`; used by engine/shrinker/generators.
- Integration role: Fundamental reproducibility layer (seed -> draws -> replay/shrink).
- Risk/study note: `prune/removeGroup` is O(n²); expensive for large recorded group sets. Group end asserts catch invalid `Custom` behavior.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/doc.go`
- Purpose: Package-level GoDoc index and API map.
- Key symbols: categorizes primitive, collection, user-defined, and combinator generators; mentions `Check` and `T.Repeat`.
- Integration role: Primary in-editor/API reference for consumers.
- Risk/study note: Good quick map for auditing surface area before deep file reads.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/engine.go`
- Purpose: Runtime engine for executing checks, handling failures, reproduction, and shrinking orchestration.
- Key symbols/config: `flags` (`rapid.checks`, `rapid.steps`, `rapid.seed`, `rapid.failfile`, etc.), `Check`, `MakeCheck`, `MakeFuzz`, `doCheck`, `findBug`, `checkOnce`, `T`.
- Dependencies: stdlib `testing`, `flag`, `context`, `runtime`, plus local persist/shrink/data layers.
- Integration role: Central control plane connecting generation, error capture, failfile persistence, and minimization.
- Risk/study note: Flakiness detection depends on matching error+traceback; concurrency is partially supported for `*T` methods but not safe for `Draw` on same `*T`.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/floats.go`
- Purpose: Float32/Float64 generators with bounded ranges and shrink-friendly decomposition.
- Key symbols: `Float32Range`, `Float64Range`, `genFloatRange`, `genUfloatRange`, exponent/significand group labels.
- Dependencies: `math`, `bits`, int/uint range generation utilities.
- Integration role: Handles tricky float-domain generation while preserving structure for shrinking.
- Risk/study note: NaN rejected at API boundary; infinities allowed in bounds. Shrink behavior around exponent/fraction is complex and called out in TODO debt.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/generator.go`
- Purpose: Generic `Generator[V]` wrapper and draw/log/reference-compare mechanics.
- Key symbols: `Generator`, `Draw`, `Example`, `Filter`, `AsAny`, `newGenerator`.
- Dependencies: `sync.Once`, `reflect.DeepEqual`, engine panic/error path.
- Integration role: Uniform façade used by all concrete generators and combinators.
- Risk/study note: `Example` is for demos only and bounded by `exampleMaxTries`; `Draw` can enforce deterministic reference draws during replay.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/integers.go`
- Purpose: Integer and boolean generators across signed/unsigned widths with min/max/range APIs.
- Key symbols: `Int*`, `Uint*`, `Byte*`, `Bool`, `integerKindToInfo`, `integerGen`.
- Dependencies: arch-dependent `int/uint/uintptr` size constants, `genIntRange`/`genUintRange`.
- Integration role: Primitive numeric backbone for most higher-level generators.
- Risk/study note: API validates ranges and panics on invalid bounds; architecture-specific widths affect generated domain for `int/uint/uintptr`.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/make.go`
- Purpose: Reflection-based automatic generator construction (`Make`, `MakeCustom`).
- Key symbols/config: `MakeConfig{Types,Kinds,Fields}`, `newMakeKindGen`, `genAnyStruct/Map/Slice/Pointer/Array`.
- Dependencies: `reflect`, combinators (`Custom`, `Deferred`), primitive generators.
- Integration role: Rapid bootstrap for complex types without hand-written generators.
- Risk/study note: Recursive types may not terminate (documented). Unsupported kinds panic. Unexported struct fields are skipped.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/persist.go`
- Purpose: Save/load failing cases (“fail files”) for deterministic repro.
- Key symbols/config: `rapidVersion = "v0.4.8"`, `failFileName`, `saveFailFile`, `loadFailFile`, Windows reserved-name handling.
- Dependencies: filesystem I/O, scanner/parsing, timestamped naming.
- Integration role: Connects engine failure path to durable replay inputs under `testdata/rapid/...`.
- Risk/study note: Version mismatch causes failfile ignore; atomic-ish write via temp file + rename reduces corruption risk.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/shrink.go`
- Purpose: Failing-case minimization engine over recorded bitstream/groups.
- Key symbols: `shrinker`, `accept`, passes (`removeGroups`, `minimizeBlocks`, `sortGroups`, `removeGroupSpans`, float hacks), `compareData`.
- Dependencies: replay via `checkOnce` + `bufBitStream`, grouped-record model from `data.go`.
- Integration role: Converts reproducing failures into smaller deterministic counterexamples.
- Risk/study note: Acceptance requires identical traceback, which can block valid smaller failures; cache avoids repeated expensive replay attempts.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/statemachine.go`
- Purpose: Stateful/model-based testing API on top of random action sequences.
- Key symbols/config: `T.Repeat`, `StateMachine` interface, `StateMachineActions`, `validActionTries=100`, invariant action key `""`.
- Dependencies: generator sampling (`SampledFrom`), repeat helper, panic protocol.
- Integration role: Drives sequence-based checks with per-step invariant validation.
- Risk/study note: Skipped/invalid actions rely on panic classification and draw-count heuristic; action side effects before skip can invalidate assumptions.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/strings.go`
- Purpose: Rune/string and regex-constrained string/byte-slice generators.
- Key symbols: `Rune`, `RuneFrom`, `StringOfN`, `StringMatching`, `SliceOfBytesMatching`, `regexpGen.build`, caches (`sync.Map`).
- Dependencies: `unicode`, `regexp/syntax`, `utf8`, repeat/draw utilities.
- Integration role: Text-domain data generation including structured regex-guided synthesis.
- Risk/study note: Large Unicode table expansion can be memory-heavy; regex generation may reject/retry via `find`, impacting performance for strict patterns.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/synctest_disabled.go`
- Purpose: Go-version fallback when `testing/synctest` is unavailable.
- Key symbols/config: build tag `!go1.25`, `SyncTest` hard-fails with explanatory message.
- Integration role: Keeps API presence consistent across Go versions.
- Risk/study note: Any caller on <1.25 gets deterministic fatal, not silent no-op.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/synctest_enabled.go`
- Purpose: Go 1.25+ integration with `testing/synctest` while preserving rapid shrink/error semantics.
- Key symbols: build tag `go1.25`, `SyncTest`, `syncTestWithinRapid`, `underlyingTestingT`.
- Dependencies: `testing/synctest`, goroutine bridge, panic-to-`testError` conversion.
- Integration role: Allows deterministic scheduler “bubble” tests inside rapid properties without losing repro/shrink pipeline.
- Risk/study note: Complex state swap/restoration on shared `*T`; correctness depends on careful panic/cancel/cleanup handling.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/utils.go`
- Purpose: Core random sampling and repetition primitives used across generators.
- Key symbols: `genUintN*`, `genIntRange`, `flipBiasedCoin`, `loadedDie`, `repeat`, labels (`bias`, `@repeat`, etc.).
- Dependencies: `math`, `bits`, `bitStream` grouping.
- Integration role: Central biasing/rejection logic that shapes generated distributions and shrink-friendliness.
- Risk/study note: `repeat.reject` can force-stop or panic after many rejections; biased integer generation intentionally prefers small values/corners.

## `sources/virtualization-containers/moby/vendor/pgregory.net/rapid/vis.go`
- Purpose: Optional HTML visualization for shrink/debug bitstreams and groups.
- Key symbols/config: `visWriteHTML`, `visUint64Image`, embedded `visHTML`, `visCSS`, `visRebootCSS`.
- Dependencies: `html/template`, `image/png`, base64 encoding, color helpers.
- Integration role: Debug aid triggered by shrink path when `-rapid.debugvis` is enabled.
- Risk/study note: Non-essential runtime path, but useful for understanding group/discard behavior during minimization.

