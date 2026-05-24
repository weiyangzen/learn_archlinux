# Research: sources/desktop/qtbase/tests/auto/tools/moc/single-quote-digit-separator-n3781.h

Source group: `group-016568-d792cfe6f448`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-016568-d792cfe6f448

### `sources/desktop/qtbase/tests/auto/tools/moc/.gitattributes`
- **Purpose:** Force line-ending behavior for one fixture (`win-newlines.h`).
- **Key config:** `win-newlines.h -crlf` disables CRLF normalization.
- **Integration/risk/study:** Supports newline-parsing tests; risk is platform/git config drift causing parser regressions to be hidden.

### `sources/desktop/qtbase/tests/auto/tools/moc/.gitignore`
- **Purpose:** Ignore generated test artifacts.
- **Key config:** `tst_moc`, `allmocs.json`.
- **Integration/risk/study:** Keeps tree clean after local test runs; risk is stale ignored outputs masking failures if reused manually.

### `sources/desktop/qtbase/tests/auto/tools/moc/CMakeLists.txt`
- **Purpose:** Defines `tst_moc` auto-test and JSON comparison pipeline for `moc`.
- **Key symbols/config:** `qt_wrap_cpp(... --output-json)`, `JSON_HEADERS`, conditional source additions by compiler/platform/modules, post-build `moc --collect-json`, baseline copy (`allmocs_baseline.json`), explicit deps on `Qt::moc`/`Qt::qtpaths`.
- **Dependencies/integration:** Uses Qt internal CMake APIs and optional Qt modules (`DBus`, `Concurrent`, `Network`, `Sql`); central orchestration layer for all header fixtures.
- **Risks/study:** Highly condition-driven matrix can produce platform-specific blind spots; study how `comparison_relevant_moc_list` and `allmocs_baseline_in.json` are compared in `tst_moc.cpp` (not provided here).

### `sources/desktop/qtbase/tests/auto/tools/moc/Header`
- **Purpose:** Minimal `Q_OBJECT` fixture.
- **Key symbols:** `class Object : QObject`, `Q_OBJECT`.
- **Integration/risk/study:** Likely smoke test for basic moc generation path; low risk, good sanity sentinel.

### `sources/desktop/qtbase/tests/auto/tools/moc/allmocs_baseline_in.json`
- **Purpose:** Golden baseline of expected `moc --output-json` metadata across many parser edge cases.
- **Key content:** Per-input-file records (`classes`, enums/flags/properties/signals/slots/methods, `outputRevision`).
- **Dependencies/integration:** Compared against generated `allmocs.json` after custom command collection.
- **Risks/study:** Very sensitive to moc schema/revision changes; key upgrade choke-point when parser behavior legitimately evolves.

### `sources/desktop/qtbase/tests/auto/tools/moc/assign-namespace.h`
- **Purpose:** Tests namespace alias parsing.
- **Key symbols:** nested namespaces, `namespace Mine = Qt;`, `namespace Theirs = A::Nested::Space;`.
- **Integration/risk/study:** Ensures alias handling doesn’t break symbol resolution; likely parser-only coverage.

### `sources/desktop/qtbase/tests/auto/tools/moc/backslash-newlines.h`
- **Purpose:** Stress tests escaped-newline and comment/newline corner cases.
- **Key symbols:** macro with line continuation (`#define value 0\ 1`), slot chosen via `#if value`, trailing backslash comment fixture.
- **Dependencies/integration:** Included in JSON baseline set.
- **Risks/study:** Preprocessor/newline lexing regressions can crash moc or mis-detect slots.

### `sources/desktop/qtbase/tests/auto/tools/moc/c-comments.h`
- **Purpose:** Validate multiline C-comment handling inside `#if`.
- **Key symbols:** `#if 0 /*...*/ || defined(Q_MOC_RUN) || 1`.
- **Integration/risk/study:** Guards against tokenizer confusion around comment boundaries in preprocessor conditions.

