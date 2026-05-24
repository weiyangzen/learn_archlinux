# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/objcompiler.go

Source group: `group-037385-e0282568ce9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/.gitmodules`
- Purpose: Declares a git submodule for JSON Schema conformance tests.
- Important symbols/configuration: `testdata/JSON-Schema-Test-Suite` path, upstream URL, `branch = main`.
- Dependencies: External repository `json-schema-org/JSON-Schema-Test-Suite`.
- Integration role: Supports upstream library testing/compliance validation, though submodules are often not used in vendored consumers.
- Risks: Vendored trees may omit submodule contents; test reproducibility depends on external branch tip if not pinned by commit.
- Study notes: Treat this as upstream development metadata, not runtime behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/.golangci.yml`
- Purpose: Lint policy for upstream project quality checks.
- Important symbols/configuration: Enables `nakedret`, `errname`, `godot`, `misspell`.
- Dependencies: `golangci-lint` ecosystem.
- Integration role: Contributor/dev workflow only; not used directly by runtime.
- Risks: Version-sensitive lint rules can drift across toolchain versions.
- Study notes: Useful for understanding coding style expectations in this vendored library.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/.pre-commit-hooks.yaml`
- Purpose: Defines a pre-commit hook for schema validation CLI.
- Important symbols/configuration: Hook `jsonschema-validate`, entry `jv`, local dependency `./cmd/jv`.
- Dependencies: `pre-commit` framework and Go build of CLI command.
- Integration role: Dev-time guardrail ensuring JSON adheres to schema before commit.
- Risks: Hook availability depends on local tool setup; can be stale in vendored copies.
- Study notes: Confirms upstream expects CLI (`jv`) as first-class interface.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/.swp`
- Purpose: Vim swap/buffer artifact, not source code.
- Important symbols/configuration: Binary header (`b0VIM`), host/user metadata, partial diff-like text fragments.
- Dependencies: Editor state file format.
- Integration role: None in intended build/runtime; likely accidental inclusion.
- Risks: Leaks local environment metadata; may confuse tooling/scanners; indicates vendor hygiene issue.
- Study notes: Ignore for code semantics; flag for cleanup in supply-chain review.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/LICENSE`
- Purpose: Apache License 2.0 legal terms for redistribution/use.
- Important symbols/configuration: Patent grant, NOTICE obligations, disclaimer, liability limits.
- Dependencies: Legal compliance process.
- Integration role: Governs how this vendored dependency can be distributed/modified.
- Risks: Downstream must preserve notices and comply with Apache-2.0 conditions.
- Study notes: No code behavior impact, but critical for packaging/compliance.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/README.md`
- Purpose: Capability overview and CLI usage docs.
- Important symbols/configuration: Supported drafts (4/6/7/2019-09/2020-12), format/content assertions, custom vocabularies, `jv` options and exit codes.
- Dependencies: JSON-Schema-Test-Suite, bowtie compliance references, CLI module `cmd/jv`.
- Integration role: High-level contract for what this library should do in skopeo vendor context.
- Risks: Doc version (`v6.0.2`) may diverge from exact vendored code state.
- Study notes: Useful map for where to inspect implementation (`compiler`, `validator`, `format`, `vocab`).

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/compiler.go`
- Purpose: Core compile pipeline from schema location to compiled `*Schema`.
- Important symbols/configuration: `Compiler` struct, `DefaultDraft`, `AssertFormat`, `AssertContent`, `AssertVocabs`, registration methods, `Compile`, queue-based `doCompile`.
- Dependencies: `roots` subsystem for loading/resource resolution; `objCompiler` for keyword compilation; stdlib `regexp`, `slices`.
- Integration role: Entry point for consumers creating reusable compiled schemas.
- Risks: Behavior changes by draft/version flags; incorrect loader or regex engine customization can alter validation semantics.
- Study notes: Queue/dedup (`enqueue`) plus dynamic anchor handling (draft 2020) are key to understanding reference behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/content.go`
- Purpose: Built-in content decoding/media-type validation primitives.
- Important symbols/configuration: `Decoder`, `MediaType`, default `base64` decoder, default `application/json` media type with `UnmarshalJSON`.
- Dependencies: `encoding/base64`, `encoding/json`, library `UnmarshalJSON`.
- Integration role: Used when `AssertContent` is enabled and schema includes content keywords.
- Risks: Limited built-ins; unsupported encodings/media types silently require custom registration.
- Study notes: `contentSchema` support depends on media type providing `UnmarshalJSON`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/draft.go`
- Purpose: Draft/dialect model and built-in draft definitions.
- Important symbols/configuration: `Draft4/6/7/2019/2020`, `subschemas`, vocabulary sets, `draftFromURL`, dialect methods (`hasVocab`, `activeVocabs`, `getSchema`), parse/duplicate error types.
- Dependencies: `Compiler` init path compiles metaschemas and vocab metaschemas at startup.
- Integration role: Determines keyword availability, `$id` semantics, metaschema/vocabulary behavior.
- Risks: Init-time metaschema compilation is critical path; mismatch in `$schema`/vocab can produce hard compile errors.
- Study notes: Understand difference between default vocabs and asserted vocabs; this drives compile+validate behavior for 2019+.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/format.go`
- Purpose: Built-in `format` validators and parsing helpers.
- Important symbols/configuration: `Format` registry and validators for pointer/uuid/duration/ip/email/date-time/uri/template/semver.
- Dependencies: stdlib `net/netip`, `net/url`, `time`, `strconv`, `strings`; `LocalizableError`.
- Integration role: Activated via compile-time format handling and runtime validation when assertions enabled.
- Risks: Strict interpretations may differ from other implementations; known note that Go time parsing lacks leap-second support.
- Study notes: URI/IRI share same validator here; `regex` is special-cased elsewhere via pluggable regexp engine.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/go.work`
- Purpose: Go workspace for upstream multi-module development.
- Important symbols/configuration: `go 1.21.1`, `use .` and `./cmd/jv`, commented local replace.
- Dependencies: Go workspace tooling.
- Integration role: Dev setup only; usually irrelevant to vendored dependency build in consumers.
- Risks: Can mislead if downstream assumes workspace semantics inside vendor tree.
- Study notes: Signals CLI and library are developed together.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/go.work.sum`
- Purpose: Workspace dependency checksums.
- Important symbols/configuration: Checksums for `golang.org/x/*` and prior jsonschema module version metadata.
- Dependencies: Go module integrity mechanism.
- Integration role: Mostly dev/workspace bookkeeping.
- Risks: Staleness/noise in vendor snapshots.
- Study notes: Not runtime logic.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/loader.go`
- Purpose: Resource loading abstraction and default loading pipeline.
- Important symbols/configuration: `URLLoader`, `FileLoader`, `SchemeURLLoader`, embedded metaschema FS, `defaultLoader`, `UnmarshalJSON` (number-preserving), load/draft resolution errors.
- Dependencies: `embed`, `net/url`, filesystem APIs, metaschema assets, `draftFromURL`.
- Integration role: Resolves local/remote schema documents and built-in metaschemas before compile.
- Risks: Network/URL loader behavior affects determinism/security; missing loader yields load errors.
- Study notes: Built-in metaschema interception (`json-schema.org`) avoids external fetch for official drafts.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/objcompiler.go`
- Purpose: Compiles schema object keywords into `Schema` fields across draft versions.
- Important symbols/configuration: `compileDraft4/6/7/2019/2020`, enqueue helpers for refs/subschemas, format/content/vocab extension compilation.
- Dependencies: `Compiler`, `root/resource/dialect`, regex engine, built-in/custom format/content registries.
- Integration role: Central translation from raw map JSON schema to executable validation structure.
- Risks: Draft-conditional branches are dense; subtle differences (`$ref` ignore rules, unevaluated behavior, dynamic refs) can cause regressions.
- Study notes: This file is the best place to trace how a given keyword becomes runtime behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/output.go`
- Purpose: Error rendering and standardized output structures.
- Important symbols/configuration: `ValidationError` display, `FlagOutput`, `OutputUnit`, basic vs detailed output, localization via `message.Printer`.
- Dependencies: `kind` package for error kinds/keyword paths; `x/text` localization.
- Integration role: Public-facing diagnostics contract for CLI/API consumers.
- Risks: Output field naming includes `AbsoluteKeywordLocation` capitalized atypically in JSON tag; compatibility expectations matter.
- Study notes: `skip()` logic collapses single-reference wrappers to reduce noise in nested outputs.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/position.go`
- Purpose: Generic path traversal system for locating subschemas.
- Important symbols/configuration: `Position` interface, `AllProp`, `AllItem`, `Prop`, `Item`, `SchemaPath`, `schemaPath` parser.
- Dependencies: Used by draft/vocabulary subschema discovery.
- Integration role: Powers resource collection recursion over keyword-defined schema locations.
- Risks: If schema path definitions are wrong/incomplete, refs/resources may be missed.
- Study notes: `SchemaPath.collect` recursively builds pointer->value maps for all matched subschema nodes.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/root.go`
- Purpose: Root-document resource/anchor resolution and cloning.
- Important symbols/configuration: `root`, `resource`, `resolve`, `resolveFragmentIn`, `collectAnchors`, duplicate anchor/unsupported vocab errors.
- Dependencies: `urlPtr`, fragment/anchor utilities, draft-specific anchor semantics.
- Integration role: Connects `$id`, anchors, and intra-document resolution to compiler and validator.
- Risks: Anchor collisions and draft-specific ignore rules (`$ref` object) can produce non-obvious behavior.
- Study notes: Dynamic anchors (2020) are collected into `resource.dynamicAnchors` for later dynamic-ref resolution.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/roots.go`
- Purpose: Multi-root manager for loading, resource collection, metaschema validation, and subschema expansion.
- Important symbols/configuration: `roots`, `collectResources`, `ensureSubschema`, `validate`, draft/schema mismatch and cycle errors.
- Dependencies: `defaultLoader`, `root`, `dialect`, `Vocabulary`, metaschema validation through `Schema.validate`.
- Integration role: Backbone for compiler correctness across external refs and mixed dialects.
- Risks: Complex recursion/state cloning; mistakes can affect cycle detection, dialect assignment, or incremental compilation consistency.
- Study notes: `ensureSubschema` clones root before mutation to keep root state coherent when incrementally discovering subschemas.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/schema.go`
- Purpose: Core compiled schema data model and type utilities.
- Important symbols/configuration: `Schema` struct fields per keyword/draft, `Types`, `Enum`, `DynamicRef`, `newSchema`.
- Dependencies: Used by compiler, validator, output, vocabulary extensions.
- Integration role: Shared contract between compile phase and validate phase.
- Risks: Large mutable struct with many optional fields; incorrect assumptions about nil/zero semantics can break validation logic.
- Study notes: `Types` bitmask and `Enum` cached type mask optimize common validation checks.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/util.go`
- Purpose: URL/pointer/fragment utilities, equality/hash helpers, and common errors.
- Important symbols/configuration: `absolute`, `url.join`, pointer escape/unescape, `urlPtr.lookup`, numeric-safe `equals`, `duplicates`, `LocalizableError`.
- Dependencies: `net/url`, `filepath/runtime`, `maphash`, `big.Rat`, `kind` errors.
- Integration role: Foundational helpers used across loader/compiler/validator.
- Risks: URL/pointer correctness is critical for reference resolution; subtle platform behavior (Windows paths, opaque URLs) handled here.
- Study notes: `duplicates` switches strategy at length >20 using hash+deep-equality fallback.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/validator.go`
- Purpose: Runtime JSON instance validation engine.
- Important symbols/configuration: `Schema.Validate`, `validator` state machine, object/array/string/number checks, refs (`$ref/$recursiveRef/$dynamicRef`), conditional keywords, unevaluated tracking, cycle detection (`scope`), `ValidationError`.
- Dependencies: `kind` package for structured errors, schema model, utility equality/number helpers, vocabulary extensions.
- Integration role: Executes the compiled schema contract; main behavioral core for consumers.
- Risks: High complexity and draft-conditional behavior; recursion/cycle and unevaluated propagation are common bug surfaces.
- Study notes: Validation short-circuiting via `boolResult` and error aggregation semantics are important when reading behavior differences between keyword groups.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/vocab.go`
- Purpose: Extension API for custom vocabularies at compile and validate time.
- Important symbols/configuration: `Vocabulary`, `SchemaExt`, `CompilerContext`, `ValidatorContext` helper methods (`Validate`, `AddError`, evaluated markers, equality/duplicates).
- Dependencies: Hooks directly into `objCompiler` and `validator`.
- Integration role: Enables user-defined keywords/subschema locations beyond built-in drafts.
- Risks: Extension code can violate assumptions (e.g., unevaluated tracking) if helpers are misused.
- Study notes: `Enqueue` and `Validate` helpers are the main integration seam for custom keyword implementations.

