# Research: sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/conditional_features_unittest.py

Source group: `group-025499-6bce43aa9e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/__init__.py`
- **Purpose**: Package marker for `mojom.parse`; currently empty.
- **Important symbols/config**: None.
- **Dependencies**: None directly.
- **Integration role**: Enables `from mojom.parse import ...` imports across lexer/parser/tests.
- **Risks**: None functionally; only import-path/package-structure coupling.
- **Study notes**: Safe place for future package-level exports if API surface is formalized.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/ast.py`
- **Purpose**: Defines Mojo parser AST node model (`Mojom`, `Struct`, `Interface`, etc.) plus shared list behavior.
- **Important symbols/config**:
  - `NodeBase`: common `filename`/`lineno`, strict type-based `__eq__`.
  - `NodeListBase`: typed list wrapper with `Append/Insert`, location propagation from first item.
  - Core node types: `Module`, `Import`, `Const`, `Enum/EnumValue`, `Struct/StructField`, `Union/UnionField`, `Interface/Method/Parameter`, `Feature`.
  - Wrapped identifiers represented as tuples (e.g. `('IDENTIFIER', 'foo.bar')`), while many types/defaults are plain strings.
- **Dependencies**: `os.path` for import path normalization.
- **Integration role**: Canonical IR between parser and downstream codegen/validation passes (e.g., conditional feature filtering).
- **Risks**:
  - Heavy use of `assert` for validation can be stripped with optimized Python (`-O`), reducing runtime checks.
  - Type encoding is stringly-typed; downstream logic must parse conventions (`int32[]?`, `rcv<Foo>`, etc.).
  - `StructField.__repr__` format string appears malformed (missing closing parenthesis in output string), reducing debug clarity.
- **Study notes**: Equality intentionally ignores source location unless subclasses compare content; this is tuned for tests, not semantic identity.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/ast_unittest.py`
- **Purpose**: Unit tests for AST base semantics, especially equality/list behavior.
- **Important symbols/config**:
  - `_TestNode`, `_TestNodeList` test doubles.
  - Validates `NodeBase.__eq__/__ne__`, location fields, `NodeListBase.Append/Insert/__iter__`.
- **Dependencies**: `unittest`, `mojom.parse.ast`.
- **Integration role**: Guards parser-facing AST invariants used by many other tests.
- **Risks**: Uses deprecated assertions (`assertEquals`, `assertNotEquals`) but still functional.
- **Study notes**: Confirms list location tracks first element, not last appended item.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/conditional_features.py`
- **Purpose**: Removes AST definitions gated by `[EnableIf=...]` / `[EnableIfNot=...]`.
- **Important symbols/config**:
  - `EnableIfError`: thrown for duplicate enable attributes on one definition.
  - `_IsEnabled()`: central predicate; enforces at most one of `EnableIf/EnableIfNot`.
  - `_FilterDisabledFromNodeList()` and `_FilterDefinition()`: recursive filtering for enums, methods, interface/struct/union/feature bodies.
  - `RemoveDisabledDefinitions()`: entry point; filters imports and top-level definitions then recurses.
- **Dependencies**: `mojom.error.Error`, `mojom.parse.ast`.
- **Integration role**: Post-parse transformation step before code generation; feature-flag pruning.
- **Risks**:
  - Mutates AST in place; callers must not assume original tree remains intact.
  - Duplicate-attribute detection is runtime-only and may surprise users if attribute validation expected earlier.
- **Study notes**: Definitions lacking `attribute_list` or with empty list are always retained.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/conditional_features_unittest.py`
- **Purpose**: Coverage for feature-conditional pruning across imports, consts, enums, methods, structs/unions/features.
- **Important symbols/config**:
  - `ENABLED_FEATURES = frozenset({'red','green','blue'})`.
  - `parseAndAssertEqual()` helper: parse -> filter -> parse expected -> compare AST.