### `sources/desktop/qtbase/tests/auto/tools/moc/cstyle-enums.h`
- **Purpose:** Cover legacy C-style enum typedefs in gadgets.
- **Key symbols:** `Q_GADGET`, `typedef enum ...`, `Q_ENUM`, `Q_ENUMS`.
- **Integration/risk/study:** Confirms both modern and legacy enum registration paths stay functional.

### `sources/desktop/qtbase/tests/auto/tools/moc/cxx-attributes.h`
- **Purpose:** Exercise C++11 attribute parsing around Qt macros, methods, signals/slots, namespace/gadget enums.
- **Key symbols:** `[[deprecated]]`, custom attributes (`tst_moc::...`), `Q_NAMESPACE`, `Q_ENUM_NS`, `Q_FLAG_NS`, `Q_MOC_RUN`-dependent deprecation macros.
- **Integration/risk/study:** High parser complexity; risk of attribute-bracket tokenization bugs and compiler-specific branches (MSVC guard).

### `sources/desktop/qtbase/tests/auto/tools/moc/cxx11-enums.h`
- **Purpose:** Validate enum class/typed enum/flags extraction in gadgets and QObject.
- **Key symbols:** `Q_DECLARE_FLAGS`, `Q_ENUM`, `Q_FLAG`, legacy `Q_ENUMS/Q_FLAGS`.
- **Integration/risk/study:** Ensures correct enum ordering/types/flag aliases in emitted JSON/metaobject.

### `sources/desktop/qtbase/tests/auto/tools/moc/cxx11-explicit-override-control.h`
- **Purpose:** Test slot parsing with `override/final/sealed` permutations and ordering.
- **Key symbols:** `Q_DECL_FINAL`, C++ keywords conditionally macro-hidden from moc, pure virtual slots.
- **Integration/risk/study:** Catches grammar ambiguity around cv-qualifiers + override/final placement.

### `sources/desktop/qtbase/tests/auto/tools/moc/cxx11-final-classes.h`
- **Purpose:** Test class-level `final/sealed` parsing with/without export macros.
- **Key symbols:** `Q_DECL_FINAL`, `final`, `sealed`, `EXPORT_MACRO*`.
- **Integration/risk/study:** Ensures class modifier tokens don’t break `Q_OBJECT` detection.

### `sources/desktop/qtbase/tests/auto/tools/moc/cxx11-trailing-return.h`
- **Purpose:** Validate trailing return types across slots/signals/invokables.
- **Key symbols:** `auto ... -> type`, inline/out-of-class definitions, `Q_SLOT/Q_SIGNAL/Q_INVOKABLE`.
- **Integration/risk/study:** Important for modern syntax coverage; regression risk in function signature normalization.

### `sources/desktop/qtbase/tests/auto/tools/moc/cxx17-namespaces.h`
- **Purpose:** Verify C++17 nested namespace syntax support and fallback form.
- **Key symbols:** `namespace A::B`, `Q_NAMESPACE`, `Q_ENUM_NS`, nested gadgets.
- **Integration/risk/study:** Ensures parser parity between C++17 syntax and legacy nesting.

### `sources/desktop/qtbase/tests/auto/tools/moc/dir-in-include-path.h`
- **Purpose:** Validate interface discovery via include-path directory headers.
- **Key symbols:** `#include <Plugin>`, `Q_INTERFACES(MyInterface)`.
- **Dependencies/integration:** Needs include dirs from CMake (`testproject`, `testproject/include`).
- **Risks/study:** Include-path/environment sensitive; good for integration-level parser wiring.

### `sources/desktop/qtbase/tests/auto/tools/moc/dollars.h`
- **Purpose:** Compiler-extension test for `$` in identifiers/macros.
- **Key symbols:** `$NS`, `$CLS`, `$` in method/property names/macros.
- **Integration/risk/study:** Compiler-specific (GCC/Clang) fixture; parser portability risk.

