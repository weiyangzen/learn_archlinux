# Research: sources/desktop/qtbase/src/tools/moc/outputrevision.h

Source group: `group-014723-3769b9511991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/moc/CMakeLists.txt`
- **Purpose:** Defines how the `moc` tool is built inside Qt (`qt_internal_add_tool`).
- **Important symbols/config:** `TRY_RUN`, `CORE_LIBRARY Bootstrap`, install to `${INSTALL_LIBEXECDIR}`, `TOOLS_TARGET Core`, compile defines like `QT_MOC`, `QT_NO_FOREACH`, `QT_USE_NODISCARD_FILE_OPEN`.
- **Dependencies:** Local moc sources plus include dirs `../../3rdparty/tinycbor/src` and `../shared`.
- **Integration role:** Build-system entrypoint that wires moc into Qt toolchain and SBOM metadata (`qt_internal_extend_sbom`).
- **Risks/study notes:** Build behavior and macro set are centralized here; changing defines can alter parser/generator behavior globally.

## `sources/desktop/qtbase/src/tools/moc/cbordevice.h`
- **Purpose:** Small adapter that lets tinycbor write encoded output as formatted C/C++ byte/char literals to a `FILE*`.
- **Important symbols/config:** `CborDevice::callback`, `nextItem()`, `putByte()`, `putChar()`, formatting every 8 items; compile-time CBOR macros before `<cbor.h>`.
- **Dependencies:** `qtypes.h` for `uchar`, tinycbor API (`CborEncoderAppendType`, `CborError`), C stdio.
- **Integration role:** Used by plugin metadata generation to embed CBOR blobs into generated moc output.
- **Risks/study notes:** Escaping/print formatting is correctness-critical; bad escaping corrupts generated source.

## `sources/desktop/qtbase/src/tools/moc/collectjson.cpp`
- **Purpose:** Implements `--collect-json` mode: merge multiple moc JSON outputs into one JSON array.
- **Important symbols/config:** `collectJson(...)`, `readFromFile(...)`, deterministic hashing via `QHashSeed::setDeterministicGlobalSeed()`, sorted input filenames.
- **Dependencies:** Qt JSON/file APIs (`QFile`, `QJsonDocument`, `QJsonArray`), stdin/stdout handling.
- **Integration role:** Build tooling helper for downstream consumers that want aggregated machine-readable metaobject data.
- **Risks/study notes:** Assumes each input JSON top-level is an object; empty/invalid files are hard failures.

## `sources/desktop/qtbase/src/tools/moc/collectjson.h`
- **Purpose:** Declares `collectJson(...)` API used by `main.cpp`.
- **Important symbols/config:** `int collectJson(const QStringList&, const QString&, bool skipStdIn);`.
- **Dependencies:** QtCore string/list/global headers.
- **Integration role:** Interface boundary between CLI dispatch and JSON collection implementation.
- **Risks/study notes:** Header guard comment typo (`COLLECTOJSON`) is cosmetic but can confuse grep/review.

## `sources/desktop/qtbase/src/tools/moc/generator.cpp`
- **Purpose:** Core code generator: emits C++ metaobject structures/functions and optional plugin metadata blobs.
- **Important symbols/config:** `Generator::generateCode()`, `generateMetacall()`, `generateStaticMetacall()`, `generateSignal()`, `generatePluginMetaData()`, type helpers (`nameToBuiltinType`, `generateTypeInfo`), string table registration (`strreg/stridx`).
- **Dependencies:** Qt meta-type/object internals (`qmetaobject_p.h`, `qtmocconstants.h`), parser model (`ClassDef` etc.), tinycbor via `cbordevice.h` and `#include "cborencoder.c"`.
- **Integration role:** Consumes parsed `ClassDef` graph from `Moc` and produces final generated C++ that runtime metaobject system uses.
- **Risks/study notes:** Very high-complexity branch surface (properties, enums, constructors, bindables, plugin metadata, compatibility paths); regressions here break ABI/runtime reflection behavior.

## `sources/desktop/qtbase/src/tools/moc/generator.h`
- **Purpose:** Declares `Generator` class and private generation pipeline helpers.
- **Important symbols/config:** Constructor accepts `Moc`, `ClassDef`, known type maps, `requireCompleteTypes`; helper methods for strings/functions/properties/enums/metacalls.
- **Dependencies:** `moc.h` data model, stdio `FILE*`.
- **Integration role:** Formal API between parser phase and emission phase.
- **Risks/study notes:** Private helper granularity reflects generator architecture; useful roadmap for studying generator.cpp.

## `sources/desktop/qtbase/src/tools/moc/keywords.cpp`
- **Purpose:** Auto-generated lexer DFA tables for main C++/Qt tokenization in moc.
- **Important symbols/config:** `keyword_trans` state transition table; `keywords[]` entries mapping transitions to `Token` values (includes Qt macros like `Q_OBJECT_TOKEN`, `Q_PROPERTY_TOKEN`).
- **Dependencies:** `Token` enum and lexer engine in moc tokenizer components.
- **Integration role:** Fast keyword/operator recognition layer feeding parser tokens.
- **Risks/study notes:** Generated file, not hand-edited; manual edits are fragile and should be avoided.

