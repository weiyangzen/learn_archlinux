# Research: sources/desktop/qtbase/src/tools/moc/preprocessor.cpp

Source group: `group-014724-7d2f8a538e27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/moc/preprocessor.cpp`

- **Purpose:** Implements moc’s preprocessor pipeline: input normalization, tokenization, macro definition/expansion, conditional evaluation, include resolution, and recursive preprocessing.
- **Important symbols/configuration:** `cleaned()`, `tokenize()`, `macroExpand()`/`macroExpandIdentifier()`, `substituteUntilNewline()`, `PP_Expression`, `resolveInclude()`, `preprocess()`, `preprocessed()`, `mergeStringLiterals()`, static `Preprocessor::preprocessOnly`.
- **Dependencies:** `Parser` APIs (`next/test/lookup/hasNext/symbols/index`), token tables from `ppkeywords.cpp` and `keywords.cpp`, `utils.h` lexical helpers, Qt I/O/path APIs (`QFile`, `QFileInfo`, `QDir`), `QVarLengthArray`, `QSet`, `QHash`.
- **Integration role:** Produces the preprocessed `Symbols` stream consumed by moc parsing stages; also rewrites `signals`/`slots` into Qt-specific tokens unless `QT_NO_KEYWORDS` is defined.
- **Risks/limitations:** Not a fully conforming C/C++ preprocessor (explicitly noted for expression integer semantics), limited numeric suffix handling, simplified token-pasting behavior, include deduping via `preprocessedIncludes` can differ from full compiler behavior, and recursion depth depends on nested includes/macros.
- **Study notes:** Line-number preservation is carefully maintained through backslash-newline cleanup; include lookup uses canonical paths plus a cache; `__has_include` is handled with real path resolution, including a second attempt for angle includes with macro-expanded content.

## FILE: `sources/desktop/qtbase/src/tools/moc/preprocessor.h`

- **Purpose:** Declares preprocessor state and API for moc preprocessing.
- **Important symbols/configuration:** `Macro` (`isFunction`, `isVariadic`, `arguments`, `symbols`), `Macros` hash, `Preprocessor` members (`macros`, `preprocessedIncludes`, include-resolution cache, `preprocessOnly`, `debugIncludes`).
- **Dependencies:** Inherits `Parser`; relies on `Symbols`, `SymbolStack`, and token types.
- **Integration role:** Public entrypoint is `preprocessed(filename, QFile*)`; private `preprocess()` drives recursive include/macro processing.
- **Risks/limitations:** Mutable shared state on the `Preprocessor` instance means behavior depends on lifecycle/reset discipline; static `preprocessOnly` is global across instances.
- **Study notes:** `TokenizeMode` enum defines the tokenizer state machine phases and is central to understanding `tokenize()` control flow.

## FILE: `sources/desktop/qtbase/src/tools/moc/symbols.h`

- **Purpose:** Defines token container/value types and macro-expansion stack mechanics.
- **Important symbols/configuration:** `SubArray` (slice identity + hash), `Symbol` (token + line + lexeme slice), `Symbols` (`QList<Symbol>`), `SafeSymbols`, `SymbolStack` (`hasNext`, `next`, `test`, `dontReplaceSymbol`, `excludeSymbols`).
- **Dependencies:** `token.h`, Qt containers/hash/string/view utilities.
- **Integration role:** Core data model passed between tokenizer, preprocessor, and parser; `SymbolStack` is essential for nested macro expansion while preventing recursive replacement loops.
- **Risks/limitations:** Slice APIs assume valid `from/len`; `unquotedLexem*` require quoted tokens; repeated set merging in `excludeSymbols()` can add overhead in deep expansion chains.
- **Study notes:** Equality/hashing compares slice content, not full backing arrays; this enables macro keys from token slices without forcing immediate substring materialization.

## FILE: `sources/desktop/qtbase/src/tools/moc/token.cpp`

- **Purpose:** Debug-only token-to-string helper implementation.
- **Important symbols/configuration:** `tokenTypeName(Token)` compiled only under `DEBUG_MOC`.
- **Dependencies:** `token.h` and its `FOR_ALL_TOKENS` macro list.
- **Integration role:** Supports diagnostics/logging during moc development/debugging.
- **Risks/limitations:** No runtime impact in non-debug builds.
- **Study notes:** Macro-driven switch keeps enum and debug names synchronized.

## FILE: `sources/desktop/qtbase/src/tools/moc/token.h`

- **Purpose:** Defines the canonical token enum used by moc lexer/parser/preprocessor.
- **Important symbols/configuration:** `FOR_ALL_TOKENS(F)` master token list, `Token` enum generation, `PP_*` aliases mapped to shared token values, `SPECIAL_TREATMENT_MARK` boundary used by tokenizer logic.
- **Dependencies:** `QtCore/qglobal.h`.
- **Integration role:** Shared vocabulary across moc components; preprocessing and C++ tokenization are unified via aliasing.
- **Risks/limitations:** Token ordering is semantically significant (especially around `SPECIAL_TREATMENT_MARK`); careless insertion/reordering can break tokenizer behavior.
- **Study notes:** Preprocessor tokens are mostly aliases, reducing duplication but requiring care when interpreting debug output and switch branches.

## FILE: `sources/desktop/qtbase/src/tools/moc/utils.h`

- **Purpose:** Small lexical utility helpers for whitespace/identifier checks and string literal scanning.
- **Important symbols/configuration:** `is_whitespace`, `is_space`, `is_ident_start`, `is_ident_char`, `is_identifier`, `skipQuote`.
- **Dependencies:** `QtMiscUtils` character predicates via `qtools_p.h`, STL `std::all_of`.
- **Integration role:** Used by tokenizer and preprocessing cleanup paths for low-level scanning decisions.
- **Risks/limitations:** `is_identifier` checks all chars as identifier chars but does not enforce first-char rules; `skipQuote` is a simple escaped-quote scanner, not a full C++ literal grammar parser.
- **Study notes:** These helpers are intentionally lightweight and performance-oriented, matching moc’s pragmatic (not fully standards-complete) preprocessing model.