### `sources/desktop/qtbase/tests/auto/tools/moc/enum_inc.h`
- **Purpose:** Include fragment used inside enum declarations.
- **Key symbols:** enumerators `parcel`, `part`.
- **Integration/risk/study:** Drives include-in-enum parsing in `enum_with_include.h`.

### `sources/desktop/qtbase/tests/auto/tools/moc/enum_with_include.h`
- **Purpose:** Test `#include` inside unscoped and scoped enum bodies.
- **Key symbols:** inline include of `enum_inc.h` in `enum` and `enum class`.
- **Integration/risk/study:** Ensures preprocessor expansion doesn’t corrupt enum token stream.

### `sources/desktop/qtbase/tests/auto/tools/moc/error-on-wrong-notify.h`
- **Purpose:** Negative fixture for malformed `Q_PROPERTY` NOTIFY usage.
- **Key symbols:** `Q_PROPERTY(... NOTIFY fooChanged)` with missing signal.
- **Integration/risk/study:** Should trigger moc diagnostics; useful for validating error paths.

### `sources/desktop/qtbase/tests/auto/tools/moc/escapes-in-string-literals.h`
- **Purpose:** Ensure escape sequences in `Q_CLASSINFO` strings are preserved/parsing-safe.
- **Key symbols:** `\x53`, `\123`, `\n`.
- **Integration/risk/study:** String lexer correctness and metadata value fidelity test.

### `sources/desktop/qtbase/tests/auto/tools/moc/extraqualification.h`
- **Purpose:** Negative test for invalid extra-qualified member declarations in class scope.
- **Key symbols:** `void Test::badFunctionDeclaration()`.
- **Integration/risk/study:** Expected warning/no codegen behavior; guards against generating metadata for invalid C++.

### `sources/desktop/qtbase/tests/auto/tools/moc/flags-property-integer-access.h`
- **Purpose:** Tests flags-typed property with integer getter/setter interop.
- **Key symbols:** `Q_DECLARE_FLAGS`, `Q_FLAG`, `Q_PROPERTY(Flags...)`, getter/setter using `uint`.
- **Integration/risk/study:** Type mismatch/deprecation behavior likely version-sensitive (Qt <7 branch in CMake).

### `sources/desktop/qtbase/tests/auto/tools/moc/forgotten-qinterface.h`
- **Purpose:** Interface inheritance without `Q_INTERFACES` declaration.
- **Key symbols:** `Q_DECLARE_INTERFACE`, class implements interface but lacks interface macro.
- **Integration/risk/study:** Negative/edge behavior around plugin interface metadata completeness.

### `sources/desktop/qtbase/tests/auto/tools/moc/forward-declared-param.h`
- **Purpose:** Validate forward-declared/template parameter types in signals/slots.
- **Key symbols:** `Q_MOC_INCLUDE("forwarddeclaredparam.h")`, overloaded slot/signal templates, `QSet<T>`, `Q_DECLARE_METATYPE`.
- **Integration/risk/study:** Ensures moc can parse/store unresolved-yet-includable types.

### `sources/desktop/qtbase/tests/auto/tools/moc/forwarddeclaredparam.h`
- **Purpose:** Concrete definitions referenced by `Q_MOC_INCLUDE`.
- **Key symbols:** `ForwardDeclaredParam`, `ForwardDeclaredContainer<T>`.
- **Integration/risk/study:** Support file for prior fixture; include-order correctness matters.

### `sources/desktop/qtbase/tests/auto/tools/moc/function-with-attributes.h`
- **Purpose:** Test compiler-specific function deprecation attributes on slots.
- **Key symbols:** GNU `__attribute__((deprecated))`, MSVC `__declspec(deprecated)`.
- **Integration/risk/study:** Macro branches include `Q_MOC_RUN`; verifies attribute stripping/tolerance.

### `sources/desktop/qtbase/tests/auto/tools/moc/fwdclass1.h`
- **Purpose:** Forward-declared property support file with single-include guard trap.
- **Key symbols:** `#error` on second include.
- **Integration/risk/study:** Detects duplicate/incorrect `Q_MOC_INCLUDE` expansion behavior.