- **Dependencies**: parser + AST + conditional filter modules, `unittest`.
- **Integration role**: Regression safety for filtering semantics in nested structures.
- **Risks**:
  - Three test methods share the same name `testMultipleEnableIfs`; in Python class definition, later ones override earlier ones, so only the last runs.
- **Study notes**: Good examples of expected retained/removed syntax patterns for both `EnableIf` and `EnableIfNot`.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/lexer.py`
- **Purpose**: PLY lexer for Mojom IDL tokens with custom lexical errors.
- **Important symbols/config**:
  - `Lexer` class defines keywords, tokens, regex rules, comments/newline handling.
  - Special validation rules: reject octal numerics, reject octal/hex ordinals, reject invalid string escapes.
  - Tokenization includes Mojo-specific keywords (`PENDING_REMOTE`, `FEATURE`, associated variants).
- **Dependencies**: `mojom.fileutil` (third-party path setup), `mojom.error.Error`, `ply.lex`.
- **Integration role**: Front-end token stream for `parser.py`; line numbers feed precise diagnostics.
- **Risks**:
  - Regex/ordering sensitivity is high; small changes can alter token precedence.
  - Keyword table is lowercase-mapped; case-sensitive behavior must stay aligned with language spec.
- **Study notes**: Handles both C and C++ comments and updates line numbers correctly, critical for parser error snippets.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/lexer_unittest.py`
- **Purpose**: Validates lexer tokenization and lexical error paths.
- **Important symbols/config**:
  - Monkey-patches `ply.lex.LexToken.__eq__` for value-based assertions.
  - Uses a zygote lexer and `.clone()` per test input for performance.
- **Dependencies**: `ply.lex`, `mojom.parse.lexer`, `unittest`.
- **Integration role**: Ensures grammar-layer tests receive stable tokenization behavior.
- **Risks**:
  - Monkey patching shared class can affect other tests if suite composition changes.
- **Study notes**: Focuses on single-token correctness and illegal-character error formatting.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/parser.py`
- **Purpose**: PLY yacc grammar producing `ast.Mojom` parse trees from source text.
- **Important symbols/config**:
  - `ParseError` with optional source snippet.
  - Grammar covers module/import ordering, definitions, attributes, enums/consts/struct/union/interface/methods/features, type forms (array/map/handle/associated/pending).
  - Hard limits: `_MAX_ORDINAL_VALUE`, `_MAX_ARRAY_SIZE` (`0xffffffff`).
  - Entry `Parse(source, filename)` builds lexer/parser each call with `write_tables=0`.
- **Dependencies**: `mojom.fileutil`, `mojom.error`, `mojom.parse.ast`, `mojom.parse.lexer`, `ply.lex`, `ply.yacc`.
- **Integration role**: Core frontend compiler stage; feeds AST consumers such as validators, feature filtering, code generators.
- **Risks**:
  - Uses Python `eval()` for string/literal unquoting and attribute values; risky if input is untrusted.
  - Type system is represented as encoded strings; semantic checking deferred to later passes.
  - Rebuilding yacc tables per call may impact performance at scale.
- **Study notes**: Explicitly reserves `feature` keyword handling in `p_error`; includes many syntax checks that fail early with targeted snippets.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom/parse/parser_unittest.py`
- **Purpose**: Extensive parser behavior and error-message regression suite.
- **Important symbols/config**:
  - Validates positive/negative cases for modules/imports, structs/interfaces/unions, enums, ordinals, attributes, arrays/maps, nullable and associated types, methods, handle subtypes.
  - Asserts exact error text including filename, line, and snippet formatting.
- **Dependencies**: `unittest`, parser/lexer/ast modules.
- **Integration role**: Primary correctness safety net for grammar and diagnostics.
- **Risks**:
  - String-exact error assertions are brittle to formatting changes.
  - Large monolithic test file may slow targeted maintenance.
- **Study notes**: Valuable as de facto language-spec examples; also documents which invalid constructs are expected to be caught here vs later semantic stages.

