# Research: sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/template_test.go

Source group: `group-032797-382d117c7e81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/README.md`
- **Purpose**: User-facing guide for `pluginrpc-gen`, a code generator that builds RPC proxy code from Go interface definitions.
- **Important symbols/config**: Required flags `--type`, `-i`, `-o`; optional `--name`, repeated `--skip`, repeated `--tag`; method annotation `pluginrpc-gen:timeout-type={short|long}`.
- **Dependencies**: Assumes Go interfaces with **named params and named returns**; assumes `pluginrpc-gen` binary on `$PATH`.
- **Integration role**: Defines the contract used by `main.go`, `parser.go`, and template output expectations (timeouts, skipping methods, build tags, go:generate flow).
- **Risks**: README documents timeout annotation but not validation behavior; users may assume defaults/safety that implementation does not enforce.
- **Study notes**: Treat this as spec baseline, then verify implementation mismatches in `main.go` and `template.go`.

## FILE: `sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/main.go`
- **Purpose**: CLI entrypoint; parses flags, runs AST parse, executes template, formats generated code, writes output file.
- **Important symbols/config**: `stringSet` for multi-value flags (`--skip`, `--tag`), `checkFlags()`, `Parse()`, `generatedTempl`, `toLower()`.
- **Dependencies**: `flag`, `go/format`, local parser/template globals (`skipFuncs`, `Parse`, `generatedTempl`).
- **Integration role**: Bridges user CLI input to parser output + template rendering pipeline.
- **Risks**:
  - `rpcName` default is bound before flag parse (`*typeName` is empty at init), so omitted `--name` can yield empty RPC prefix.
  - `outputFile` default similarly binds early (`"_proxy.go"`), not based on runtime `-i`.
  - `checkFlags` does not require `--type`, so parse can fail later with weaker UX.
- **Study notes**: Good place to harden defaults/validation and reduce surprising CLI behavior.

## FILE: `sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/parser.go`
- **Purpose**: Parses one Go source file, extracts an interface definition, methods, args/returns, annotations, and required imports for generated proxy code.
- **Important symbols/config**: `ParsedPkg`, `function`, `fnArg`, `Parse`, `parseInterface`, `parseFunc`, `parseArgs`, `parseExpr`, `parseTimeoutType`, `extractDocumentation`, default `LongTimeout=2m`, `ShortTimeout=1m`.
- **Dependencies**: Go AST packages (`go/ast`, `go/parser`, `go/token`), `skipFuncs` global from `main.go`.
- **Integration role**: Produces normalized model consumed by `template.go` to generate final proxy source.
- **Risks**:
  - Requires all params/returns named (`errBadReturn`), strict but intentional.
  - Embedded interface parsing handles `*ast.Ident` only; external embedded interfaces (`pkg.Interface`) are not covered.
  - Import resolution by selector/path heuristics may miss edge naming cases.
  - `parseTimeoutType` accepts arbitrary values without validation; template later assumes `<value>Timeout` symbol exists.
  - Error text in `parseExpr` default is stale (`expected *ast.Ident or *ast.StarExpr`) despite broader support.
- **Study notes**: Core logic is small and test-backed; most fragility is around AST shape coverage and import/annotation edge cases.

## FILE: `sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/parser_test.go`
- **Purpose**: Validates parser behavior over fixtures: method extraction, type parsing, embedded interfaces, imports, alias imports, named-return enforcement, timeout/doc annotation handling.
- **Important symbols/config**: `TestParseWithMultipleFuncs`, `TestParsedImports`, `TestAliasedImports`, `TestParseWithMethodTimeoutAnnotation`, `assertName/assertNum`.
- **Dependencies**: Fixture file `fixtures/foo.go`; Go `testing`.
- **Integration role**: Regression safety net for AST parsing model feeding code generation.
- **Risks**:
  - No tests for malformed/unknown timeout annotation values.
  - No tests for selector-based embedded interfaces or cross-file interface definitions.
  - Parser-only tests do not ensure generated code compiles for all parsed signatures.
- **Study notes**: Coverage is good for common parser paths; gaps align with known parser/template assumptions.

## FILE: `sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/template.go`
- **Purpose**: Defines template helpers and the generator template that emits proxy request/response structs and RPC forwarding methods.
- **Important symbols/config**: `templFuncs`, `marshalType(error->string)`, `isErr`, `buildImports`, `goduration`, `title`, `generatedTempl`.
- **Dependencies**: `text/template`, generated code dependency on `github.com/moby/moby/v2/pkg/plugins`, plus parser-produced imports.
- **Integration role**: Converts parsed interface model into compilable Go proxy glue with timeout wiring and error marshaling.
- **Risks**:
  - Generated method body assigns `err = pp.CallWithOptions(...)`; methods without named `err` return will not compile.
  - `timeout-type` annotation value is interpolated directly (`{{ .TimeoutType }}Timeout`), so unsupported values break compile.
  - Always injects `errors`, `time`, `plugins` imports, which can become unused depending on generated content.
  - Uses deprecated `strings.Title` (explicitly suppressed).
- **Study notes**: Strongly coupled to interface conventions (named returns, especially `err`); enforcing these in parser/CLI would reduce generation failures.

## FILE: `sources/virtualization-containers/moby/pkg/plugins/pluginrpc-gen/template_test.go`
- **Purpose**: Unit test for `goduration` formatting behavior.
- **Important symbols/config**: `TestGoduration` cases for hour/min/sec/zero/nanosecond formatting.
- **Dependencies**: Go `time`, `testing`.
- **Integration role**: Guards deterministic timeout constant rendering in generated code.
- **Risks**: Narrow scope; template emission correctness, import usage, and generated compile validity are untested here.
- **Study notes**: Add golden-template or compile-check tests to catch end-to-end generator regressions.