### `sources/desktop/qtbase/tests/auto/tools/moc/fwdclass2.h`
- **Purpose:** Same as `fwdclass1.h` for second type.
- **Key symbols:** one-time include enforcement.
- **Integration/risk/study:** Supports include deduplication testing.

### `sources/desktop/qtbase/tests/auto/tools/moc/fwdclass3.h`
- **Purpose:** Same as `fwdclass1.h` for third type.
- **Key symbols:** one-time include enforcement.
- **Integration/risk/study:** Combined with multi-location `Q_MOC_INCLUDE` in `moc_include.h`.

### `sources/desktop/qtbase/tests/auto/tools/moc/gadgetwithnoenums.h`
- **Purpose:** Ensure `Q_GADGET` works without enums and in derived gadget with enum.
- **Key symbols:** base gadget no enum, derived gadget with `Q_ENUM`.
- **Integration/risk/study:** Covers inheritance + mixed enum presence.

### `sources/desktop/qtbase/tests/auto/tools/moc/grand-parent-gadget-class.h`
- **Purpose:** Test metaobject behavior for gadgets inheriting via intermediate non-gadget/CRTP layers.
- **Key symbols:** `BaseGadget`, `Derived`, `CRTP<T>`, `DerivedGadget`, `CRTPDerivedGadget`.
- **Integration/risk/study:** Complex superclass-name resolution in emitted metadata.

### `sources/desktop/qtbase/tests/auto/tools/moc/interface-from-framework.h`
- **Purpose:** Interface parsing via framework-style include path.
- **Key symbols:** `#include <Test/testinterface.h>`, `Q_INTERFACES(TestInterface)`.
- **Integration/risk/study:** Looks intentionally invalid/incomplete C++ (`virtual inline foobar()` no return type), likely parser robustness fixture.

### `sources/desktop/qtbase/tests/auto/tools/moc/interface-from-include.h`
- **Purpose:** Interface parsing via plain include.
- **Key symbols:** `#include <testinterface.h>`, `Q_INTERFACES`.
- **Integration/risk/study:** Positive counterpart to framework include case.

### `sources/desktop/qtbase/tests/auto/tools/moc/macro-on-cmdline.h`
- **Purpose:** Tests command-line macro gating of QObject class existence.
- **Key symbols:** `#if FOO` around whole class.
- **Integration/risk/study:** Depends on moc `-D` options; verifies external macro injection path.

### `sources/desktop/qtbase/tests/auto/tools/moc/moc_include.h`
- **Purpose:** Stress `Q_MOC_INCLUDE` forms and forward-declared property types.
- **Key symbols:** `Q_MOC_INCLUDE` with quoted, angle, multiline, and namespace scope uses; `Q_PROPERTY(FwdClassN ...)`.
- **Integration/risk/study:** Critical for deferred-type resolution; include deduplication and parsing of macro arguments are key risks.

### `sources/desktop/qtbase/tests/auto/tools/moc/name_collision.h`
- **Purpose:** Recent (2025) test for symbol/property name collisions.
- **Key symbols:** `Q_PROPERTY(Status Status READ Status WRITE setStatus)`, property named `enum DecorationMode`.
- **Integration/risk/study:** Ambiguous identifier contexts stress parser symbol table; header guard comment typo at end suggests intentional nonfunctional detail.

### `sources/desktop/qtbase/tests/auto/tools/moc/namespace.h`
- **Purpose:** Validate namespace merging behavior and isolation from included namespace file.
- **Key symbols:** repeated `FooNestedNamespace` blocks, `Q_NAMESPACE`, `Q_ENUM_NS`, aliasing/using directives, `__identifier` workaround under `Q_MOC_RUN`.
- **Integration/risk/study:** Subtle merge-vs-no-merge semantics; easy regression area for namespace-scoped metadata.

