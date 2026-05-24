# Research: sources/base-system/sudo/plugins/sudoers/regress/visudo/test10.out.ok

Source group: `group-008381-d29cf3ebe6d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test1.out.ok`
- Purpose: Golden stdout for `test1.sh`; expects successful parse.
- Important symbols/config: Literal expected line `stdin: parsed OK`.
- Dependencies: Test harness that compares actual stdout to this file.
- Integration role: Pass/fail oracle for strict-mode visudo regression (Bug 519 path).
- Risks: Message text is brittle if visudo wording changes.
- Study notes: Empty/noise-free output besides success line is intentional.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test1.sh`
- Purpose: Reproduce Bug 519 scenario where strict mode incorrectly reported parse errors.
- Important symbols/config: `VISUDO` override, `visudo -csf -`, inline sudoers with `User_Alias FOO`.
- Dependencies: POSIX `sh`, working `visudo` binary in env or via `VISUDO`.
- Integration role: Core regression input; should parse cleanly in check+strict mode.
- Risks: Behavior tied to historical parser bug; flag semantics must remain stable.
- Study notes: Uses stdin (`-`) to isolate parser from filesystem/editor effects.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test10.out.ok`
- Purpose: Golden stdout for `test10.sh`; parse success.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: Harness stdout comparison.
- Integration role: Confirms accepted NOTBEFORE timestamp forms.
- Risks: Output text coupling to visudo diagnostics.
- Study notes: No stderr expectation here implies clean parse path.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test10.sh`
- Purpose: Validate parsing of `NOTBEFORE` timestamps in local timezone format variants.
- Important symbols/config: `visudo -cf -`; entries with plain seconds, `.2`, escaped `\,2`, and truncated `2015120123`.
- Dependencies: `visudo` parser/tokenizer for date specs; shell here-doc escaping behavior.
- Integration role: Grammar-acceptance regression for date/time qualifiers in command specs.
- Risks: Locale/time parsing differences or grammar tightening could break accepted forms.
- Study notes: Includes both decimal-style and comma-style fractional variants to probe lexer rules.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test2.err.ok`
- Purpose: Golden stderr for cycle-detection failure case.
- Important symbols/config: Expected diagnostic `cycle in User_Alias "FOO"` at `stdin:1:12`.
- Dependencies: Harness stderr diff.
- Integration role: Ensures cycle detection triggers deterministic error, not crash.
- Risks: Line/column sensitivity can change with parser internals.
- Study notes: Exact alias name in message verifies detection target, not generic failure.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test2.out.ok`
- Purpose: Golden stdout for `test2.sh`; intentionally empty.
- Important symbols/config: No content expected.
- Dependencies: Harness must treat empty stdout as valid expected output.
- Integration role: Ensures error is emitted via stderr only.
- Risks: Any extra informational stdout would fail this regression.
- Study notes: Useful for checking output-channel discipline.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test2.sh`
- Purpose: Test alias cycle detection; historically prevented stack-smash/core dump (pre-1.8.6p5).
- Important symbols/config: `-csf -`; alias chain `YYY -> FOO`, `FOO -> XXX, YYY`; lexical order called out as important.
- Dependencies: visudo alias graph resolution and cycle detection logic.
- Integration role: Security-stability regression against recursion/cycle handling failures.
- Risks: Changes in alias insertion/sort order can alter diagnostic location.
- Study notes: Includes a valid alias (`XXX`) to ensure cycle logic discriminates mixed graphs.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test3.err.ok`
- Purpose: Golden stderr for unused alias warnings.
- Important symbols/config: Two warnings for `User_Alias "A"` and `"B"` with positions.
- Dependencies: Warning emission behavior in non-strict check mode.
- Integration role: Verifies warning path alongside successful parse.
- Risks: Warning wording/ordering may vary across versions.
- Study notes: Warning-only case (not fatal) is part of intended behavior.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test3.out.ok`
- Purpose: Golden stdout indicating parse success despite warnings.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: stdout comparison in harness.
- Integration role: Confirms parser success status remains OK when warnings occur.
- Risks: If warnings escalate to errors in future policy, expectation would change.
- Study notes: Paired with `.err.ok` to validate dual-channel outputs.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test3.sh`
- Purpose: Exercise historical red-black tree bug (Bug 361) using many aliases/rules.
- Important symbols/config: `visudo -cf -`; aliases `A..M`, selectively referenced command rules.
- Dependencies: Internal RB-tree or symbol-table implementation in sudoers parser.
- Integration role: Structural stress test for insertion/order/lookups and unused-alias warnings.
- Risks: Nondeterministic warning order if container ordering changes.
- Study notes: Mix of used and unused aliases is deliberate to touch both code paths.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test4.out.ok`
- Purpose: Golden stdout for successful parse.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: Harness output diff.
- Integration role: Verifies no false-positive cycle detection.
- Risks: Any diagnostic behavior shift can invalidate this expected file.
- Study notes: This is a “should-pass” counterpart to explicit cycle-fail tests.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test4.sh`
- Purpose: Regression for false-positive cycle detection with duplicate alias references (pre-1.8.7).
- Important symbols/config: Host alias chain `H1`, `H2 = H1, host2`, `H3 = H1, H2`; `root H3 = ALL`.
- Dependencies: Host_Alias expansion and duplicate-handling logic.
- Integration role: Ensures duplicate inclusion is not misclassified as recursion cycle.
- Risks: Graph-walk algorithm changes may reintroduce false positives.
- Study notes: Good minimal case for “shared subgraph” vs “cycle” distinction.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test5.out.ok`
- Purpose: Golden stdout for comment-only stdin without trailing newline.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: Lexer EOF handling.
- Integration role: Validates parser tolerance at end-of-file boundary.
- Risks: Tokenizer EOF/newline assumptions can regress silently.
- Study notes: Targets a classic off-by-one/unterminated-line edge case.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test5.sh`
- Purpose: Test comment parsing when final line lacks newline terminator.
- Important symbols/config: `printf "# one comment\n#two comments" | visudo -csf -`.
- Dependencies: Shell `printf`, pipeline stdin parsing by visudo.
- Integration role: EOF lexical edge-case regression.
- Risks: Platform differences in `printf` behavior are low but possible.
- Study notes: Uses comment-only content to isolate lexer behavior from policy grammar.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test6.out.ok`
- Purpose: Golden success output for Defaults syntax coverage test.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: Harness stdout diff.
- Integration role: Indicates broad Defaults grammar accepted.
- Risks: Grammar tightening or option deprecations could invalidate.
- Study notes: Complements a large multi-form Defaults input in `test6.sh`.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test6.sh`
- Purpose: Verify wide range of `Defaults` syntactic forms.
- Important symbols/config: Scope variants (`Defaults`, `>root`, `:FULLTIMERS`, `@SERVERS`, `!PAGERS`), operators (`=`, `+=`, `-=`), aliases (`User_Alias`, `Cmnd_Alias`, `Host_Alias`).
- Dependencies: sudoers grammar/parser for Defaults scoping and list operations.
- Integration role: Broad compatibility regression for configuration language surface.
- Risks: Option-name changes or stricter validation may break legacy syntax cases.
- Study notes: Useful reference matrix for Defaults targeting semantics.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test7.out.ok`
- Purpose: Golden stdout for locale-aware numeric parsing success path.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: Locale support path in visudo/sudoers.
- Integration role: Confirms accepted `passwd_timeout="2,5"` when locale is `fr_FR.UTF-8`.
- Risks: Locale availability differs by environment; script has fallback behavior.
- Study notes: Output is normalized to success even on older implementations via script fallback.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test7.sh`
- Purpose: Test early `sudoers_locale` handling and LC_NUMERIC-aware float parsing.
- Important symbols/config: Exports `LANG=C`, `LC_NUMERIC=fr_FR.UTF-8`; probes support, then tests `passwd_timeout="2,5"`.
- Dependencies: Installed `fr_FR.UTF-8` locale, visudo locale initialization timing.
- Integration role: Guards against historical issue where locale was set too late.
- Risks: Environment-dependent pass/fail if locale missing; script handles with conditional fallback.
- Study notes: Two-phase probe is key: capability detection then semantic validation.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test8.err.ok`
- Purpose: Golden stderr for invalid decimal separator under fr locale scenario.
- Important symbols/config: Expected error `value "2.5" is invalid for option "passwd_timeout"`.
- Dependencies: visudo validation error text or script fallback echo.
- Integration role: Negative-path counterpart to `test7`.
- Risks: Exact string matching may be fragile across versions/translations.
- Study notes: Confirms locale-sensitive rejection of dot decimal in this setup.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test8.out.ok`
- Purpose: Golden stdout for parse-error line in invalid locale-number test.
- Important symbols/config: `parse error in stdin near line 1`.
- Dependencies: Parser error reporting or fallback echo path.
- Integration role: Ensures explicit parse-failure signal for bad numeric format.
- Risks: Line number text can shift if parser context changes.
- Study notes: Combined with `.err.ok` to assert both high-level and detailed diagnostics.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test8.sh`
- Purpose: Validate that `passwd_timeout="2.5"` is rejected when locale expects comma decimals.
- Important symbols/config: Same locale probe as `test7`; on unsupported old versions emits expected outputs manually.
- Dependencies: `LC_NUMERIC=fr_FR.UTF-8`, visudo locale behavior, shell conditionals.
- Integration role: Negative locale regression with backward-compatible fallback.
- Risks: Fallback can mask real parser changes if capability probe semantics drift.
- Study notes: Intent is deterministic expected output across old/new visudo behaviors.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test9.out.ok`
- Purpose: Golden success output for host-based Defaults with IP/CIDR.
- Important symbols/config: `stdin: parsed OK`.
- Dependencies: Host parser acceptance of IP and network notation.
- Integration role: Oracle for Bugzilla #766 regression.
- Risks: Network syntax validation changes could alter acceptance.
- Study notes: Focuses on parsing, not runtime host matching semantics.

### `sources/base-system/sudo/plugins/sudoers/regress/visudo/test9.sh`
- Purpose: Test IP and CIDR network addresses in `Defaults@host` context.
- Important symbols/config: `Defaults@127.0.0.1 !authenticate`, `Defaults@10.0.0.0/8 !always_set_home`; `visudo -cf -`.
- Dependencies: sudoers host-token grammar for literal IPv4 and prefix notation.
- Integration role: Regression coverage for host-scoped Defaults syntax support.
- Risks: If parser enforces stricter host formats, this may fail.
- Study notes: Minimal two-line input isolates host-address token handling.