## `sources/desktop/qtbase/src/tools/moc/main.cpp`
- **Purpose:** CLI frontend and orchestration: parse options, preprocess, parse, generate output/json/depfile.
- **Important symbols/config:** `runMoc(...)`, option handling (`-E`, `-D/-U`, `-I/-F`, `-M`, `--collect-json`, `--output-dep-file`, `--require-complete-types`, etc.), `argumentsFromCommandLineAndFile()` for `@file`.
- **Dependencies:** `Preprocessor`, `Moc`, `collectJson`, Qt command-line and file APIs, depfile helper (`depfile_shared.h`).
- **Integration role:** Entry point connecting all subsystems and exposing build-tool behavior.
- **Risks/study notes:** Many mode branches and compatibility flags; option interactions (`ignore-option-clashes`, include defaults, stdin/stdout cases) are primary behavioral risk area.

## `sources/desktop/qtbase/src/tools/moc/moc.cpp`
- **Purpose:** Main parser/semantic analyzer for Qt meta macros and C++ declarations; produces `classList` IR and triggers generation.
- **Important symbols/config:** `Moc::parse()`, `parseClassHead`, `parseType`, `parseFunction/parseMaybeFunction`, `parseProperty*`, `parsePluginData`, validation (`checkSuperClasses`, `checkProperties`, `checkListSizes`), `generate(...)` output preamble and class loop.
- **Dependencies:** `moc.h` model, `generator.h`, Qt private normalization/metaobject internals, JSON APIs.
- **Integration role:** Central transformation stage from token stream to structured metaobject definition and output artifacts.
- **Risks/study notes:** Heuristic parsing (`until`, template/angle handling, attributes) can be edge-case sensitive; warnings/errors enforce many Qt macro contracts.

## `sources/desktop/qtbase/src/tools/moc/moc.h`
- **Purpose:** Defines parser IR/data structures and `Moc` class public/private parsing API.
- **Important symbols/config:** `Type`, `FunctionDef`, `PropertyDef`, `EnumDef`, `ClassDef`, `NamespaceDef`, `Moc` methods and state (`knownQObjectClasses`, `metaTypes`, `includeFiles`, flags).
- **Dependencies:** `parser.h`, Qt containers/JSON/types, `qtmocconstants.h`, `qtyperevision.h`.
- **Integration role:** Core schema shared across preprocessing, parsing, validation, generation, and JSON serialization.
- **Risks/study notes:** Data model changes propagate widely; bitfields/flags and index semantics (`notifyId`, `relativeIndex`) are critical invariants.

## `sources/desktop/qtbase/src/tools/moc/outputrevision.h`
- **Purpose:** Single source of moc output format revision (`mocOutputRevision`).
- **Important symbols/config:** `enum { mocOutputRevision = 69 };` with note to sync in `qtmetamacros.h`.
- **Dependencies:** Included by generator and CLI description/version checks.
- **Integration role:** Compile-time compatibility gate between generated moc output and Qt headers.
- **Risks/study notes:** Revision mismatch intentionally hard-fails compilation; must be updated in lockstep with macro headers.

## `sources/desktop/qtbase/src/tools/moc/parser.cpp`
- **Purpose:** Base parser diagnostics/error handling implementation.
- **Important symbols/config:** `printMsg`, `error(...)` overloads (fatal via `exit(EXIT_FAILURE)`), `warning`, `note`, `defaultErrorMsg`.
- **Dependencies:** `parser.h`, `Symbol` location data, stdio/stdlib.
- **Integration role:** Shared diagnostics backend used by `Moc` and parsing helpers.
- **Risks/study notes:** Hard-exit error model simplifies control flow but makes recovery/testing of partial parse states harder.

## `sources/desktop/qtbase/src/tools/moc/parser.h`
- **Purpose:** Token-stream utility class with cursor movement, lookahead, and shared parse state.
- **Important symbols/config:** `symbols`, `index`, `test/next/lookup/peek`, include path model, current filename stack, diagnostic APIs and flags (`displayWarnings`, `activeQtMode`, `qmlMacroWarningIsFatal`).
- **Dependencies:** `symbols.h`, Qt container/types, stack.
- **Integration role:** Lightweight parsing framework inherited by `Moc`.
- **Risks/study notes:** Many methods are inline and assume valid index discipline; off-by-one errors here affect all parsing.

## `sources/desktop/qtbase/src/tools/moc/ppkeywords.cpp`
- **Purpose:** Auto-generated DFA tables for preprocessor tokenization (`PP_Token` stream).
- **Important symbols/config:** `pp_keyword_trans`, `pp_keywords[]` recognizing directives/operators (`#if`, `#define`, `defined`, `__has_include`, etc.).
- **Dependencies:** Preprocessor token enums/lexer logic.
- **Integration role:** Frontline scanner for preprocessing stage before moc semantic parsing.
- **Risks/study notes:** Generated artifact; correctness depends on generator pipeline, not manual editing.