### `sources/desktop/qtbase/tests/auto/tools/moc/namespace_no_merge.h`
- **Purpose:** Companion namespace fixture with similarly shaped content intended not to merge with `namespace.h`.
- **Key symbols:** `MEnum*` variants mirroring structure.
- **Integration/risk/study:** Detects accidental cross-file namespace aggregation in moc.

### `sources/desktop/qtbase/tests/auto/tools/moc/namespaced-base-class.h`
- **Purpose:** Repro for namespaced base class resolution.
- **Key symbols:** `QTBUG_101141::Base/Derived`, both `Q_OBJECT`.
- **Integration/risk/study:** Ensures superclass `fullyQualifiedName` handling is correct.

### `sources/desktop/qtbase/tests/auto/tools/moc/namespaced-flags.h`
- **Purpose:** Tests namespaced `Q_FLAGS` used in properties and container types.
- **Key symbols:** `Foo::Bar::Flags`, `Q_PROPERTY` with fully-qualified flag types and `QList<...>`.
- **Integration/risk/study:** Historically assertion/compile-failure prone per comments; high-value regression target.

### `sources/desktop/qtbase/tests/auto/tools/moc/no-keywords.h`
- **Purpose:** Validate moc with `QT_NO_KEYWORDS` and remapped `signals/slots/emit`.
- **Key symbols:** manual macro undef/redef, `Q_SIGNALS/Q_SLOTS`, optional module includes.
- **Dependencies/integration:** Optional Qt module libs are conditionally linked in CMake.
- **Risks/study:** Macro pollution/order sensitive; tests parser independence from keyword aliases.

### `sources/desktop/qtbase/tests/auto/tools/moc/non-gadget-parent-class.h`
- **Purpose:** Gadget inheriting from non-gadget base.
- **Key symbols:** `struct Base {}; struct Derived : Base { Q_GADGET };`.
- **Integration/risk/study:** Checks superclass listing doesn’t assume meta-enabled parent.

### `sources/desktop/qtbase/tests/auto/tools/moc/oldstyle-casts.h`
- **Purpose:** Parse old-style pointer cv-qualifier combinations in slot signatures.
- **Key symbols:** `int*`, `const int*`, `volatile int*`, `const int * volatile *`.
- **Integration/risk/study:** Type canonicalization/parser stability for legacy syntax.

### `sources/desktop/qtbase/tests/auto/tools/moc/os9-newlines.h`
- **Purpose:** Fixture for unusual newline style handling (OS-9 historical case).
- **Key symbols:** simple QObject + slot.
- **Integration/risk/study:** Built only on UNIX + specific compilers; paired with `win-newlines.h` for line-ending robustness.

### `sources/desktop/qtbase/tests/auto/tools/moc/parse-boost.h`
- **Purpose:** Heavy include stress-test of moc preprocessor/parser with large Boost surface.
- **Key symbols:** long list of Boost headers.
- **Integration/risk/study:** Performance and compatibility sentinel; failures often environment/include-path related.

### `sources/desktop/qtbase/tests/auto/tools/moc/parse-defines.h`
- **Purpose:** Comprehensive macro-expansion torture test.
- **Key symbols:** token pasting/stringify/variadics/nested macro indirection, command-line injected macros, redefined identifiers, conditional slots/signals.
- **Integration/risk/study:** Core preprocessor correctness fixture; frequent source of regressions when macro engine changes.

### `sources/desktop/qtbase/tests/auto/tools/moc/plugin_metadata.h`
- **Purpose:** Plugin metadata extraction test.
- **Key symbols:** `Q_PLUGIN_METADATA(IID "test.meta.tags")`.
- **Integration/risk/study:** Ensures plugin IID lands in generated metaobject/plugin JSON as expected.

### `sources/desktop/qtbase/tests/auto/tools/moc/pointery_to_incomplete.h`
- **Purpose:** Validate incomplete type pointers/smart pointers in slot args.
- **Key symbols:** `QPointer`, `QSharedPointer`, `QWeakPointer`, raw/const/void pointers.
- **Integration/risk/study:** Type completeness rules can regress when parser tightens template checking.

