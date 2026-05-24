# Research: sources/graphics/mesa/src/compiler/glsl/glcpp/tests/035-define-func-self-compose-non-func-multi-token-argument.c.expected

Source group: `group-020850-db428d61bd44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/000-content-with-spaces.c`
Purpose: whitespace normalization baseline input.  
Symbols/config: plain tokens with irregular spaces/tabs.  
Dependencies/integration: consumed by `glcpp_test.py` as lexer smoke test.  
Risks/study notes: catches token-separation regressions early.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/000-content-with-spaces.c.expected`
Purpose: golden output for whitespace collapsing.  
Symbols/config: expects single-space token separation.  
Dependencies/integration: diff target for test harness.  
Risks/study notes: verifies comments/whitespace pipeline preserves token boundaries.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/001-define.c`
Purpose: simplest object-like macro expansion.  
Symbols/config: `#define foo 1`, then `foo`.  
Dependencies/integration: macro table insert + lookup path.  
Risks/study notes: canonical first expansion case.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/001-define.c.expected`
Purpose: golden showing `foo -> 1`.  
Symbols/config: directive line removed, expansion emitted.  
Dependencies/integration: validates no residual directive text.  
Risks/study notes: baseline for all later define-chain tests.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/002-define-chain.c`
Purpose: forward chain object macro expansion.  
Symbols/config: `bar -> foo -> 1`.  
Dependencies/integration: recursive replacement engine.  
Risks/study notes: confirms multi-step expansion termination.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/002-define-chain.c.expected`
Purpose: golden for chain collapsing to `1`.  
Symbols/config: extra blank lines from removed directives.  
Dependencies/integration: used in unified diff.  
Risks/study notes: line accounting still matters.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/003-define-chain-reverse.c`
Purpose: reverse-order chain definition correctness.  
Symbols/config: `bar` defined before `foo`.  
Dependencies/integration: lookup at expansion-time, not definition-time.  
Risks/study notes: catches incorrect eager binding.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/003-define-chain-reverse.c.expected`
Purpose: expected output still `1`.  
Symbols/config: verifies late resolution semantics.  
Dependencies/integration: macro environment mutability test.  
Risks/study notes: protects against premature expansion caching.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/004-define-recursive.c`
Purpose: direct recursive object macros.  
Symbols/config: `foo->bar->baz->foo`.  
Dependencies/integration: recursion guard/disabled-macro set.  
Risks/study notes: must avoid infinite loop and keep identifiers.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/004-define-recursive.c.expected`
Purpose: unexpanded `foo/bar/baz` outputs.  
Symbols/config: recursion stops after one safe pass.  
Dependencies/integration: compares recursion handling deterministically.  
Risks/study notes: subtle spec conformance area.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/005-define-composite-chain.c`
Purpose: chain with multi-token replacement list.  
Symbols/config: `bar -> a foo`, `foo -> 1`.  
Dependencies/integration: token-list substitution + nested macro expand.  
Risks/study notes: ordering and spacing correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/005-define-composite-chain.c.expected`
Purpose: expected `a 1`.  
Symbols/config: ensures partial list expansion.  
Dependencies/integration: validates token stream preservation.  
Risks/study notes: accidental concatenation risk.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/006-define-composite-chain-reverse.c`
Purpose: reverse-order composite chain.  
Symbols/config: `bar` defined before `foo`.  
Dependencies/integration: delayed resolution in replacement lists.  
Risks/study notes: same semantics as C preprocessor behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/006-define-composite-chain-reverse.c.expected`
Purpose: expected `a 1` despite reverse define order.  
Symbols/config: checks expansion-time binding.  
Dependencies/integration: golden for regression checks.  
Risks/study notes: prevents incorrect definition snapshotting.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/007-define-composite-recursive.c`
Purpose: recursive multi-token macro graph.  
Symbols/config: `foo/bar/baz` each prepend token and recurse.  
Dependencies/integration: recursion guard plus partial expansion.  
Risks/study notes: verifies cycle handling with retained tail symbol.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/007-define-composite-recursive.c.expected`
Purpose: expected rotated expansions ending in original symbol.  
Symbols/config: `a b c foo`, etc.  
Dependencies/integration: demonstrates deterministic one-pass-per-macro disable logic.  
Risks/study notes: easy to break with expansion-order changes.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/008-define-empty.c`
Purpose: empty object-like macro replacement.  
Symbols/config: `#define foo` no body.  
Dependencies/integration: macro table handles empty token list.  
Risks/study notes: whitespace/newline output behavior checked.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/008-define-empty.c.expected`
Purpose: golden for empty expansion.  
Symbols/config: mostly blank output, preserving line structure.  
Dependencies/integration: ensures empty replacements do not inject garbage.  
Risks/study notes: important for conditional code elision patterns.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/009-undef.c`
Purpose: object macro undefining.  
Symbols/config: define, expand, `#undef`, then identifier literal.  
Dependencies/integration: symbol table deletion path.  
Risks/study notes: confirms post-undef no expansion occurs.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/009-undef.c.expected`
Purpose: expected first `foo` expands, second stays `foo`.  
Symbols/config: validates state transition across directives.  
Dependencies/integration: catches stale-cache macro bugs.  
Risks/study notes: key for incremental preprocessing correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/010-undef-re-define.c`
Purpose: undef then redefine behavior.  
Symbols/config: `foo=1`, undef, literal `foo`, redefine `foo=2`.  
Dependencies/integration: symbol lifecycle correctness.  
Risks/study notes: ensures clean replacement, no ghost values.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/010-undef-re-define.c.expected`
Purpose: expected sequence `1`, `foo`, `2`.  
Symbols/config: line-preserving output between directive blocks.  
Dependencies/integration: verifies repeated symbol churn.  
Risks/study notes: common in headers; high practical relevance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/011-define-func-empty.c`
Purpose: empty function-like macro expansion.  
Symbols/config: `#define foo()` then `foo()`.  
Dependencies/integration: function macro parser with zero args.  
Risks/study notes: call-site recognition strictness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/011-define-func-empty.c.expected`
Purpose: golden empty output from function-like call.  
Symbols/config: blank result but line preserved.  
Dependencies/integration: validates function invocation path.  
Risks/study notes: avoids stray parens leakage.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/012-define-func-no-args.c`
Purpose: function macro with replacement text.  
Symbols/config: `foo() -> bar`.  
Dependencies/integration: arg-count enforcement with zero args.  
Risks/study notes: distinguishes object vs function macro.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/012-define-func-no-args.c.expected`
Purpose: expected expansion to `bar`.  
Symbols/config: macro call consumed entirely.  
Dependencies/integration: baseline for later arg substitution tests.  
Risks/study notes: whitespace around call should not matter.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/013-define-func-1-arg-unused.c`
Purpose: single-arg macro with unused parameter.  
Symbols/config: `foo(x)->1`, call with `bar`.  
Dependencies/integration: parser must accept arg even if unused.  
Risks/study notes: ensures no accidental parameter side-effects.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/013-define-func-1-arg-unused.c.expected`
Purpose: expected `1`.  
Symbols/config: argument ignored correctly.  
Dependencies/integration: invocation semantics validated.  
Risks/study notes: regression guard for arg list parser.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/014-define-func-2-arg-unused.c`
Purpose: two-arg macro, both unused.  
Symbols/config: `foo(x,y)->1`.  
Dependencies/integration: correct comma parsing and arity check.  
Risks/study notes: confirms multi-arg parsing even without substitution.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/014-define-func-2-arg-unused.c.expected`
Purpose: expected constant `1`.  
Symbols/config: both actuals discarded.  
Dependencies/integration: arity-only validation case.  
Risks/study notes: supports later incorrect-arg-count tests.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/015-define-object-with-parens.c`
Purpose: object macros whose body starts with `()`.  
Symbols/config: `foo -> ()1`, `bar -> ()2`; invoked as `foo()`/`bar()`.  
Dependencies/integration: object macro expansion followed by literal `()` text.  
Risks/study notes: ensures function-like matching only at definition form.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/015-define-object-with-parens.c.expected`
Purpose: expected `()1()` and `()2()`.  
Symbols/config: confirms no mistaken function invocation.  
Dependencies/integration: lexer/token-boundary correctness.  
Risks/study notes: common ambiguity edge case.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/016-define-func-1-arg.c`
Purpose: normal one-arg substitution.  
Symbols/config: `foo(x)->((x)+1)`.  
Dependencies/integration: parameter replacement in nested parens.  
Risks/study notes: preserves argument tokens exactly.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/016-define-func-1-arg.c.expected`
Purpose: expected `((bar)+1)`.  
Symbols/config: direct textual substitution.  
Dependencies/integration: no extra macro layers involved.  
Risks/study notes: baseline for expression macro correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/017-define-func-2-args.c`
Purpose: normal two-arg substitution.  
Symbols/config: `foo(x,y)->((x)*(y))`.  
Dependencies/integration: positional arg substitution.  
Risks/study notes: comma parsing and parenthesis balancing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/017-define-func-2-args.c.expected`
Purpose: expected `((bar)*(baz))`.  
Symbols/config: both args substituted once.  
Dependencies/integration: classic functional macro baseline.  
Risks/study notes: future token-paste changes should not affect.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/018-define-func-macro-as-parameter.c`
Purpose: parameter shadowing object macro name.  
Symbols/config: global `x=0`, macro `foo(x)=x`, call `foo(1)`.  
Dependencies/integration: parameter identifiers mask macros during substitution.  
Risks/study notes: avoids unintended capture.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/018-define-func-macro-as-parameter.c.expected`
Purpose: expected `1`, not `0`.  
Symbols/config: demonstrates local parameter precedence.  
Dependencies/integration: expansion context stack correctness.  
Risks/study notes: subtle scoping rule.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/019-define-func-1-arg-multi.c`
Purpose: multi-token argument capture.  
Symbols/config: `foo(x)->(x)` with phrase argument.  
Dependencies/integration: arg parser spans spaces until matching `)`.  
Risks/study notes: tests raw token list preservation.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/019-define-func-1-arg-multi.c.expected`
Purpose: expected full phrase inside parens.  
Symbols/config: no token loss/reordering.  
Dependencies/integration: confirms lexer+parser cooperation.  
Risks/study notes: prevents truncation at first token.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/020-define-func-2-arg-multi.c`
Purpose: multi-token args split by top-level comma.  
Symbols/config: replacement includes fixed middle text.  
Dependencies/integration: argument separator at depth 0 only.  
Risks/study notes: foundational for nested comma tests.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/020-define-func-2-arg-multi.c.expected`
Purpose: expected assembled sentence-like output.  
Symbols/config: first arg=`one fish`, second arg=`blue fish`.  
Dependencies/integration: validates top-level comma splitting.  
Risks/study notes: ensures inner punctuation untouched.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/021-define-func-compose.c`
Purpose: composed function-like macros.  
Symbols/config: `foo(bar(3))` with `foo`,`bar` definitions.  
Dependencies/integration: nested expansion scheduling.  
Risks/study notes: re-expansion ordering correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/021-define-func-compose.c.expected`
Purpose: expected deeply parenthesized result.  
Symbols/config: `bar` expands before final `foo` wrap.  
Dependencies/integration: confirms recursive invocation flow.  
Risks/study notes: easy place for double-expansion bugs.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/022-define-func-arg-with-parens.c`
Purpose: argument containing internal parentheses.  
Symbols/config: macro `foo(x)->(x)`; arg includes `(including parens)`.  
Dependencies/integration: parenthesis-depth tracking in arg parser.  
Risks/study notes: ensures commas/paren matching at nested depth.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/022-define-func-arg-with-parens.c.expected`
Purpose: expected verbatim argument retention.  
Symbols/config: nested parens preserved.  
Dependencies/integration: confirms robust depth accounting.  
Risks/study notes: critical for function-call-like args.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/023-define-extra-whitespace.c`
Purpose: permissive directive/call whitespace parsing.  
Symbols/config: varied spaces/tabs around `#`, names, params, calls.  
Dependencies/integration: tokenizer normalization and directive parser flexibility.  
Risks/study notes: GLSL/C compatibility around whitespace quirks.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/023-define-extra-whitespace.c.expected`
Purpose: expected successful expansions despite odd spacing.  
Symbols/config: outputs `1`, `2`, `3 4`, `5 6 7`.  
Dependencies/integration: verifies parser ignores non-semantic spacing.  
Risks/study notes: protects portability across style variants.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/024-define-chain-to-self-recursion.c`
Purpose: chain ending in self-recursive macro.  
Symbols/config: `foo->foo`, `bar->foo`.  
Dependencies/integration: recursion disable prevents infinite `foo`.  
Risks/study notes: transitive self-reference handling.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/024-define-chain-to-self-recursion.c.expected`
Purpose: expected `foo`.  
Symbols/config: `bar` expands once then halts at recursive token.  
Dependencies/integration: checks disable-list carries through chain.  
Risks/study notes: subtle if expansion stack mishandled.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/025-func-macro-as-non-macro.c`
Purpose: function macro name used without `(`.  
Symbols/config: `#define foo(bar) bar`; source `foo bar`.  
Dependencies/integration: function-like macro should not expand as object-like.  
Risks/study notes: syntax discrimination correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/025-func-macro-as-non-macro.c.expected`
Purpose: expected unchanged `foo bar`.  
Symbols/config: validates invocation requirement.  
Dependencies/integration: prevents over-eager expansion.  
Risks/study notes: common parser mistake guard.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/026-define-func-extra-newlines.c`
Purpose: macro call split across newlines.  
Symbols/config: `foo(a)->bar`; call tokens on separate lines.  
Dependencies/integration: line-spanning invocation recognition.  
Risks/study notes: newline handling in tokenizer/preprocessor pipeline.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/026-define-func-extra-newlines.c.expected`
Purpose: expected `bar`.  
Symbols/config: newline-separated call still valid.  
Dependencies/integration: confirms continuation across normal line breaks.  
Risks/study notes: line-count sensitive for diagnostics.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/027-define-chain-obj-to-func.c`
Purpose: object macro expands to function macro invocation.  
Symbols/config: `foo -> failure()` and `failure()->success`.  
Dependencies/integration: re-scan expanded text for callable macro.  
Risks/study notes: tests second-phase invocation from object result.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/027-define-chain-obj-to-func.c.expected`
Purpose: expected `success`.  
Symbols/config: confirms invocation created by expansion is honored.  
Dependencies/integration: macro rescan correctness.  
Risks/study notes: prevents single-pass-only bug.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/028-define-chain-obj-to-non-func.c`
Purpose: object macro to function macro name (not called).  
Symbols/config: `foo -> success`, where `success()` exists.  
Dependencies/integration: name alone should remain identifier.  
Risks/study notes: avoid accidental zero-arg invocation.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/028-define-chain-obj-to-non-func.c.expected`
Purpose: expected `success`.  
Symbols/config: no `()` means no function-like expansion.  
Dependencies/integration: invocation strictness validated.  
Risks/study notes: disambiguates lexical adjacency rules.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/029-define-chain-obj-to-func-with-args.c`
Purpose: object macro expands to function-like call with arg.  
Symbols/config: `foo -> bar(success)`, `bar(x)->x`.  
Dependencies/integration: expansion then immediate argument substitution.  
Risks/study notes: tests generated-call parsing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/029-define-chain-obj-to-func-with-args.c.expected`
Purpose: expected `success`.  
Symbols/config: complete chain resolves.  
Dependencies/integration: verifies composed expansion path.  
Risks/study notes: guards against missed rescan.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/030-define-chain-obj-to-func-compose.c`
Purpose: nested generated function calls from object macro.  
Symbols/config: `foo -> bar(baz(success))`.  
Dependencies/integration: nested invocation expansion across two function macros.  
Risks/study notes: stress recursive expansion ordering.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/030-define-chain-obj-to-func-compose.c.expected`
Purpose: expected `success`.  
Symbols/config: both wrappers removed correctly.  
Dependencies/integration: validates deep rescan mechanics.  
Risks/study notes: prevents partial expansion residue.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/031-define-chain-func-to-func-compose.c`
Purpose: function-like macro returning nested function calls.  
Symbols/config: `foo()->bar(baz(success))`.  
Dependencies/integration: function call expands to more calls.  
Risks/study notes: similar to 030 but starts function-like.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/031-define-chain-func-to-func-compose.c.expected`
Purpose: expected `success`.  
Symbols/config: full composed invocation reduction.  
Dependencies/integration: confirms repeated expansion loops.  
Risks/study notes: stack-depth safety relevant.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/032-define-func-self-recurse.c`
Purpose: self-recursive function macro.  
Symbols/config: `foo(a)->foo(2*(a))`, call `foo(3)`.  
Dependencies/integration: active-macro suppression during own expansion.  
Risks/study notes: should expand one layer then stop.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/032-define-func-self-recurse.c.expected`
Purpose: expected `foo(2*(3))`.  
Symbols/config: one-step rewrite only.  
Dependencies/integration: recursion guard behavior snapshot.  
Risks/study notes: infinite recursion prevention critical.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/033-define-func-self-compose.c`
Purpose: nested self-recursive macro invocations.  
Symbols/config: `foo(foo(3))`.  
Dependencies/integration: suppression scope per invocation context.  
Risks/study notes: demonstrates partial inner expansion with guard.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/033-define-func-self-compose.c.expected`
Purpose: expected `foo(2*(foo(2*(3))))`.  
Symbols/config: outer and inner each expand once appropriately.  
Dependencies/integration: validates disable/reenable semantics.  
Risks/study notes: high-complexity recursion edge.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/034-define-func-self-compose-non-func.c`
Purpose: self name passed as plain token argument.  
Symbols/config: `foo(bar)->bar`; call `foo(foo)`.  
Dependencies/integration: argument substitution without forced invocation.  
Risks/study notes: ensures token identity preserved.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/034-define-func-self-compose-non-func.c.expected`
Purpose: expected literal `foo`.  
Symbols/config: no recursive call triggered.  
Dependencies/integration: confirms non-call token handling.  
Risks/study notes: prevents accidental self-expansion from argument text.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/035-define-func-self-compose-non-func-multi-token-argument.c`
Purpose: multi-token argument containing macro name.  
Symbols/config: `foo(bar)->bar`; arg `1+foo`.  
Dependencies/integration: substitution and then controlled rescanning.  
Risks/study notes: macro within arg remains as plain token here.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/035-define-func-self-compose-non-func-multi-token-argument.c.expected`
Purpose: expected `1+foo`.  
Symbols/config: expression preserved.  
Dependencies/integration: no stray invocation introduced.  
Risks/study notes: protects from overexpansion.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/036-define-func-non-macro-multi-token-argument.c`
Purpose: object macro inside function argument.  
Symbols/config: `bar->success`, `foo(x)->x`, call `foo(more bar)`.  
Dependencies/integration: arguments macro-expanded before substitution result finalization.  
Risks/study notes: validates standard argument prescan behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/036-define-func-non-macro-multi-token-argument.c.expected`
Purpose: expected `more success`.  
Symbols/config: inner object macro expanded inside argument tokens.  
Dependencies/integration: confirms prescan of args.  
Risks/study notes: important for nested macro semantics.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/037-finalize-unexpanded-macro.c`
Purpose: macro left unexpanded due recursion guard, then finalized.  
Symbols/config: `expand(x)->expand(x once)`, wrapped through `foo(x)->x`.  
Dependencies/integration: post-expansion token finalization stage.  
Risks/study notes: ensures one-step recursive growth output.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/037-finalize-unexpanded-macro.c.expected`
Purpose: expected `expand(just once)`.  
Symbols/config: not infinitely expanded.  
Dependencies/integration: demonstrates graceful unresolved macro output.  
Risks/study notes: recursion safety with meaningful result.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/038-func-arg-with-commas.c`
Purpose: commas inside nested parentheses as single argument.  
Symbols/config: `foo(x)->success`; arg contains `(with,embedded , commas)`.  
Dependencies/integration: top-level comma split must ignore nested commas.  
Risks/study notes: core argument parser robustness case.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/038-func-arg-with-commas.c.expected`
Purpose: expected `success`.  
Symbols/config: proves single-arg parse succeeded.  
Dependencies/integration: avoids false arity errors.  
Risks/study notes: prerequisite for advanced wrapper tests.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/039-func-arg-obj-macro-with-comma.c`
Purpose: complex comma-in-macro-argument behavior and diagnostics.  
Symbols/config: `bar` expands to `two,words`; wrappers show success/failure variants.  
Dependencies/integration: argument prescan + comma sensitivity + error reporting.  
Risks/study notes: key spec edge with macro expansion changing arity.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/039-func-arg-obj-macro-with-comma.c.expected`
Purpose: golden includes one arity error and several successful forms.  
Symbols/config: shows parenthesization fixes (`foo((a))`, `bar_parens`).  
Dependencies/integration: validates diagnostic location/message stability.  
Risks/study notes: high regression value for comma handling logic.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/040-token-pasting.c`
Purpose: basic `##` operator behavior.  
Symbols/config: `paste(a,b) a ## b`.  
Dependencies/integration: token concatenation and re-lexing.  
Risks/study notes: baseline for later invalid/empty paste cases.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/040-token-pasting.c.expected`
Purpose: expected `onetoken`.  
Symbols/config: adjacent identifier tokens merged.  
Dependencies/integration: confirms valid preprocessor token creation.  
Risks/study notes: concatenation must avoid added spaces.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/041-if-0.c`
Purpose: dead conditional branch elimination.  
Symbols/config: `#if 0` block skipped.  
Dependencies/integration: conditional state machine.  
Risks/study notes: skipped text must not be tokenized semantically.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/041-if-0.c.expected`
Purpose: only `success_1` and `success_2` remain.  
Symbols/config: blank lines preserved.  
Dependencies/integration: line mapping consistency.  
Risks/study notes: affects diagnostics downstream.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/042-if-1.c`
Purpose: true conditional inclusion.  
Symbols/config: `#if 1` branch kept.  
Dependencies/integration: expression evaluator basic truthiness.  
Risks/study notes: complements 041.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/042-if-1.c.expected`
Purpose: all success lines emitted in order.  
Symbols/config: confirms proper branch execution.  
Dependencies/integration: directive stripping behavior.  
Risks/study notes: baseline for if/else/elif families.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/043-if-0-else.c`
Purpose: false `if` with `else` fallback.  
Symbols/config: `#if 0 ... #else ...`.  
Dependencies/integration: branch toggle logic.  
Risks/study notes: ensures else activation in false path.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/043-if-0-else.c.expected`
Purpose: expected fallback `success_2` included.  
Symbols/config: failure text skipped.  
Dependencies/integration: conditional bookkeeping sanity.  
Risks/study notes: else state boundary correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/044-if-1-else.c`
Purpose: true `if` suppresses else block.  
Symbols/config: `#if 1` then `#else`.  
Dependencies/integration: only first active branch allowed.  
Risks/study notes: no fall-through to else.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/044-if-1-else.c.expected`
Purpose: expected `success_2` only from if body.  
Symbols/config: else removed.  
Dependencies/integration: state machine confirms closure at `#endif`.  
Risks/study notes: high-frequency control-flow path.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/045-if-0-elif.c`
Purpose: multiple `#elif` selection after false `if`.  
Symbols/config: first true `#elif 1` should win.  
Dependencies/integration: cascading conditional evaluation.  
Risks/study notes: later `elif` must be skipped once matched.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/045-if-0-elif.c.expected`
Purpose: only `success_3` chosen among `elif` chain.  
Symbols/config: demonstrates single-branch activation.  
Dependencies/integration: tested with preserved blank lines.  
Risks/study notes: easy off-by-one branch bug area.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/046-if-1-elsif.c`
Purpose: `#if` true, all following `elif`s ignored.  
Symbols/config: typo-like filename (`elsif`) but actual directives are `elif`.  
Dependencies/integration: branch-lock behavior.  
Risks/study notes: prevents reevaluation after taken branch.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/046-if-1-elsif.c.expected`
Purpose: only `success_2` from first branch.  
Symbols/config: all elif bodies blanked.  
Dependencies/integration: confirms strict first-true semantics.  
Risks/study notes: critical for deterministic preprocessing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/047-if-elif-else.c`
Purpose: fallthrough to `else` when all conditions false.  
Symbols/config: `if 0`, multiple `elif 0`, then `else`.  
Dependencies/integration: terminal else handling.  
Risks/study notes: branch-exhaustion logic.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/047-if-elif-else.c.expected`
Purpose: expected `success_2` from else branch.  
Symbols/config: earlier failures all skipped.  
Dependencies/integration: conditional chain completeness.  
Risks/study notes: guards missing-else activation bug.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/048-if-nested.c`
Purpose: nested conditionals inside skipped block.  
Symbols/config: outer `#if 0` contains inner `#if/#else/#endif`.  
Dependencies/integration: nesting counter in skipped mode.  
Risks/study notes: parser must still match directives while skipping.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/048-if-nested.c.expected`
Purpose: only outer non-skipped lines survive.  
Symbols/config: many blank lines from skipped nested block.  
Dependencies/integration: validates directive scanning in disabled regions.  
Risks/study notes: prevents desynchronization and false errors.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/049-if-expression-precedence.c`
Purpose: operator precedence in `#if` arithmetic.  
Symbols/config: `1 + 2*3 + -(25%17-+1)` expression.  
Dependencies/integration: preprocessor expression parser/evaluator.  
Risks/study notes: precedence/associativity correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/049-if-expression-precedence.c.expected`
Purpose: expression evaluates true for failure branch? expected shows `success`, so condition false.  
Symbols/config: confirms evaluator matches intended precedence.  
Dependencies/integration: route to `#else`.  
Risks/study notes: catches parser grammar regressions.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/050-if-defined.c`
Purpose: `defined` operator behavior with define/undef transitions.  
Symbols/config: `#if defined foo` before/after `#define`/`#undef`.  
Dependencies/integration: symbol-existence checks in expressions.  
Risks/study notes: object-like empty macro still counts defined.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/050-if-defined.c.expected`
Purpose: expected success lines 1/2/3 in proper phases.  
Symbols/config: confirms accurate defined-state tracking.  
Dependencies/integration: used widely in shader feature guards.  
Risks/study notes: critical correctness path.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/051-if-relational.c`
Purpose: relational/equality operators in `#if`.  
Symbols/config: `<, >=, <=, ==, >, !=` with arithmetic.  
Dependencies/integration: integer evaluator semantics.  
Risks/study notes: checks signed comparison behaviors.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/051-if-relational.c.expected`
Purpose: expected success for true branches/elses accordingly.  
Symbols/config: validates each operator result.  
Dependencies/integration: diff serves as arithmetic truth table.  
Risks/study notes: regression guard for evaluator backend.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/052-if-bitwise.c`
Purpose: bitwise ops in preprocessor expressions.  
Symbols/config: `| ^ ~ &`, hex/octal/decimal constants.  
Dependencies/integration: integer width and two’s complement assumptions.  
Risks/study notes: constant parsing and overflow behavior sensitivity.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/052-if-bitwise.c.expected`
Purpose: all success markers expected.  
Symbols/config: validates known results including `~0xdeadbeef`.  
Dependencies/integration: tests signed/unsigned normalization decisions.  
Risks/study notes: platform-int size consistency concern.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/053-if-divide-and-shift.c`
Purpose: division and shift operators in `#if`.  
Symbols/config: `/`, `<<`, `>>` expressions.  
Dependencies/integration: integer truncation and shift semantics.  
Risks/study notes: division must truncate toward zero.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/053-if-divide-and-shift.c.expected`
Purpose: all conditions resolve to success paths as encoded.  
Symbols/config: expected numeric identities hold.  
Dependencies/integration: evaluator arithmetic completeness.  
Risks/study notes: right-shift sign behavior may matter elsewhere.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/054-if-with-macros.c`
Purpose: macro-expanded operands in conditional arithmetic.  
Symbols/config: defines `one/two/three/five`; relational checks.  
Dependencies/integration: macro expansion before expression evaluation.  
Risks/study notes: combines symbol table and evaluator paths.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/054-if-with-macros.c.expected`
Purpose: all success branches expected.  
Symbols/config: verifies macro values resolved correctly.  
Dependencies/integration: broad integration scenario.  
Risks/study notes: catches precedence after expansion.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/055-define-chain-obj-to-func-parens-in-text.c`
Purpose: object macro to function macro name with call text nearby.  
Symbols/config: `foo -> failure`, then source `foo()`.  
Dependencies/integration: expansion plus immediate trailing paren forms invocation.  
Risks/study notes: token adjacency across expansion boundary.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/055-define-chain-obj-to-func-parens-in-text.c.expected`
Purpose: expected `success`.  
Symbols/config: confirms post-expansion function invocation.  
Dependencies/integration: rescanning across original text/macro output boundary.  
Risks/study notes: subtle lexer join case.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/056-macro-argument-with-comma.c`
Purpose: object macro with commas passed through alias to function macro.  
Symbols/config: `bar -> with,embedded,commas`; `foo->function`; `function(x)->success`.  
Dependencies/integration: macro indirection and arg parsing after expansion.  
Risks/study notes: should remain one argument in this composition.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/056-macro-argument-with-comma.c.expected`
Purpose: expected `success`.  
Symbols/config: confirms no arity explosion here.  
Dependencies/integration: contrast with failing case in test 039.  
Risks/study notes: ordering/prescan rules are key.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/057-empty-arguments.c`
Purpose: empty actual arguments acceptance.  
Symbols/config: `zero()`, `one(x)` called as `one()`, `two(x,y)` called `two(,)`.  
Dependencies/integration: argument parser permits empty tokens.  
Risks/study notes: arity rules differ from C compilers in edge cases.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/057-empty-arguments.c.expected`
Purpose: all calls expand to `success`.  
Symbols/config: empty args treated as empty token lists.  
Dependencies/integration: validates permissive GLSL behavior.  
Risks/study notes: can mask user mistakes; still spec-relevant.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/058-token-pasting-empty-arguments.c`
Purpose: `##` with empty operands.  
Symbols/config: `paste(x,y)` called with missing sides.  
Dependencies/integration: concatenation with empty token list semantics.  
Risks/study notes: must avoid invalid-token errors for valid empties.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/058-token-pasting-empty-arguments.c.expected`
Purpose: expected `ab`, `a`, `b`, and empty line.  
Symbols/config: confirms empty operand dropped.  
Dependencies/integration: token paste engine edge handling.  
Risks/study notes: useful for variadic-like macro patterns.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/059-token-pasting-integer.c`
Purpose: paste producing numeric/identifier tokens.  
Symbols/config: `paste(1,000)`, `paste(identifier,2)`.  
Dependencies/integration: re-lex pasted token class correctly.  
Risks/study notes: leading zeros and identifier suffix behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/059-token-pasting-integer.c.expected`
Purpose: expected `12`, `1000`, `identifier2`.  
Symbols/config: confirms lexical normalization after paste.  
Dependencies/integration: token-type correctness.  
Risks/study notes: prevents malformed-number parsing issues.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/060-left-paren-in-macro-right-paren-in-text.c`
Purpose: macro emits left parenthesis completed by source text.  
Symbols/config: `foo -> double(` and trailing `5)`.  
Dependencies/integration: cross-token assembly across expansion and original stream.  
Risks/study notes: parser robustness with split invocation.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/060-left-paren-in-macro-right-paren-in-text.c.expected`
Purpose: expected `5*2`.  
Symbols/config: `double(a)` successfully invoked via stitched tokens.  
Dependencies/integration: validates token-stream continuity model.  
Risks/study notes: could break with strict line-based parsing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/061-define-chain-obj-to-func-multi.c`
Purpose: long object alias chain to function macro.  
Symbols/config: `joe->baz->bar->foo`, `foo(x)->success`.  
Dependencies/integration: repeated symbol resolution before call parse.  
Risks/study notes: chain depth and performance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/061-define-chain-obj-to-func-multi.c.expected`
Purpose: expected `success`.  
Symbols/config: call with whitespace `joe (failure)` still recognized.  
Dependencies/integration: name resolution + call recognition robustness.  
Risks/study notes: spacing-insensitive invocation handling.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/062-if-0-skips-garbage.c`
Purpose: skipped block can contain syntactically bad macro invocations.  
Symbols/config: unterminated `foo(` inside `#if 0`.  
Dependencies/integration: lexer/parser suppression in inactive regions.  
Risks/study notes: must not raise false syntax errors when skipped.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/062-if-0-skips-garbage.c.expected`
Purpose: blank output/no errors expected.  
Symbols/config: inactive code ignored fully.  
Dependencies/integration: conditional skip correctness.  
Risks/study notes: essential for real-world platform-guarded code.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/063-comments.c`
Purpose: comprehensive comment stripping behavior.  
Symbols/config: `/* */`, `//`, tricky sequences, inline removal.  
Dependencies/integration: comment lexer state machine + whitespace replacement.  
Risks/study notes: nested-comment-like patterns and slash-star edge cases.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/063-comments.c.expected`
Purpose: expected code with comments removed/replaced by spaces/newlines.  
Symbols/config: preserves token separation and line structure.  
Dependencies/integration: affects diagnostics and macro lexing.  
Risks/study notes: comment handling bugs are frequent and severe.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/064-version.c`
Purpose: `#version` passthrough plus ordinary directive stripping.  
Symbols/config: `#version 130`, `#define FOO`.  
Dependencies/integration: version directive preserved in output stream.  
Risks/study notes: version has special placement semantics.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/064-version.c.expected`
Purpose: only `#version 130` remains.  
Symbols/config: confirms define is consumed silently.  
Dependencies/integration: shader compiler expects version line.  
Risks/study notes: breaking this impacts parsing of GLSL version.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/065-if-defined-parens.c`
Purpose: `defined` operator with parenthesized and spaced forms.  
Symbols/config: `defined(foo)`, `defined ( foo )`.  
Dependencies/integration: expression parser flexibility.  
Risks/study notes: compatibility with common coding styles.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/065-if-defined-parens.c.expected`
Purpose: success lines correspond to define/undef state.  
Symbols/config: both syntax variants equivalent.  
Dependencies/integration: ensures uniform `defined` parsing.  
Risks/study notes: avoids style-dependent behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/066-if-nospace-expression.c`
Purpose: `#if(1)` without space after directive.  
Symbols/config: compact directive syntax.  
Dependencies/integration: directive tokenizer accepts `if(` form.  
Risks/study notes: tests permissive parsing near `#`.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/066-if-nospace-expression.c.expected`
Purpose: expected `success`.  
Symbols/config: confirms no-space form is legal here.  
Dependencies/integration: contrasts illegal non-directive cases later.  
Risks/study notes: parser boundary rules important.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/067-nested-ifdef-ifndef.c`
Purpose: deep nested `ifdef/ifndef` logic across defined/undefined macros.  
Symbols/config: `D1,D2` defined; `U1,U2` undefined; mutating `result`.  
Dependencies/integration: conditional nesting + macro redefinitions/undefs.  
Risks/study notes: long-form control-flow integration scenario.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/067-nested-ifdef-ifndef.c.expected`
Purpose: four `success` outputs expected.  
Symbols/config: each logical block validates one nested condition pattern.  
Dependencies/integration: broad correctness smoke for conditional engine.  
Risks/study notes: catches state leakage across blocks.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/068-accidental-pasting.c`
Purpose: ensure adjacent operator tokens are separated after empty macro expansion.  
Symbols/config: `empty` macro and unary plus/minus cases.  
Dependencies/integration: token spacing insertion to avoid accidental lexeme merges.  
Risks/study notes: critical for semantic preservation.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/068-accidental-pasting.c.expected`
Purpose: expected spaced operators (`< <`, `= =`, `+ +2`, etc.).  
Symbols/config: deliberate spacing avoids unintentional tokens like `<=`.  
Dependencies/integration: pretty-printer/token-emitter behavior.  
Risks/study notes: subtle but high-impact correctness issue.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/069-repeated-argument.c`
Purpose: parameter reused multiple times in replacement list.  
Symbols/config: `double(x) x x`.  
Dependencies/integration: argument token list can be substituted repeatedly.  
Risks/study notes: ensures non-destructive argument storage.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/069-repeated-argument.c.expected`
Purpose: expected `1 1`.  
Symbols/config: duplicated substitution result.  
Dependencies/integration: confirms idempotent argument access.  
Risks/study notes: foundational for many macro idioms.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/070-undefined-macro-in-expression.c`
Purpose: undefined identifiers in `#if` (non-ES behavior).  
Symbols/config: `#if UNDEFINED_MACRO`.  
Dependencies/integration: undefined macro treated as `0` in expression.  
Risks/study notes: differs from GLES strict mode (see test 125).

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/070-undefined-macro-in-expression.c.expected`
Purpose: expected `Success` from `#else`.  
Symbols/config: no diagnostic in this mode.  
Dependencies/integration: confirms desktop GLSL-like permissive behavior.  
Risks/study notes: mode-dependent behavior must remain explicit.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/071-punctuator.c`
Purpose: punctuator token pass-through sanity.  
Symbols/config: simple `a = b`.  
Dependencies/integration: lexer/token emitter no-op case.  
Risks/study notes: baseline non-directive preservation.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/071-punctuator.c.expected`
Purpose: identical output expected.  
Symbols/config: confirms no unintended transformations.  
Dependencies/integration: catches accidental formatter side effects.  
Risks/study notes: low complexity but important sentinel.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/072-token-pasting-same-line.c`
Purpose: multiple macro expansions on same line with `##`.  
Symbols/config: `paste(x) success_ ## x`.  
Dependencies/integration: repeated invocation tokenization in one line.  
Risks/study notes: spacing and sequential expansion correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/072-token-pasting-same-line.c.expected`
Purpose: expected `success_1 success_2 success_3`.  
Symbols/config: each invocation independent.  
Dependencies/integration: ensures no cross-call contamination.  
Risks/study notes: shared-line parser state bugs avoided.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/073-if-in-ifdef.c`
Purpose: nested `#if` inside false `#ifdef`.  
Symbols/config: `UNDEF` absent.  
Dependencies/integration: inner expression should not be evaluated.  
Risks/study notes: prevents undefined-expression diagnostics in skipped tree.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/073-if-in-ifdef.c.expected`
Purpose: blank output/no errors.  
Symbols/config: confirms full subtree skipped safely.  
Dependencies/integration: conditional nesting in inactive contexts.  
Risks/study notes: common source of bogus diagnostics.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/074-elif-undef.c`
Purpose: `#elif` expression inside active `#ifndef UNDEF` first branch.  
Symbols/config: first condition true; `elif` should be skipped.  
Dependencies/integration: no evaluation needed for undefined macro in skipped `elif`.  
Risks/study notes: lazy evaluation of branch chain.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/074-elif-undef.c.expected`
Purpose: blank output/no error.  
Symbols/config: validates non-evaluation of irrelevant `elif`.  
Dependencies/integration: branch lock semantics.  
Risks/study notes: important for undefined macro safety.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/075-elif-elif-undef.c`
Purpose: multiple `elif` with undefined macros after true first branch.  
Symbols/config: starts with `#ifndef UNDEF` true.  
Dependencies/integration: all subsequent `elif` conditions ignored.  
Risks/study notes: avoids cascading false diagnostics.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/075-elif-elif-undef.c.expected`
Purpose: blank output expected.  
Symbols/config: no diagnostic despite undefined names in skipped `elif`s.  
Dependencies/integration: confirms short-circuit across branch chain.  
Risks/study notes: branch-state consistency test.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/076-elif-undef-nested.c`
Purpose: undefined conditions in nested blocks under false `ifdef`.  
Symbols/config: outer `#ifdef UNDEF` false.  
Dependencies/integration: inner `#if/#elif` not evaluated.  
Risks/study notes: nested inactive parsing stability.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/076-elif-undef-nested.c.expected`
Purpose: blank output/no error.  
Symbols/config: all nested text skipped.  
Dependencies/integration: inactive-stack depth handling.  
Risks/study notes: avoids underflow/mismatch bugs.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/077-else-without-if.c`
Purpose: error path for orphan `#else`.  
Symbols/config: single `#else` directive.  
Dependencies/integration: directive stack validation.  
Risks/study notes: diagnostics correctness and recovery.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/077-else-without-if.c.expected`
Purpose: expected error `#else without #if`.  
Symbols/config: location `0:1(1)`.  
Dependencies/integration: parser error formatting stability.  
Risks/study notes: useful for user-facing debug quality.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/078-elif-without-if.c`
Purpose: orphan `#elif` error.  
Symbols/config: `#elif defined FOO`.  
Dependencies/integration: conditional stack precondition checks.  
Risks/study notes: parser must reject early.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/078-elif-without-if.c.expected`
Purpose: expected error `#elif without #if`.  
Symbols/config: location metadata included.  
Dependencies/integration: consistent diagnostic path with 077/079.  
Risks/study notes: ensures robust directive grammar.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/079-endif-without-if.c`
Purpose: orphan `#endif` error path.  
Symbols/config: standalone `#endif`.  
Dependencies/integration: stack underflow detection.  
Risks/study notes: fundamental parser correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/079-endif-without-if.c.expected`
Purpose: expected `#endif without #if` error.  
Symbols/config: standard error format.  
Dependencies/integration: verifies directive mismatch reporting.  
Risks/study notes: prevents silent malformed input acceptance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/080-if-without-expression.c`
Purpose: missing expression after active `#if`.  
Symbols/config: comment then bare `#if`.  
Dependencies/integration: grammar requires expression token sequence.  
Risks/study notes: syntax diagnostics for common typo.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/080-if-without-expression.c.expected`
Purpose: expected `#if with no expression` error.  
Symbols/config: diagnostic at line 2.  
Dependencies/integration: parser error text stability.  
Risks/study notes: distinguishes from skipped-branch behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/081-elif-without-expression.c`
Purpose: missing expression after `#elif` when branch considered.  
Symbols/config: `#if 0` then bare `#elif`.  
Dependencies/integration: `elif` syntax validation path.  
Risks/study notes: even after false `if`, directive itself must parse.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/081-elif-without-expression.c.expected`
Purpose: expected `#elif with no expression` error.  
Symbols/config: line 2 diagnostic.  
Dependencies/integration: conditional parser strictness.  
Risks/study notes: helps enforce directive hygiene.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/082-invalid-paste.c`
Purpose: invalid token-paste diagnostics + fallback output.  
Symbols/config: `PASTE(x,y)` with illegal combinations.  
Dependencies/integration: paste validator and error recovery.  
Risks/study notes: must both report errors and continue preprocessing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/082-invalid-paste.c.expected`
Purpose: expected six paste errors plus resulting loose tokens.  
Symbols/config: messages mention token pair invalidity.  
Dependencies/integration: stable diagnostics and continuation semantics.  
Risks/study notes: recovery quality impacts developer usability.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/083-unterminated-if.c`
Purpose: EOF while conditional open.  
Symbols/config: `#if 1` without `#endif`.  
Dependencies/integration: finalization stack check.  
Risks/study notes: must emit unterminated directive error.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/083-unterminated-if.c.expected`
Purpose: expected `Unterminated #if` error.  
Symbols/config: indicates position near `#if` expression.  
Dependencies/integration: EOF cleanup diagnostics.  
Risks/study notes: prevents silently truncated compilation units.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/084-unbalanced-parentheses.c`
Purpose: macro invocation with missing closing paren.  
Symbols/config: `FUNC(23` at EOF.  
Dependencies/integration: arg parser detects EOF syntax error.  
Risks/study notes: robust error on incomplete calls.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/084-unbalanced-parentheses.c.expected`
Purpose: expected syntax error `unexpected end of file`.  
Symbols/config: bison wording normalized by harness.  
Dependencies/integration: parser message canonicalization relevant.  
Risks/study notes: supports stable cross-parser versions.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/085-incorrect-argument-count.c`
Purpose: wrong arity diagnostics for function macros.  
Symbols/config: `MULT(x,y)` invoked as `()`, `(1)`, `(1,2,3)`.  
Dependencies/integration: argument count checker.  
Risks/study notes: error messages must report actual vs expected.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/085-incorrect-argument-count.c.expected`
Purpose: three arity errors then original lines echoed.  
Symbols/config: note empty invocation reported as 1 arg in this implementation.  
Dependencies/integration: captures current semantic choice.  
Risks/study notes: non-intuitive edge case; document if changed.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/086-reserved-macro-names.c`
Purpose: reserved macro name policy checks.  
Symbols/config: names with `__`, and `GL_` prefix.  
Dependencies/integration: naming validator tied to GLSL rules.  
Risks/study notes: warning vs error severity differs by pattern.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/086-reserved-macro-names.c.expected`
Purpose: warnings for `__`, error for `GL_`.  
Symbols/config: diagnostics include explanatory text.  
Dependencies/integration: policy enforcement and output consistency.  
Risks/study notes: impacts compatibility with user code conventions.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/087-if-comments.c`
Purpose: comments after `#if` expression should be ignored.  
Symbols/config: `#if (1 == 0) // dangerous comment`.  
Dependencies/integration: comment stripping before expression parse.  
Risks/study notes: ensures trailing comments safe.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/087-if-comments.c.expected`
Purpose: expected `win` from else branch.  
Symbols/config: comment does not alter condition parse.  
Dependencies/integration: conditional evaluator unaffected by comment lexer.  
Risks/study notes: common style compatibility.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/088-redefine-macro-legitimate.c`
Purpose: legal macro redefinition with equivalent replacement lists.  
Symbols/config: whitespace/comment variations only.  
Dependencies/integration: macro equivalence checker should ignore insignificant whitespace.  
Risks/study notes: avoids false-positive redefinition errors.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/088-redefine-macro-legitimate.c.expected`
Purpose: no diagnostics expected.  
Symbols/config: blank output from directives only.  
Dependencies/integration: confirms canonicalization for equality checks.  
Risks/study notes: prerequisite for large header compatibility.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/089-redefine-macro-error.c`
Purpose: illegal macro redefinitions across shape/body changes.  
Symbols/config: object↔function changes, arity changes, body change.  
Dependencies/integration: strict redefinition detector.  
Risks/study notes: catches ambiguous or unsafe redeclarations.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/089-redefine-macro-error.c.expected`
Purpose: six redefinition errors expected (`x,abc,foo,bar,biff,oper`).  
Symbols/config: each flagged at second definition.  
Dependencies/integration: diagnostic quality and ordering tested.  
Risks/study notes: important for standards compliance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/090-hash-error.c`
Purpose: `#error` directive forwarding.  
Symbols/config: `#error human error`.  
Dependencies/integration: directive parser emits fatal diagnostic text.  
Risks/study notes: user-directed compile stops.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/090-hash-error.c.expected`
Purpose: expected `#error human error` diagnostic.  
Symbols/config: includes source location format.  
Dependencies/integration: exact message stability matters for tests.  
Risks/study notes: minimal but essential directive behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/091-hash-line.c`
Purpose: `#line` directive semantics incl. macro-expanded arguments.  
Symbols/config: line/source changes, comments, function-like macro in `#line`.  
Dependencies/integration: logical location tracking + built-in macro interplay.  
Risks/study notes: diagnostics and output location-sensitive code depend on this.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/091-hash-line.c.expected`
Purpose: expected errors at remapped line/source plus emitted normalized `#line` directives.  
Symbols/config: shows `#line 90 2` then `#line 180 2` from macro expansion.  
Dependencies/integration: confirms `#line` survives output and affects diagnostics.  
Risks/study notes: high impact on compiler debug info.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/092-redefine-macro-error-2.c`
Purpose: redefinition errors for empty vs non-empty body differences.  
Symbols/config: `A` and `B` redefined with/without replacement tokens.  
Dependencies/integration: macro-equivalence comparator sensitivity.  
Risks/study notes: corner case where visually similar declarations differ.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/092-redefine-macro-error-2.c.expected`
Purpose: expected errors for `A` and `B`.  
Symbols/config: diagnostics at second definitions.  
Dependencies/integration: confirms empty-body distinction.  
Risks/study notes: avoids silent macro behavior changes.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/093-divide-by-zero.c`
Purpose: expression evaluator divide-by-zero diagnostic.  
Symbols/config: `#if (1 / 0)`.  
Dependencies/integration: arithmetic error detection in directives.  
Risks/study notes: must report and continue safely.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/093-divide-by-zero.c.expected`
Purpose: expected division-by-zero error.  
Symbols/config: location points into expression.  
Dependencies/integration: explicit runtime-like check during preprocessing.  
Risks/study notes: undefined behavior containment.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/094-divide-by-zero-short-circuit.c`
Purpose: documents current non-short-circuit behavior in evaluator.  
Symbols/config: `#if 1 || (1 / 0)` with explanatory comment.  
Dependencies/integration: evaluator currently computes both sides.  
Risks/study notes: known spec-ambiguity; expected may change if optimized.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/094-divide-by-zero-short-circuit.c.expected`
Purpose: still expects divide-by-zero error.  
Symbols/config: preserves current implementation contract.  
Dependencies/integration: regression sentinel for any short-circuit change.  
Risks/study notes: test intentionally locks arguably non-ideal behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/095-recursive-define.c`
Purpose: recursive define interaction with indirect call.  
Symbols/config: `A(a,b)->B(a,b)`, `C A(0,C)`, then `C`.  
Dependencies/integration: expansion across object/function macros with self token in arg.  
Risks/study notes: recursion guard should not over-prune valid expansion.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/095-recursive-define.c.expected`
Purpose: expected `B(0, C)`.  
Symbols/config: `A` expanded once into `B`; `C` preserved as token in arg.  
Dependencies/integration: demonstrates controlled recursion handling.  
Risks/study notes: subtle with argument rescanning.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/096-paste-twice.c`
Purpose: chained token pasting with three operands.  
Symbols/config: `a ## b ## c`.  
Dependencies/integration: left-to-right paste and token validity each step.  
Risks/study notes: multi-paste correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/096-paste-twice.c.expected`
Purpose: expected `justonetoken`.  
Symbols/config: all fragments merged into one identifier.  
Dependencies/integration: verifies sequential paste pipeline.  
Risks/study notes: delimiter insertion must not occur.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/097-paste-with-non-function-macro.c`
Purpose: `##` inside object macro body.  
Symbols/config: `PASTE_MACRO one ## token`.  
Dependencies/integration: paste evaluated during macro expansion even without params.  
Risks/study notes: ensures object-like macros can use paste operator.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/097-paste-with-non-function-macro.c.expected`
Purpose: expected `onetoken`.  
Symbols/config: confirms paste executed, not emitted literally.  
Dependencies/integration: token concatenation integrated with object macro path.  
Risks/study notes: closes functional parity gap.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/098-elif-undefined.c`
Purpose: undefined macro in `elif` when prior `if 0` false and else present.  
Symbols/config: `#elif UNDEFINED_MACRO`.  
Dependencies/integration: undefined treated as 0 (non-ES mode).  
Risks/study notes: control flow should fall to `#else`.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/098-elif-undefined.c.expected`
Purpose: expected `Yes, this.` from else.  
Symbols/config: no error in this mode.  
Dependencies/integration: complements test 125 GLES strictness.  
Risks/study notes: mode-specific behavior awareness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/099-c99-example.c`
Purpose: canonical macro torture test from C99 examples.  
Symbols/config: complex defines (`f,g,h,m,w,t,p,q,r,z`) and pasting/expansion.  
Dependencies/integration: full-stack macro engine stress (rescan, comma, paste, recursion guards).  
Risks/study notes: high-value integration benchmark for standards behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/099-c99-example.c.expected`
Purpose: expected transformed expressions matching known C99 behavior.  
Symbols/config: shows nuanced outcomes like `f(2 * (0,1))^m(0,1)` and token pasting results.  
Dependencies/integration: regression oracle for complex macro semantics.  
Risks/study notes: any divergence likely significant.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/100-macro-with-colon.c`
Purpose: macro expansion adjacent to `case ... :` syntax.  
Symbols/config: `one`,`two` in switch case expression.  
Dependencies/integration: ensures colon punctuation unaffected by expansion.  
Risks/study notes: parser/token spacing around labels.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/100-macro-with-colon.c.expected`
Purpose: expected `case 1 + 2:` output.  
Symbols/config: structural code preserved.  
Dependencies/integration: confirms macro expansion in statement contexts.  
Risks/study notes: no accidental punctuation loss.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/101-macros-used-twice.c`
Purpose: repeated use of same object/function macros in conditions.  
Symbols/config: `object` and `function(0)` each used in two `#if`s.  
Dependencies/integration: macro expansion should remain reusable, not one-shot.  
Risks/study notes: catches improper macro disable persistence.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/101-macros-used-twice.c.expected`
Purpose: expected both occurrences execute (`once/twice`, `once/once again`).  
Symbols/config: confirms macro availability across directives.  
Dependencies/integration: validates state reset between evaluations.  
Risks/study notes: important for repeated feature checks.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/102-garbage-after-endif.c`
Purpose: syntax error for trailing tokens after `#endif`.  
Symbols/config: `#endif garbage`.  
Dependencies/integration: directive grammar strictness.  
Risks/study notes: recovery behavior after malformed directives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/102-garbage-after-endif.c.expected`
Purpose: expected parse error `unexpected IDENTIFIER`.  
Symbols/config: points to token after directive keyword.  
Dependencies/integration: enforces newline termination of directives.  
Risks/study notes: avoids ambiguous parsing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/103-garbage-after-else-0.c`
Purpose: garbage after `#else` in `#if 0` block.  
Symbols/config: malformed `#else garbage`.  
Dependencies/integration: should error and then detect unterminated `#if`.  
Risks/study notes: multi-error recovery path.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/103-garbage-after-else-0.c.expected`
Purpose: expects syntax error plus `Unterminated #if`.  
Symbols/config: demonstrates stack not closed due malformed else line.  
Dependencies/integration: error cascade behavior codified.  
Risks/study notes: parser recovery stability.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/104-hash-line-followed-by-code.c`
Purpose: `#line` passthrough then normal code.  
Symbols/config: `#line 2` before declaration.  
Dependencies/integration: directive emission without harming following text.  
Risks/study notes: newline/directive boundary correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/104-hash-line-followed-by-code.c.expected`
Purpose: identical `#line 2` + `int foo();`.  
Symbols/config: ensures no suppression of ordinary code.  
Dependencies/integration: integration of directive and code streams.  
Risks/study notes: aids debugger line mapping fidelity.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/105-multiline-hash-line.c`
Purpose: line-spliced macro expansion inside `#line`.  
Symbols/config: `X(x)` with backslash-newline continuation.  
Dependencies/integration: continuation handling in directive expressions.  
Risks/study notes: preprocessing phases ordering.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/105-multiline-hash-line.c.expected`
Purpose: expected `#line 1` then `#line 2`.  
Symbols/config: macro expanded despite multiline formatting.  
Dependencies/integration: confirms continuation + macro in directive path.  
Risks/study notes: fragile around newline normalization.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/106-multiline-hash-if.c`
Purpose: multiline continuation within `#if` expression via macro.  
Symbols/config: `#if X( \ 1 \ )`.  
Dependencies/integration: continuation preprocessing before condition eval.  
Risks/study notes: directive lexer must stitch lines correctly.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/106-multiline-hash-if.c.expected`
Purpose: expected `int foo();` included.  
Symbols/config: condition resolves true.  
Dependencies/integration: validates multiline expression processing.  
Risks/study notes: important for generated code styles.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/107-multiline-hash-elif.c`
Purpose: continuation and macro expansion in `#elif`.  
Symbols/config: initial `#if 0`, then multiline `#elif X(1)`.  
Dependencies/integration: alternate-branch expression parsing with continuations.  
Risks/study notes: branch-switch correctness with complex lexing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/107-multiline-hash-elif.c.expected`
Purpose: expected `int foo();` in elif branch.  
Symbols/config: confirms multiline `elif` true evaluation.  
Dependencies/integration: directive parser consistency with `#if`.  
Risks/study notes: shields against state machine drift.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/108-no-space-after-hash-version.c`
Purpose: illegal non-directive token after `#` (`#version110`).  
Symbols/config: missing separator.  
Dependencies/integration: directive keyword lexer strictness.  
Risks/study notes: distinguishes legal compact forms from invalid.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/108-no-space-after-hash-version.c.expected`
Purpose: expected `Illegal non-directive after #` error.  
Symbols/config: line 1 diagnostic.  
Dependencies/integration: shared with similar invalid forms.  
Risks/study notes: avoids accidental acceptance of typos.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/109-no-space-after-hash-line.c`
Purpose: same invalid pattern for `#line2`.  
Symbols/config: no space and fused keyword+number.  
Dependencies/integration: non-directive detection.  
Risks/study notes: consistent error behavior across directives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/109-no-space-after-hash-line.c.expected`
Purpose: expected illegal non-directive error.  
Symbols/config: same message as 108.  
Dependencies/integration: canonical diagnostic reuse.  
Risks/study notes: lexer consistency.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/110-no-space-digits-after-hash-elif.c`
Purpose: invalid `#elif110` tokenization.  
Symbols/config: fused directive+digits.  
Dependencies/integration: parser should reject as non-directive.  
Risks/study notes: directive token boundary enforcement.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/110-no-space-digits-after-hash-elif.c.expected`
Purpose: expected illegal non-directive error at line 2.  
Symbols/config: inside conditional context.  
Dependencies/integration: error should not crash state machine.  
Risks/study notes: recovery under malformed nested directives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/111-no-space-operator-after-hash-if.c`
Purpose: permissive no-space operator forms after `#if`.  
Symbols/config: `#if+1`, `#if-1`, `#if!1`, `#if~1`, plus `#if(1)`.  
Dependencies/integration: parser accepts operator-starting expression immediately.  
Risks/study notes: nuanced grammar allowance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/111-no-space-operator-after-hash-if.c.expected`
Purpose: success for allowed forms except `#if!1` false branch.  
Symbols/config: output absence for `!1` confirms evaluation.  
Dependencies/integration: tokenization around keyword/operator boundary.  
Risks/study notes: maintain compatibility with existing shaders.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/112-no-space-operator-after-hash-elif.c`
Purpose: same permissive operator-start forms for `#elif`.  
Symbols/config: repeated pattern under `#if 0`.  
Dependencies/integration: `elif` expression parser parity with `if`.  
Risks/study notes: one case false (`!1`) so no `success`.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/112-no-space-operator-after-hash-elif.c.expected`
Purpose: expected successes for `(1),+1,-1,~1`; none for `!1`.  
Symbols/config: verifies evaluation outcomes and parse acceptance.  
Dependencies/integration: comprehensive no-space `elif` behavior.  
Risks/study notes: easy grammar inconsistency vector.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/113-line-and-file-macros.c`
Purpose: built-in `__LINE__`/`__FILE__` expansion sanity.  
Symbols/config: multiple textual contexts and repeated macros per line.  
Dependencies/integration: location tracking + built-in macro substitution.  
Risks/study notes: expected `__FILE__` numeric source-id (`0`) in this harness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/113-line-and-file-macros.c.expected`
Purpose: expected line numbers and file id values.  
Symbols/config: pattern demonstrates consistent same-line repeated values.  
Dependencies/integration: line-counter correctness critical for diagnostics.  
Risks/study notes: off-by-one bugs surface here quickly.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/114-paste-integer-tokens.c`
Purpose: token pasting with built-ins as operands.  
Symbols/config: `PASTE3/4/5` macros using `##` and `__LINE__/__FILE__`.  
Dependencies/integration: built-ins not expanded in paste context (stringized token text preserved).  
Risks/study notes: delicate rule about expansion suppression around `##`.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/114-paste-integer-tokens.c.expected`
Purpose: expected concatenated literal macro names (`__LINE____FILE__...`).  
Symbols/config: confirms no pre-expansion before paste.  
Dependencies/integration: aligns with C preprocessor semantics.  
Risks/study notes: prevents surprising numeric concatenation.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/115-line-continuations.c`
Purpose: backslash-newline in `//` comment suppresses next line directive.  
Symbols/config: comment line ends with `\`, hiding `#define`.  
Dependencies/integration: line continuation phase before comment termination.  
Risks/study notes: tricky lexical interaction.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/115-line-continuations.c.expected`
Purpose: expected `success` from `#else` since define suppressed.  
Symbols/config: confirms continuation behavior enabled by default.  
Dependencies/integration: impacts parsing and security of commented directives.  
Risks/study notes: can surprise developers.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/116-disable-line-continuations.c`
Purpose: test file-level option disabling line continuations.  
Symbols/config: `// glcpp-args: --disable-line-continuations`.  
Dependencies/integration: harness parses per-file extra args; preprocessor mode toggle.  
Risks/study notes: verifies configurable lexing behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/116-disable-line-continuations.c.expected`
Purpose: expected `success` because define line is active.  
Symbols/config: trailing `\\` in comment should not continue line when disabled.  
Dependencies/integration: demonstrates arg-passthrough from `glcpp_test.py`.  
Risks/study notes: mode-specific output must stay deterministic.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/117-line-continuation-and-non-continuation-backslash.c`
Purpose: regression test for bug 65112 involving mixed backslash patterns.  
Symbols/config: continuation sequence then extra newline and standalone `\`.  
Dependencies/integration: lexer handling of continuation vs ordinary backslash.  
Risks/study notes: edge-case stability for comment/backslash state.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/117-line-continuation-and-non-continuation-backslash.c.expected`
Purpose: mostly blank/space-preserving output, no crash/error.  
Symbols/config: confirms bug no longer reproduces.  
Dependencies/integration: guards newline/backslash finite-state machine.  
Risks/study notes: fragile with lexer refactors.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/118-comment-becomes-space.c`
Purpose: comment between tokens inside macro replacement should become whitespace.  
Symbols/config: `#define FOO first/*...*/second`.  
Dependencies/integration: comment replacement phase in macro definitions.  
Risks/study notes: prevents token merging (`firstsecond`) bugs.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/118-comment-becomes-space.c.expected`
Purpose: expected `first second`.  
Symbols/config: one-space normalization between tokens.  
Dependencies/integration: validates comment-as-whitespace semantics.  
Risks/study notes: affects identifier correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/119-elif-after-else.c`
Purpose: invalid `#elif` following `#else`.  
Symbols/config: `#if 0 ... #else ... #elif 0`.  
Dependencies/integration: conditional grammar forbids `elif` after `else`.  
Risks/study notes: parser should still emit surrounding code per recovery.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/119-elif-after-else.c.expected`
Purpose: expected `#elif after #else` error plus both code snippets.  
Symbols/config: recovery keeps `int foo;` and `int bar;`.  
Dependencies/integration: error recovery policy codified.  
Risks/study notes: ensures predictable output after malformed directives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/120-undef-builtin.c`
Purpose: disallow undefining built-ins in modern ES mode.  
Symbols/config: `#version 300 es`, then undef `__LINE__/__FILE__/__VERSION__`.  
Dependencies/integration: mode-aware built-in protection.  
Risks/study notes: GLSL ES compliance requirement.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/120-undef-builtin.c.expected`
Purpose: three errors plus retained `#version 300 es`.  
Symbols/config: built-ins immutable in this profile.  
Dependencies/integration: version/profile influences semantic rules.  
Risks/study notes: compatibility with strict GLES validators.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/121-comment-bug-72686.c`
Purpose: regression for specific comment parsing bug.  
Symbols/config: `/* ... */ //` adjacency.  
Dependencies/integration: comment terminator transitions between block and line comments.  
Risks/study notes: lexer bug fix lock-in.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/121-comment-bug-72686.c.expected`
Purpose: blank/space output, no error.  
Symbols/config: confirms mixed comment styles handled safely.  
Dependencies/integration: protects comment-state transitions.  
Risks/study notes: low-level lexer reliability.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/122-redefine-whitespace.c`
Purpose: macro redefinition equivalence sensitive to whitespace placement, not amount.  
Symbols/config: first legit redefs (same token spacing positions), then illegal ones (different positions).  
Dependencies/integration: macro comparator tracks whitespace significance locations.  
Risks/study notes: nuanced standard behavior and easy to mis-implement.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/122-redefine-whitespace.c.expected`
Purpose: expected errors for final `TWO/FOUR/SIX` redefs only.  
Symbols/config: no errors for earlier whitespace/comment-normalized matches.  
Dependencies/integration: validates comparator normalization rules.  
Risks/study notes: prevents both false positives and false negatives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/123-garbage-after-else-1.c`
Purpose: malformed `#else` when preceding `#if 1` active.  
Symbols/config: `#else garbage`.  
Dependencies/integration: same syntax rule as test 103 in opposite branch state.  
Risks/study notes: should still produce unterminated-if follow-on error.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/123-garbage-after-else-1.c.expected`
Purpose: expected syntax error plus `Unterminated #if`.  
Symbols/config: recovery behavior mirrors 103.  
Dependencies/integration: consistent malformed-directive handling independent of branch truth.  
Risks/study notes: stability of parser recovery.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/124-preprocessing-numbers.c`
Purpose: verify preprocessing-number tokenization blocks macro expansion internally.  
Symbols/config: macros named `e/E/p/P/OK`, plus `MUST_EXPAND`.  
Dependencies/integration: lexer classification of pp-number vs expression boundaries.  
Risks/study notes: subtle lexical standard compliance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/124-preprocessing-numbers.c.expected`
Purpose: macros inside pp-numbers remain unexpanded; `MUST_EXPAND` outside expands to `GO`.  
Symbols/config: many examples across exponent-like patterns.  
Dependencies/integration: high-value lexer correctness oracle.  
Risks/study notes: prevents dangerous overexpansion in numeric literals.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/125-es-short-circuit-undefined.c`
Purpose: GLES rule: undefined macros in expressions are errors except short-circuit contexts.  
Symbols/config: `#version 300 es`, direct undefined uses and `1 || undef`, `0 && undef`.  
Dependencies/integration: profile-aware evaluator with short-circuit exception.  
Risks/study notes: important spec-specific behavior divergence.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/125-es-short-circuit-undefined.c.expected`
Purpose: errors for direct undefined uses; no errors in short-circuited cases; outputs success text.  
Symbols/config: includes preserved `#version 300 es`.  
Dependencies/integration: confirms nuanced ES compliance.  
Risks/study notes: easy to regress with evaluator refactors.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/126-garbage-after-directive.c`
Purpose: reject extra tokens after `#ifdef/#ifndef` conditions.  
Symbols/config: `#ifdef MACRO garbage`, `#ifndef MORE garbage`.  
Dependencies/integration: directive end-of-line enforcement.  
Risks/study notes: prevents ambiguous parsing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/126-garbage-after-directive.c.expected`
Purpose: expected `extra tokens at end of directive` errors for both lines.  
Symbols/config: no additional output content.  
Dependencies/integration: grammar strictness coverage.  
Risks/study notes: syntactic hygiene for preprocessing directives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/127-pragma-empty.c`
Purpose: allow empty `#pragma` without error.  
Symbols/config: standalone `#pragma`.  
Dependencies/integration: pragma parser permissiveness.  
Risks/study notes: compatibility with odd but legal usage.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/127-pragma-empty.c.expected`
Purpose: no diagnostic; effectively blank output.  
Symbols/config: comment stripped.  
Dependencies/integration: confirms non-fatal empty pragma handling.  
Risks/study notes: avoids unnecessary build breaks.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/128-space-before-hash.c`
Purpose: directives preceded by whitespace/comments.  
Symbols/config: many directives with leading spaces, including null `#`.  
Dependencies/integration: line-start directive detection after optional whitespace/comments.  
Risks/study notes: practical style compatibility.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/128-space-before-hash.c.expected`
Purpose: expected directive effects all work (`#version`, `#line`, conditional outputs).  
Symbols/config: leading spaces in code lines preserved.  
Dependencies/integration: validates tolerant directive scanner.  
Risks/study notes: prevents style-induced misparsing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/129-define-non-identifier.c`
Purpose: invalid macro name in `#define`.  
Symbols/config: `#define 123 456`.  
Dependencies/integration: identifier validation plus parser syntax error.  
Risks/study notes: should emit clear primary diagnostic.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/129-define-non-identifier.c.expected`
Purpose: expected two errors: non-identifier and parser syntax unexpected integer.  
Symbols/config: layered diagnostics.  
Dependencies/integration: lexical + grammar error reporting path.  
Risks/study notes: may change if parser recovery tuned.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/130-define-comment.c`
Purpose: comments interleaved through macro definition syntax.  
Symbols/config: `#define /*...*/ FUNC(... ) ...`.  
Dependencies/integration: comments treated as whitespace across directive grammar.  
Risks/study notes: parser must remain robust despite comment noise.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/130-define-comment.c.expected`
Purpose: expected `FOO( bar )`.  
Symbols/config: macro defined and expanded correctly despite comment clutter.  
Dependencies/integration: confirms whitespace/comment normalization in directives.  
Risks/study notes: practical for generated/minified code.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/131-eof-without-newline.c`
Purpose: file ending without newline.  
Symbols/config: plain text line only.  
Dependencies/integration: EOF handling should still output line and newline normalize.  
Risks/study notes: common real-world file edge case.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/131-eof-without-newline.c.expected`
Purpose: expected line emitted with trailing newline in output.  
Symbols/config: normalization behavior captured.  
Dependencies/integration: stable EOF processing.  
Risks/study notes: avoids truncation/off-by-one issues.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/132-eof-without-newline-define.c`
Purpose: incomplete `#define` at EOF without newline.  
Symbols/config: line contains only `#define`.  
Dependencies/integration: parser should still diagnose missing macro name.  
Risks/study notes: EOF robustness for directives.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/132-eof-without-newline-define.c.expected`
Purpose: expected `#define without macro name` error.  
Symbols/config: no crash/hang at EOF.  
Dependencies/integration: directive finalization logic.  
Risks/study notes: protects against unterminated-read bugs.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/133-eof-without-newline-comment.c`
Purpose: unterminated block comment at EOF.  
Symbols/config: line ends after `/*`.  
Dependencies/integration: comment lexer must detect EOF unterminated state.  
Risks/study notes: diagnostic plus partial text retention behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/133-eof-without-newline-comment.c.expected`
Purpose: expected `Unterminated comment` plus remaining text output.  
Symbols/config: comment start removed, prior text preserved.  
Dependencies/integration: error recovery semantics documented.  
Risks/study notes: lexer correctness critical.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/134-hash-comment-directive.c`
Purpose: directives with comments around `#` and keyword tokens.  
Symbols/config: `#version/#extension/#pragma/#line/ifdef/if/define` forms with comment noise.  
Dependencies/integration: directive recognition through comment-stripped tokens.  
Risks/study notes: high tolerance and parsing resilience test.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/134-hash-comment-directive.c.expected`
Purpose: normalized directives emitted and macro expansions (`bar`, `baz`, `y x`).  
Symbols/config: conditionals with undefined macros behave as expected.  
Dependencies/integration: proves parser handles commented directive syntax uniformly.  
Risks/study notes: complex mixed-case regression guard.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/135-duplicate-parameter.c`
Purpose: duplicate formal parameter name detection.  
Symbols/config: `FOO(a,a)`, `BAR(x,y,z,x)`.  
Dependencies/integration: macro-definition validator for parameter list uniqueness.  
Risks/study notes: prevents ambiguous substitution rules.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/135-duplicate-parameter.c.expected`
Purpose: expected duplicate parameter errors for `a` and `x`.  
Symbols/config: one error per bad definition.  
Dependencies/integration: clear identifier-specific diagnostics.  
Risks/study notes: quality-of-error messages important.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/136-plus-plus-and-minus-minus.c`
Purpose: allow `++/--` in normal code but reject in `#if` expressions.  
Symbols/config: body statements plus `#if x++ > 4`.  
Dependencies/integration: different grammars for language vs preprocessor expressions.  
Risks/study notes: parser must context-switch correctly.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/136-plus-plus-and-minus-minus.c.expected`
Purpose: expected preprocessor syntax error on `PLUS_PLUS`; code lines preserved.  
Symbols/config: confirms rejection limited to directive expression context.  
Dependencies/integration: expression grammar constraints validated.  
Risks/study notes: avoids accepting side-effect ops in preprocessor logic.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/137-expand-macro-after-period.c`
Purpose: macro expansion involving `.` member-access punctuation.  
Symbols/config: `FIELD(x)->foo.x`, `FIELD_OF(s,x)->s.x`.  
Dependencies/integration: parameter substitution adjacent to period tokens.  
Risks/study notes: avoid tokenization issues around member access.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/137-expand-macro-after-period.c.expected`
Purpose: both lines become `foo.bar`.  
Symbols/config: argument inserted after period correctly.  
Dependencies/integration: punctuation-safe expansion.  
Risks/study notes: protects struct-field macro idioms.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/138-multi-line-comment-in-if-0.c`
Purpose: multiline comment inside skipped `#if 0` block.  
Symbols/config: 3-line comment intentionally sized.  
Dependencies/integration: line accounting while skipping comments in inactive region.  
Risks/study notes: prior bugs likely line-count drift.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/138-multi-line-comment-in-if-0.c.expected`
Purpose: expected only `SUCCESS` from else branch with preserved blank lines.  
Symbols/config: confirms skipped comment still contributes line structure.  
Dependencies/integration: diagnostics alignment integrity.  
Risks/study notes: important for source mapping.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/139-define-without-macro-name.c`
Purpose: multiple ways to write `#define` without macro name.  
Symbols/config: plain, spaced, comment-only, `//` form.  
Dependencies/integration: parser should emit error each time.  
Risks/study notes: directive validation thoroughness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/139-define-without-macro-name.c.expected`
Purpose: four corresponding errors then trailing plain text preserved.  
Symbols/config: consistent diagnostic message across variants.  
Dependencies/integration: robust handling amid comments.  
Risks/study notes: prevents malformed macro declarations silently passing.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/140-null-directive.c`
Purpose: null directive (`#`) acceptance in many whitespace/comment forms.  
Symbols/config: several empty-directive lines.  
Dependencies/integration: parser recognizes legal no-op directives.  
Risks/study notes: compatibility with GLSL/C preprocessors.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/140-null-directive.c.expected`
Purpose: blank output only; no diagnostics.  
Symbols/config: confirms all null variants are tolerated.  
Dependencies/integration: no-op directive path coverage.  
Risks/study notes: parser must not treat as illegal non-directive.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/141-pragma-and-__LINE__.c`
Purpose: regression that `#pragma` should not skew `__LINE__`.  
Symbols/config: alternating lines with `__LINE__` and pragmas.  
Dependencies/integration: line counter increments with pragmas correctly.  
Risks/study notes: diagnostics and macro values depend on this.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/141-pragma-and-__LINE__.c.expected`
Purpose: outputs line numbers `2`, `4`, `6` around emitted pragma lines.  
Symbols/config: confirms accurate line tracking.  
Dependencies/integration: built-in macro correctness with pragma passthrough.  
Risks/study notes: subtle off-by-one regression guard.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/142-defined-within-macro.c`
Purpose: extensive `defined` use inside macro expansions, incl. hard-coded/arg/parenthesized and multi-level macros.  
Symbols/config: macros `is_foo_defined`, `is_defined(arg)`, `X/Y/Z` chains.  
Dependencies/integration: expansion order with `defined` operator semantics in preprocessor expressions.  
Risks/study notes: high-complexity spec corner; easy to mis-handle.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/142-defined-within-macro.c.expected`
Purpose: expected success/failure pattern proving `defined` survives through macro expansion correctly.  
Symbols/config: multiple sections verify both true/false transitions.  
Dependencies/integration: strong integration test for expression parser + macro expander.  
Risks/study notes: foundational for feature-test macro frameworks.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/143-multiple-else.c`
Purpose: detect duplicate `#else` in one conditional block.  
Symbols/config: `#if 0`, two `#else` lines.  
Dependencies/integration: conditional state validation.  
Risks/study notes: should error yet continue predictably.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/143-multiple-else.c.expected`
Purpose: expected `multiple #else` error plus emitted `int foo;` and `int bar;`.  
Symbols/config: recovery keeps both bodies visible.  
Dependencies/integration: malformed-flow recovery contract.  
Risks/study notes: consistent with other error-recovery tests.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/144-implicit-version.c`
Purpose: built-in `__VERSION__` default when no `#version` given.  
Symbols/config: `int x = __VERSION__;`.  
Dependencies/integration: implicit version constant injection.  
Risks/study notes: default value policy (`110`) matters for compatibility.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/144-implicit-version.c.expected`
Purpose: expected `int x = 110;`.  
Symbols/config: confirms implicit baseline version.  
Dependencies/integration: macro builtin mapping without explicit directive.  
Risks/study notes: changing default would affect many shaders.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/145-version-first.c`
Purpose: enforce `#version` first-line rule.  
Symbols/config: ordinary token `123` before `#version 120`.  
Dependencies/integration: directive ordering policy.  
Risks/study notes: strict GLSL requirement enforcement.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/145-version-first.c.expected`
Purpose: expected error `#version must appear on the first line`, with `123` output.  
Symbols/config: version not accepted due placement.  
Dependencies/integration: source-validation gate.  
Risks/study notes: critical for compiler front-end expectations.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/146-version-first-hash.c`
Purpose: even null directive before version violates first-line rule.  
Symbols/config: `#` then `#version 120`.  
Dependencies/integration: first-line check counts directives too.  
Risks/study notes: ordering semantics strict.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/146-version-first-hash.c.expected`
Purpose: expected same first-line error.  
Symbols/config: blank lines from null directive handling.  
Dependencies/integration: integration of null-directive and version policy.  
Risks/study notes: edge-case compliance.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/147-define-macro-no-space.c`
Purpose: accept macro definitions where replacement list starts immediately with punctuation (`A&`, `B!`, etc.).  
Symbols/config: many punctuation-leading replacements.  
Dependencies/integration: lexer/parser tolerance for missing whitespace after macro name.  
Risks/study notes: spec ambiguity documented in comments.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/147-define-macro-no-space.c.expected`
Purpose: expected expansions begin with punctuation tokens plus text.  
Symbols/config: demonstrates acceptance of all listed punctuators.  
Dependencies/integration: ensures parser does not reject with false syntax errors.  
Risks/study notes: nonstandard but compatibility-focused behavior.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/147-undef-builtin-allowed.c`
Purpose: mode where undefining built-ins is allowed with warnings (GLSL 110).  
Symbols/config: `#version 110` then `#undef __LINE__/__FILE__/__VERSION__`.  
Dependencies/integration: profile/version-dependent policy toggles.  
Risks/study notes: contrasts with test 120 (ES 300 errors).

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/147-undef-builtin-allowed.c.expected`
Purpose: warning-only diagnostics, no hard errors.  
Symbols/config: warns about consecutive underscores reserved.  
Dependencies/integration: confirms permissive legacy-mode behavior.  
Risks/study notes: compatibility across language versions.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/148-legal-characters.c`
Purpose: exhaustive legal-character passthrough/normalization test per GLSL spec 3.1.  
Symbols/config: identifier chars, punctuators, `#`, continuation, varied whitespace chars.  
Dependencies/integration: core lexer character-class handling.  
Risks/study notes: essential compliance coverage for tokenization.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/148-legal-characters.c.expected`
Purpose: expected normalized output, including whitespace canonicalization and continuation effects.  
Symbols/config: `#` null directive removed; tab/vtab/ff normalized to spaces.  
Dependencies/integration: verifies spec-conformant character treatment.  
Risks/study notes: Unicode/non-ASCII intentionally out-of-scope.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/149-hex-const-uppercase-prefix.c`
Purpose: hex literal prefix case-insensitivity in expressions.  
Symbols/config: compare `0x...` vs `0X...`.  
Dependencies/integration: numeric lexer for preprocessor expressions.  
Risks/study notes: prevents lexer rejecting uppercase prefix.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/149-hex-const-uppercase-prefix.c.expected`
Purpose: expected `success`.  
Symbols/config: equality of differently-cased hex prefixes confirmed.  
Dependencies/integration: constant parser compliance.  
Risks/study notes: low risk but standards-critical.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/150-token-accidental-concatenation.c`
Purpose: avoid accidental token concatenation while preserving deliberate `##` concatenation.  
Symbols/config: macros `A(x,y)=x y`, `B(x,y)=x##y`, `C(x)=x`; object macros `a/b`.  
Dependencies/integration: token emitter spacing policy + paste operator semantics.  
Risks/study notes: subtle spacing logic correctness.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/150-token-accidental-concatenation.c.expected`
Purpose: expected `A` outputs spaced tokens, `B` outputs concatenated tokens.  
Symbols/config: `C(a)b` becomes `xa xb`, not `xab`.  
Dependencies/integration: confirms anti-concatenation safeguard.  
Risks/study notes: high semantic impact for generated code.

### `sources/graphics/mesa/src/compiler/glsl/glcpp/tests/glcpp_test.py`
Purpose: Python harness executing all `.c` tests against `glcpp` and diffing against `.expected`, across newline styles.  
Important symbols/config: `arg_parser`, `parse_test_file` (`glcpp-args:` extraction), `test_output`, `test_unix`, `_replace_test`, `test_windows`, `test_oldmac`, `test_bizarro`, `MESON_EXE_WRAPPER`, Bison `$end` normalization.  
Dependencies/integration: stdlib (`argparse`, `difflib`, `subprocess`, etc.), optional `meson.mesonlib.split_args`; integrated into Mesa test infrastructure (returns exit 77 on non-runnable binaries).  
Risks/study notes: newline-format transformations can mask encoding issues; expected-output comparisons are exact and sensitive to diagnostic wording; harness intentionally normalizes one known parser message variant to keep tests stable across Bison versions.