### `sources/desktop/qtbase/tests/auto/tools/moc/pp-dollar-signs.h`
- **Purpose:** Negative preprocessor tokenization case (`$$`).
- **Key symbols:** invalid-like token stream outside class context.
- **Integration/risk/study:** Should not crash parser; diagnostic behavior likely under test.

### `sources/desktop/qtbase/tests/auto/tools/moc/pure-virtual-signals.h`
- **Purpose:** Test pure virtual signals and overridden signals in subclass.
- **Key symbols:** `virtual void mySignal() = 0;`, override in derived.
- **Integration/risk/study:** Confirms metaobject generation doesn’t treat pure virtual signals as unsupported.

### `sources/desktop/qtbase/tests/auto/tools/moc/qflags64object.h`
- **Purpose:** 64-bit enum/flag support and numeric literal parsing.
- **Key symbols:** `enum ... : qint64/quint64`, `Q_INT64_C`, digit separators, `Q_DECLARE_FLAGS`, `Q_FLAG`.
- **Integration/risk/study:** Important for large underlying types and signed/unsigned boundary values.

### `sources/desktop/qtbase/tests/auto/tools/moc/qinvokable.h`
- **Purpose:** `Q_INVOKABLE` placement before return type and with `inline/virtual`.
- **Key symbols:** `Q_INVOKABLE const char *foo()`, `Q_INVOKABLE inline/virtual`.
- **Integration/risk/study:** Grammar around specifier order.

### `sources/desktop/qtbase/tests/auto/tools/moc/qmlmacro.h`
- **Purpose:** Ensure QML-related class info emitted correctly from QObject-derived struct.
- **Key symbols:** `Q_CLASSINFO("QML.Element", "auto")`, signal with `QByteArray`.
- **Integration/risk/study:** Confirms moc preserves QML metadata tags.

### `sources/desktop/qtbase/tests/auto/tools/moc/qprivateslots.h`
- **Purpose:** Test `Q_PRIVATE_SLOT` expansion plus private invokable.
- **Key symbols:** private helper object `d`, `Q_PRIVATE_SLOT(d, void _q_privateslot())`.
- **Integration/risk/study:** Verifies generated metadata for private indirection pattern.

### `sources/desktop/qtbase/tests/auto/tools/moc/qtbug-35657-gadget.h`
- **Purpose:** Bug-regression gadget enum in namespace.
- **Key symbols:** `QTBUG_35657::A`, `Q_GADGET`, `Q_ENUM(SomeEnum)`.
- **Integration/risk/study:** Used by related-metaobject cross-reference fixture.

### `sources/desktop/qtbase/tests/auto/tools/moc/related-metaobjects-in-gadget.h`
- **Purpose:** Property type referencing enum from namespaced gadget.
- **Key symbols:** `Q_PROPERTY(A::SomeEnum ...)`.
- **Dependencies/integration:** Includes `qtbug-35657-gadget.h`.
- **Risks/study:** Related metaobject link resolution across gadget/object boundary.

### `sources/desktop/qtbase/tests/auto/tools/moc/related-metaobjects-in-namespaces.h`
- **Purpose:** Similar cross-type property test but with QObject enum provider.
- **Key symbols:** `QTBUG_2151::A::SomeEnum`, property in `B`.
- **Integration/risk/study:** Namespace-qualified enum lookup in property metadata.

### `sources/desktop/qtbase/tests/auto/tools/moc/related-metaobjects-name-conflict.h`
- **Purpose:** Macro-generated large matrix to test related-metaobject name conflicts across namespaces.
- **Key symbols:** `DECLARE_GADGET_AND_OBJECT_CLASSES`, `DECLARE_DEPENDING_CLASSES`, repeated `Gadget/Object` in `NS1/NS2` and nested scopes.
- **Integration/risk/study:** High collision pressure on symbol resolution; typoed identifiers in property names are intentional noise.

### `sources/desktop/qtbase/tests/auto/tools/moc/signal-with-default-arg.h`
- **Purpose:** Signal default-argument handling.
- **Key symbols:** `void signalWithDefaultArg(int i = 12);`.
- **Integration/risk/study:** Moc should generate canonical + cloned signature entries (as reflected in baseline JSON).

### `sources/desktop/qtbase/tests/auto/tools/moc/single-quote-digit-separator-n3781.h`
- **Purpose:** C++14 digit separator parsing in enum values.
- **Key symbols:** `1'234'567` under `Q_MOC_RUN`.
- **Integration/risk/study:** Lexer must not treat `'` as char-literal start here.

### `sources/desktop/qtbase/tests/auto/tools/moc/single_function_keyword.h`
- **Purpose:** Placement variations of single-function Qt keywords.
- **Key symbols:** `Q_SIGNAL/Q_SLOT` before/after `inline`.
- **Integration/risk/study:** Function-declaration grammar tolerance and consistent metadata capture.

### `sources/desktop/qtbase/tests/auto/tools/moc/slots-with-void-template.h`
- **Purpose:** Template argument `void` in slot/signal signatures and return type.
- **Key symbols:** `TestTemplate<void>`.
- **Integration/risk/study:** Historically fragile parse point where `void` can be misread as empty arg list marker.

### `sources/desktop/qtbase/tests/auto/tools/moc/task192552.h`
- **Purpose:** Regression for parsing `<::` in template args.
- **Key symbols:** `QList<::QObject*>` under `Q_MOC_RUN`.
- **Integration/risk/study:** Token splitter must reinterpret malformed-but-common user typo safely.

### `sources/desktop/qtbase/tests/auto/tools/moc/task234909.h`
- **Purpose:** Regression for parser recovery through odd comment blocks and namespaces.
- **Key symbols:** comment with stray braces, two classes in different nested namespaces.
- **Integration/risk/study:** Ensures class detection survives malformed/comment-heavy regions.

### `sources/desktop/qtbase/tests/auto/tools/moc/task240368.h`
- **Purpose:** Regression for `unsigned` token handling in parameter types and typedefs.
- **Key symbols:** raw `unsigned`, pointers/refs, typedefs `unsigned1`, `unsignedQImage`.
- **Integration/risk/study:** Distinguishes keyword `unsigned` from identifiers beginning with “unsigned”.

### `sources/desktop/qtbase/tests/auto/tools/moc/task87883.h`
- **Purpose:** Regression for multiline comment containing unmatched quote after include.
- **Key symbols:** problematic comment text before class declaration.
- **Integration/risk/study:** Lexer should not consume remainder of file due to quote confusion.

### `sources/desktop/qtbase/tests/auto/tools/moc/tech-preview.h`
- **Purpose:** Verify `QT_TECH_PREVIEW_API` annotation tolerance across class/members/signals/slots/enums.
- **Key symbols:** widespread placement of `QT_TECH_PREVIEW_API`, `Q_INVOKABLE`, `Q_PROPERTY`.
- **Integration/risk/study:** API macro in unusual positions can break parser if attribute-like tokens are mishandled.

### `sources/desktop/qtbase/tests/auto/tools/moc/template-gtgt.h`
- **Purpose:** Legacy parser test for nested template `>>` ambiguity and shift operator context.
- **Key symbols:** `QList<TYPE, QList<COUNT>>`, `QList< (4 >> 2) >>`, `Widget : QWidget` with `Q_OBJECT`.
- **Integration/risk/study:** Tokenization between template-close and shift operator is classic grammar edge case.

### `sources/desktop/qtbase/tests/auto/tools/moc/trigraphs.h`
- **Purpose:** Ensure token normalization does not rewrite spaced template tokens (`> >`, `< ::`) incorrectly.
- **Key symbols:** signals using `QList<QList<int> >`, `QList< ::AAA::BaseA*>`.
- **Integration/risk/study:** Prevents over-eager lexer transformations that alter valid type syntax.

