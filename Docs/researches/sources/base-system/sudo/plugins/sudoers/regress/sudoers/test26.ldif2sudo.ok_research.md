# Research: sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.ldif2sudo.ok

Source group: `group-008378-b1563835cc8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test1.in`
- **Purpose/Symbols:** Positive parser case for command tags (`LOG_INPUT/OUTPUT`, `NOPASSWD/PASSWD`, `NOEXEC/EXEC`, `SETENV/NOSETENV`, `MAIL/NOMAIL`, `FOLLOW/NOFOLLOW`) across continued lines.
- **Deps/Integration/Risks/Study:** Feeds lexer/parser and normalization pipeline; validates tag toggling per command list element. Risk is option-scope regression across `:` host separators.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test1.json.ok`
- **Purpose/Symbols:** Golden JSON AST for `test1.in`; key fields are `User_Specs`, `Options` booleans (`authenticate`, `noexec`, `send_mail`, `sudoedit_follow`).
- **Deps/Integration/Risks/Study:** Used by sudoers→JSON regression compare; check semantic mapping (e.g., `NOPASSWD` => `authenticate:false`) and per-spec splitting.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test1.ldif.ok`
- **Purpose/Symbols:** Expected LDAP export for same rules (`sudoOption`, `sudoCommand`, `sudoOrder`).
- **Deps/Integration/Risks/Study:** Validates sudoers→LDIF converter and option-negation encoding (`!opt`). Risk: multi-flag expansion differences (`NOMAIL` expands to multiple mail options).

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test1.ldif2sudo.ok`
- **Purpose/Symbols:** Expected round-trip text from LDIF back to sudoers; shows merged roles and canonical tag order.
- **Deps/Integration/Risks/Study:** Exercises LDIF importer + pretty-printer; study canonicalization differences from input formatting.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test1.out.ok`
- **Purpose/Symbols:** Expected parse/print output (`Parses OK`) with normalized spacing and tag ordering.
- **Deps/Integration/Risks/Study:** Parser acceptance oracle; risk is false failures from printer formatting changes.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test1.toke.ok`
- **Purpose/Symbols:** Golden lexer token stream (`WORD`, `COMMAND`, tag tokens).
- **Deps/Integration/Risks/Study:** Lexer regression anchor; useful when parse fails to isolate tokenization vs grammar issues.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test10.in`
- **Purpose/Symbols:** Empty input file baseline.
- **Deps/Integration/Risks/Study:** Ensures parser accepts empty sudoers as valid; guards accidental EOF handling breakage.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test10.json.ok`
- **Purpose/Symbols:** Empty expected JSON output for empty input.
- **Deps/Integration/Risks/Study:** Confirms no synthetic AST nodes are emitted.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test10.ldif.ok`
- **Purpose/Symbols:** Empty expected LDIF output.
- **Deps/Integration/Risks/Study:** Verifies converter emits nothing for no rules.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test10.out.ok`
- **Purpose/Symbols:** Expected parser stdout: `Parses OK` with blank policy body.
- **Deps/Integration/Risks/Study:** Acceptance smoke case for no-content files.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test10.toke.ok`
- **Purpose/Symbols:** Empty token stream.
- **Deps/Integration/Risks/Study:** Lexer baseline for EOF-only input.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test11.in`
- **Purpose/Symbols:** Minimal invalid rule (`bogus`) to force syntax failure.
- **Deps/Integration/Risks/Study:** Negative parse test; ensures error path on incomplete `User_Spec`.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test11.json.ok`
- **Purpose/Symbols:** Empty JSON expected on parse failure.
- **Deps/Integration/Risks/Study:** Confirms no partial AST leak on syntax error.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test11.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected for invalid input.
- **Deps/Integration/Risks/Study:** Verifies conversion aborts cleanly.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test11.out.ok`
- **Purpose/Symbols:** No success output expected.
- **Deps/Integration/Risks/Study:** Distinguishes failure case from `Parses OK` cases.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test11.toke.ok`
- **Purpose/Symbols:** Token stream stops at `WORD` then error marker `<*>`.
- **Deps/Integration/Risks/Study:** Useful for confirming lexer accepted text but grammar rejected structure.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test12.in`
- **Purpose/Symbols:** Rule with runas list but no command (`user ALL = (ALL)`), expected invalid.
- **Deps/Integration/Risks/Study:** Negative grammar test for incomplete command spec.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test12.json.ok`
- **Purpose/Symbols:** Empty JSON expected.
- **Deps/Integration/Risks/Study:** Confirms parser does not serialize incomplete AST.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test12.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Converter should produce nothing on parse error.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test12.out.ok`
- **Purpose/Symbols:** No `Parses OK` output.
- **Deps/Integration/Risks/Study:** Guards against incorrectly accepting truncated specs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test12.toke.ok`
- **Purpose/Symbols:** Valid tokens through `)`, then error marker.
- **Deps/Integration/Risks/Study:** Shows failure occurs post-lexing at grammar completion stage.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test13.in`
- **Purpose/Symbols:** Same semantic as test12 but no trailing newline.
- **Deps/Integration/Risks/Study:** EOF-edge negative test for parser finalization.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test13.json.ok`
- **Purpose/Symbols:** Empty JSON for invalid EOF-terminated spec.
- **Deps/Integration/Risks/Study:** Ensures newline absence does not change failure semantics.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test13.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Confirms no partial conversion on EOF error.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test13.out.ok`
- **Purpose/Symbols:** No success output.
- **Deps/Integration/Risks/Study:** Regression guard for end-of-file parser bugs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test13.toke.ok`
- **Purpose/Symbols:** Same token sequence/error as test12.
- **Deps/Integration/Risks/Study:** Confirms lexer behavior unaffected by missing final newline.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test14.in`
- **Purpose/Symbols:** Positive digest syntax test: `sha224/256/384/512` on aliases and direct commands.
- **Deps/Integration/Risks/Study:** Validates digest list parsing and association with command targets; risk is digest-command binding drift.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test14.json.ok`
- **Purpose/Symbols:** JSON AST for digest-aware aliases and commands; includes arrays for repeated digest types.
- **Deps/Integration/Risks/Study:** Asserts canonical field mapping (`shaXXX` keys) and `cmndalias` references.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test14.ldif.ok`
- **Purpose/Symbols:** LDAP representation keeps digest text prepended in `sudoCommand`.
- **Deps/Integration/Risks/Study:** Validates LDIF serializer does not lose digest order/spacing semantics.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test14.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip sudoers text with wrapped lines for long digest specs.
- **Deps/Integration/Risks/Study:** Tests reformatter and multi-digest preservation across LDIF import/export.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test14.out.ok`
- **Purpose/Symbols:** Parse output confirms alias definitions and digest-bearing rules print cleanly.
- **Deps/Integration/Risks/Study:** Parser+printer integration; risk of digest token normalization errors.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test14.toke.ok`
- **Purpose/Symbols:** Lexer coverage for `SHAxxx_TOK`, `DIGEST`, alias tokens.
- **Deps/Integration/Risks/Study:** Pinpoints lexer regressions for hash syntax before parser layers.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test15.in`
- **Purpose/Symbols:** Basic positive `sudoedit` command rule.
- **Deps/Integration/Risks/Study:** Confirms `sudoedit` is parsed as command with path arg, not generic alias/noise.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test15.json.ok`
- **Purpose/Symbols:** JSON command stored as single string `sudoedit /etc/motd`.
- **Deps/Integration/Risks/Study:** Verifies command serialization format for `sudoedit`.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test15.ldif.ok`
- **Purpose/Symbols:** LDIF role with `sudoCommand: sudoedit /etc/motd`.
- **Deps/Integration/Risks/Study:** Checks LDAP converter handles pseudo-command text unchanged.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test15.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip text for same single rule.
- **Deps/Integration/Risks/Study:** Guards against rewriting `sudoedit` into plain editor command.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test15.out.ok`
- **Purpose/Symbols:** `Parses OK` + normalized rule print.
- **Deps/Integration/Risks/Study:** Acceptance baseline for direct `sudoedit` rule.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test15.toke.ok`
- **Purpose/Symbols:** Token stream includes `COMMAND ARG` after comment.
- **Deps/Integration/Risks/Study:** Lexer fixture for `sudoedit` with path argument.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test16.in`
- **Purpose/Symbols:** `sudoedit` inside `Cmnd_Alias`, then alias use.
- **Deps/Integration/Risks/Study:** Tests alias expansion compatibility with `sudoedit` pseudo-command semantics.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test16.json.ok`
- **Purpose/Symbols:** JSON has `Command_Aliases.EDIT` and `cmndalias` reference.
- **Deps/Integration/Risks/Study:** Verifies alias node generation and reference wiring.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test16.ldif.ok`
- **Purpose/Symbols:** Expected LDIF resolves alias to concrete `sudoCommand`.
- **Deps/Integration/Risks/Study:** Demonstrates converter materializes effective commands, not alias metadata.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test16.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip emits direct `sudoedit` command (no alias reconstruction).
- **Deps/Integration/Risks/Study:** Study note: LDIF path is lossy for alias declarations.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test16.out.ok`
- **Purpose/Symbols:** Print output keeps alias declaration in sudoers domain.
- **Deps/Integration/Risks/Study:** Confirms parser/printer preserves alias syntax when not converting via LDIF.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test16.toke.ok`
- **Purpose/Symbols:** Covers `CMNDALIAS`, `ALIAS`, `COMMAND ARG`.
- **Deps/Integration/Risks/Study:** Lexer fixture for alias + sudoedit combination.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test17.in`
- **Purpose/Symbols:** Valid `command_timeout` defaults and per-command `TIMEOUT=` forms (mixed units/case).
- **Deps/Integration/Risks/Study:** Exercises duration parser and command-spec option scoping; risk around numeric normalization.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test17.json.ok`
- **Purpose/Symbols:** Expected conversion of time strings to seconds in command specs, raw string in Defaults.
- **Deps/Integration/Risks/Study:** Critical semantics check for unit parsing and repeated timeout options in one user spec.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test17.ldif.ok`
- **Purpose/Symbols:** LDIF stores normalized timeout values (`command_timeout=<seconds>` for commands).
- **Deps/Integration/Risks/Study:** Validates export behavior difference between Defaults literal and spec normalized values.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test17.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip emits numeric `TIMEOUT=` seconds.
- **Deps/Integration/Risks/Study:** Study note: human-readable unit form is not preserved after LDIF route.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test17.out.ok`
- **Purpose/Symbols:** Parser output shows normalized `TIMEOUT=` integers and retained defaults text.
- **Deps/Integration/Risks/Study:** Regression target for printer’s normalization policy.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test17.toke.ok`
- **Purpose/Symbols:** Lexer coverage for `CMND_TIMEOUT`, `DEFAULTS`, commas, continuation lines.
- **Deps/Integration/Risks/Study:** Helps isolate lexical acceptance vs semantic unit parsing.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test18.in`
- **Purpose/Symbols:** Invalid timeout syntax cases (`59ss`, bad unit letters, duplicated unit parts).
- **Deps/Integration/Risks/Study:** Negative semantic-validation tests for `command_timeout` and `TIMEOUT=`.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test18.json.ok`
- **Purpose/Symbols:** Empty JSON expected due to invalid values.
- **Deps/Integration/Risks/Study:** Confirms semantic validation blocks AST export.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test18.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Converter should not emit invalid policy artifacts.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test18.out.ok`
- **Purpose/Symbols:** Output includes only parsed text around invalid defaults, without success status.
- **Deps/Integration/Risks/Study:** Captures error-path printing behavior for malformed defaults.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test18.toke.ok`
- **Purpose/Symbols:** Tokens include `<*>` markers and explicit diagnostic lines with source coordinates.
- **Deps/Integration/Risks/Study:** Strong oracle for exact error reporting and location stability.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test19.in`
- **Purpose/Symbols:** Valid `NOTBEFORE/NOTAFTER` date-time syntax variants (Z, offsets, fractional forms).
- **Deps/Integration/Risks/Study:** Tests time normalization to generalized UTC strings and option placement within command lists.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test19.json.ok`
- **Purpose/Symbols:** JSON shows normalized `notbefore/notafter` values; fractional/offzone inputs collapse to canonical Z times.
- **Deps/Integration/Risks/Study:** Critical semantic mapping test for datetime parser and rounding/truncation behavior.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test19.ldif.ok`
- **Purpose/Symbols:** LDAP fields `sudoNotBefore`/`sudoNotAfter` carry normalized timestamps.
- **Deps/Integration/Risks/Study:** Verifies converter uses dedicated LDAP attributes, not generic `sudoOption`.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test19.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip emits canonicalized timestamps per role.
- **Deps/Integration/Risks/Study:** Study note: per-command `NOTAFTER` in input may be restructured in round-trip grouping.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test19.out.ok`
- **Purpose/Symbols:** Parse output with normalized times and preserved host/command grouping.
- **Deps/Integration/Risks/Study:** Guards parser/printer consistency for temporal constraints.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test19.toke.ok`
- **Purpose/Symbols:** Token coverage for `NOTBEFORE`, `NOTAFTER`, and chained host specs.
- **Deps/Integration/Risks/Study:** Lexer-level assurance for datetime option tokens.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test2.in`
- **Purpose/Symbols:** Comprehensive quoting/escaping test across aliases, Defaults bindings, users/groups/netgroups, and command args.
- **Deps/Integration/Risks/Study:** High-value grammar edge-case corpus; risk is ambiguous escaping changes impacting policy meaning.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test2.json.ok`
- **Purpose/Symbols:** Canonical JSON of quoted entities (`username`, `usergroup`, `nonunixgroup`, binding variants).
- **Deps/Integration/Risks/Study:** Verifies de-escaping rules and type classification for quoted tokens.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test2.ldif.ok`
- **Purpose/Symbols:** LDIF export plus explicit “Unable to translate” comments for unsupported Defaults bindings.
- **Deps/Integration/Risks/Study:** Documents converter limitations; important integration risk for LDAP-only deployments.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test2.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip expected escaping in emitted sudoers (`\"`, `\:` quoting).
- **Deps/Integration/Risks/Study:** Confirms reversible escaping policy where supported.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test2.out.ok`
- **Purpose/Symbols:** Parser output canonicalizes quoted tokens and prints aliases/defaults/specs.
- **Deps/Integration/Risks/Study:** Regression oracle for pretty-printer escaping choices.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test2.toke.ok`
- **Purpose/Symbols:** Dense token fixture for string lexer states (`BEGINSTR/STRBODY/ENDSTR/BACKSLASH`) across grammar contexts.
- **Deps/Integration/Risks/Study:** Best file for debugging quote-state tokenizer regressions.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test20.in`
- **Purpose/Symbols:** Tuple/enum Defaults parsing (`lecture`, `listpw`, `verifypw`, `fdexec`) with booleans and named values.
- **Deps/Integration/Risks/Study:** Validates option value-domain enforcement and boolean-negation handling.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test20.json.ok`
- **Purpose/Symbols:** JSON captures both bool and enum states per option.
- **Deps/Integration/Risks/Study:** Ensures serializer preserves typed value semantics rather than flattening to strings.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test20.ldif.ok`
- **Purpose/Symbols:** LDIF `sudoOption` lines mirror all tuple variants.
- **Deps/Integration/Risks/Study:** Converter regression for enum text rendering.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test20.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip emits one Defaults entry per tuple setting.
- **Deps/Integration/Risks/Study:** Checks deterministic order and formatting.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test20.out.ok`
- **Purpose/Symbols:** Parse output confirming acceptance of all tuple combinations.
- **Deps/Integration/Risks/Study:** Quick smoke file for tuple-related parser changes.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test20.toke.ok`
- **Purpose/Symbols:** Lexer tokens for `DEFAULTS`, `!DEFVAR`, `DEFVAR=WORD`.
- **Deps/Integration/Risks/Study:** Supports lexer validation for enum defaults syntax.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test21.in`
- **Purpose/Symbols:** Syslog facility and priority defaults (`syslog`, `syslog_goodpri`, `syslog_badpri`) including `none`.
- **Deps/Integration/Risks/Study:** Ensures logging option domain parsing; risk around accepted keyword set drift.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test21.json.ok`
- **Purpose/Symbols:** Typed JSON values for facilities/priorities and negated priority flags.
- **Deps/Integration/Risks/Study:** Confirms strict mapping of allowed syslog enums.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test21.ldif.ok`
- **Purpose/Symbols:** LDIF `sudoOption` export of all syslog combinations.
- **Deps/Integration/Risks/Study:** Verifies compatibility with LDAP-backed policy stores.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test21.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip textual defaults list for syslog settings.
- **Deps/Integration/Risks/Study:** Checks emission stability/order across converter runs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test21.out.ok`
- **Purpose/Symbols:** `Parses OK` plus normalized syslog defaults echo.
- **Deps/Integration/Risks/Study:** Parser-printer acceptance reference for logging config.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test21.toke.ok`
- **Purpose/Symbols:** Token-level coverage for many `DEFVAR=WORD` forms.
- **Deps/Integration/Risks/Study:** Useful when lexer keyword tables are modified.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test22.in`
- **Purpose/Symbols:** Empty `Runas_List` syntax variants: `( : )`, `(:)`, `( )`, `()`.
- **Deps/Integration/Risks/Study:** Tests parser normalization of empty runas to default runas user semantics.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test22.json.ok`
- **Purpose/Symbols:** JSON represents empty runas user as `username: ""`.
- **Deps/Integration/Risks/Study:** Important internal representation detail for downstream converters.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test22.ldif.ok`
- **Purpose/Symbols:** LDIF uses blank `sudoRunAsUser:` attribute.
- **Deps/Integration/Risks/Study:** Ensures LDAP exporter handles empty value records without dropping attribute.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test22.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip canonicalizes all forms to `()`.
- **Deps/Integration/Risks/Study:** Study note: syntactic variants intentionally collapse in output.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test22.out.ok`
- **Purpose/Symbols:** Parser output resolves empty runas to `(root)` effective form.
- **Deps/Integration/Risks/Study:** Demonstrates semantic defaulting behavior vs textual input.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test22.toke.ok`
- **Purpose/Symbols:** Token fixture for runas parentheses and optional colon.
- **Deps/Integration/Risks/Study:** Guards grammar changes around empty runas productions.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test23.in`
- **Purpose/Symbols:** List operations on env vars: assign/add/remove (`=`, `+=`, `-=`) with quoted/unquoted lists.
- **Deps/Integration/Risks/Study:** Core Defaults list-operation semantics; risk of list op precedence/regression.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test23.json.ok`
- **Purpose/Symbols:** JSON encodes list ops via `operation` (`list_assign/add/remove`) and array payloads.
- **Deps/Integration/Risks/Study:** Ensures serializers preserve op semantics, not just final effective list.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test23.ldif.ok`
- **Purpose/Symbols:** LDIF `sudoOption` keeps operator syntax (`env_keep-=_XKB_CHARSET`, etc.).
- **Deps/Integration/Risks/Study:** Validates operator retention in LDAP representation.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test23.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip defaults with retained quoting patterns.
- **Deps/Integration/Risks/Study:** Useful for checking parser/printer treatment of list values with spaces/wildcards.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test23.out.ok`
- **Purpose/Symbols:** Parse output echoes list operations in canonical formatting.
- **Deps/Integration/Risks/Study:** Acceptance baseline for env list grammar.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test23.toke.ok`
- **Purpose/Symbols:** Lexer coverage for `+=`, `-=`, quoted string segments.
- **Deps/Integration/Risks/Study:** Helps isolate token operator handling bugs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test24.in`
- **Purpose/Symbols:** `CHROOT`/`CWD` parsing, quoted/unquoted defaults and per-command options.
- **Deps/Integration/Risks/Study:** Tests deprecated `CHROOT` acceptance and `CWD` scoping across command list items.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test24.json.ok`
- **Purpose/Symbols:** JSON maps to `runchroot`/`runcwd` options; multi-`Cmnd_Specs` for per-command CWD changes.
- **Deps/Integration/Risks/Study:** Confirms splitting behavior for comma-separated commands with changing options.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test24.ldif.ok`
- **Purpose/Symbols:** LDIF carries `sudoOption` for cwd/chroot at role level per command spec.
- **Deps/Integration/Risks/Study:** Verifies converter role splitting (`user2` and `user2_1`) when options change.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test24.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip emits normalized unquoted paths and grouped roles.
- **Deps/Integration/Risks/Study:** Canonicalization note: quote style not preserved.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test24.out.ok`
- **Purpose/Symbols:** `Parses OK` output mirrors canonical `CHROOT=/... CWD=/...`.
- **Deps/Integration/Risks/Study:** Regression guard for path-option printing behavior.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test24.toke.ok`
- **Purpose/Symbols:** Token output includes explicit deprecation diagnostics for `CHROOT`.
- **Deps/Integration/Risks/Study:** Important for warning-path stability and CI expectations.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test25.in`
- **Purpose/Symbols:** Dangling line continuation after command (`\` at EOF).
- **Deps/Integration/Risks/Study:** Negative robustness case tied to prior memory-leak bug.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test25.json.ok`
- **Purpose/Symbols:** Empty JSON expected on invalid continuation.
- **Deps/Integration/Risks/Study:** Confirms parse abort without partial serialization.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test25.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Ensures converter stability in malformed multiline input.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test25.out.ok`
- **Purpose/Symbols:** No success output.
- **Deps/Integration/Risks/Study:** Guardrail against accepting incomplete continued lines.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test25.toke.ok`
- **Purpose/Symbols:** Token stream ends with error marker after valid prefix.
- **Deps/Integration/Risks/Study:** Lexer/parser boundary test for continuation handling.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.in`
- **Purpose/Symbols:** Large “all Defaults” acceptance corpus, including callback-triggering options and modern flags.
- **Deps/Integration/Risks/Study:** Broad integration test across Defaults parser, validator, printer, and converters; high regression-detection value.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.json.ok`
- **Purpose/Symbols:** Massive typed JSON oracle for nearly every Defaults knob, including list ops and booleans/enums/strings.
- **Deps/Integration/Risks/Study:** Primary schema conformance artifact; risk is subtle type drift (string vs bool/enum) across options.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.ldif.ok`
- **Purpose/Symbols:** LDIF defaults role with corresponding `sudoOption` entries for all settings.
- **Deps/Integration/Risks/Study:** Critical for LDAP backend parity and escaping behavior in option values.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip canonical sudoers defaults text; includes escaping (`\:`), quoted messages.
- **Deps/Integration/Risks/Study:** Study note: minor string normalization differences (spacing/quotes) are intentional canonicalization.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.out.ok`
- **Purpose/Symbols:** Parse/print golden output for same broad defaults set.
- **Deps/Integration/Risks/Study:** End-to-end acceptance output; useful for triaging formatter regressions quickly.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test26.toke.ok`
- **Purpose/Symbols:** Very broad token coverage (`DEFAULTS`, negations, list ops, comma groups, quoted strings).
- **Deps/Integration/Risks/Study:** Lexer stress fixture; high noise but high coverage.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test27.in`
- **Purpose/Symbols:** Runas user/group combinations, group-plugin flag, `%group`, and `+netgroup` principals/hosts/runas.
- **Deps/Integration/Risks/Study:** Validates identity-class parsing and defaults for empty runas user with explicit runas group.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test27.json.ok`
- **Purpose/Symbols:** JSON distinguishes `username`, `usergroup`, `netgroup` across user/host/runas positions.
- **Deps/Integration/Risks/Study:** Key for verifying principal typing and default setenv option on all-commands specs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test27.ldif.ok`
- **Purpose/Symbols:** LDIF captures empty `sudoRunAsUser:` where only runas group was supplied.
- **Deps/Integration/Risks/Study:** Ensures LDAP mapping supports mixed runas semantics and netgroup escaping (`\+` in `cn`).

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test27.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip text preserving runas tuples and netgroup syntax.
- **Deps/Integration/Risks/Study:** Confirms converter doesn’t collapse `%wheel` runas-user vs runas-group meaning.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test27.out.ok`
- **Purpose/Symbols:** Parse output normalizes empty runas user to `root` in displayed effective policy.
- **Deps/Integration/Risks/Study:** Important semantic-vs-syntax distinction for review of printed output.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test27.toke.ok`
- **Purpose/Symbols:** Token fixture for usergroup/netgroup/runas tuple grammar.
- **Deps/Integration/Risks/Study:** Lexer guard for principal-type tokenization.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test28.in`
- **Purpose/Symbols:** Regex command/arg syntax coverage, wildcard interaction, escaped `$`, `sudoedit` regex args, and combined host lists.
- **Deps/Integration/Risks/Study:** High-risk lexical area; validates regex token boundaries vs normal command args.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test28.json.ok`
- **Purpose/Symbols:** JSON captures regex-bearing commands as command strings; includes `passprompt_regex` list assignment.
- **Deps/Integration/Risks/Study:** Ensures regex patterns survive parsing/serialization without unintended escaping loss.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test28.ldif.ok`
- **Purpose/Symbols:** LDIF roles enumerate each regex command variant and host-scoped combined entry.
- **Deps/Integration/Risks/Study:** Validates LDAP export of regex-heavy commands and host-separated specs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test28.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip merges many roles into compact multi-host sudoers entry with continuations.
- **Deps/Integration/Risks/Study:** Study note: structural regrouping is expected; semantics must remain equivalent.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test28.out.ok`
- **Purpose/Symbols:** Parse output prints each standalone regex rule plus combined host entry.
- **Deps/Integration/Risks/Study:** Acts as parser/printer oracle for regex formatting and escaping.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test28.toke.ok`
- **Purpose/Symbols:** Tokens include `REGEX`, `QUOTEDCHAR`, mixed command/arg forms.
- **Deps/Integration/Risks/Study:** Core lexer reference for regex mode transitions.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test29.in`
- **Purpose/Symbols:** Regex lexer syntax-error corpus (unterminated patterns, invalid placements).
- **Deps/Integration/Risks/Study:** Negative tests for lexer-level regex recognition, not `regcomp()` behavior.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test29.json.ok`
- **Purpose/Symbols:** Empty JSON expected on regex syntax errors.
- **Deps/Integration/Risks/Study:** Verifies parser rejects malformed regex early.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test29.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Converter must not emit policy for invalid regex tokens.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test29.out.ok`
- **Purpose/Symbols:** No success output for invalid rules.
- **Deps/Integration/Risks/Study:** Distinguishes error path from parsed/printed path.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test29.toke.ok`
- **Purpose/Symbols:** Shows `REGEX ERROR <*>` patterns and comment-tail case.
- **Deps/Integration/Risks/Study:** Primary oracle for regex tokenizer error markers.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test3.in`
- **Purpose/Symbols:** Whitespace handling in per-user Defaults user lists and alias binding.
- **Deps/Integration/Risks/Study:** Tests parser acceptance of spaces/escaped spaces in `Defaults:...` bindings.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test3.json.ok`
- **Purpose/Symbols:** JSON shows parsed bindings, including `" bar"` case when escaped space preserved.
- **Deps/Integration/Risks/Study:** Highlights subtle semantic difference between separator whitespace and escaped literal whitespace.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test3.ldif.ok`
- **Purpose/Symbols:** Expected translation failures for all per-user Defaults lines.
- **Deps/Integration/Risks/Study:** Documents LDIF converter gap for this Defaults binding form.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test3.ldif2sudo.ok`
- **Purpose/Symbols:** Empty round-trip output (no convertible roles).
- **Deps/Integration/Risks/Study:** Confirms unsupported entries are dropped in LDIF path.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test3.out.ok`
- **Purpose/Symbols:** Parser prints normalized Defaults bindings and alias.
- **Deps/Integration/Risks/Study:** Regression check for whitespace canonicalization.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test3.toke.ok`
- **Purpose/Symbols:** Token stream for `DEFAULTS_USER` with comma-separated users.
- **Deps/Integration/Risks/Study:** Lexer coverage for this binding grammar.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.in`
- **Purpose/Symbols:** Keyword collision test where literal `list` appears as command, username, runas user/group, and hostname.
- **Deps/Integration/Risks/Study:** Ensures reserved/pseudo-command words remain context-sensitive.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.json.ok`
- **Purpose/Symbols:** JSON confirms `list` typed by position (`command` vs `username` vs `hostname`/runas).
- **Deps/Integration/Risks/Study:** Critical disambiguation test for parser symbol classification.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.ldif.ok`
- **Purpose/Symbols:** LDIF roles preserve literal `list` tokens across fields.
- **Deps/Integration/Risks/Study:** Verifies converter does not treat `list` specially in LDAP output.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip emits same semantics with comments per role.
- **Deps/Integration/Risks/Study:** Confirms context-sensitive keyword stays stable through conversions.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.out.ok`
- **Purpose/Symbols:** `Parses OK` and normalized text preserving `list` in all contexts.
- **Deps/Integration/Risks/Study:** Parser/printer regression oracle for pseudo-command ambiguity.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.sudo.ok`
- **Purpose/Symbols:** Expected sudo-format output for dedicated sudo converter path.
- **Deps/Integration/Risks/Study:** Separate golden for sudo-output mode vs `.out.ok` harness.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test30.toke.ok`
- **Purpose/Symbols:** Tokens show `WORD` in varied grammar positions.
- **Deps/Integration/Risks/Study:** Lexer evidence that `list` is not hard-tokenized as reserved keyword.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test31.in`
- **Purpose/Symbols:** Security-context options parsing: SELinux (`ROLE`, `TYPE`), AppArmor profile, Solaris `PRIVS/LIMITPRIVS`.
- **Deps/Integration/Risks/Study:** Cross-platform policy syntax coverage; risk from platform-conditional parser changes.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test31.json.ok`
- **Purpose/Symbols:** JSON maps options to `role`, `type`, `apparmor_profile`, `privs`, `limitprivs`.
- **Deps/Integration/Risks/Study:** Ensures typed option keys remain stable for downstream consumers.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test31.ldif.ok`
- **Purpose/Symbols:** LDIF encodes these as `sudoOption` entries per role.
- **Deps/Integration/Risks/Study:** Validates portability of non-core options into LDAP format.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test31.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip output preserves quoted privilege list and limitprivs.
- **Deps/Integration/Risks/Study:** Checks long-string wrapping/quoting in emitted sudoers.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test31.out.ok`
- **Purpose/Symbols:** Parse output verifies all three policy dialect features accepted.
- **Deps/Integration/Risks/Study:** Integration smoke test for SELinux/AppArmor/Solaris extensions.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test31.toke.ok`
- **Purpose/Symbols:** Lexer tokens for `ROLE`, `TYPE`, `APPARMOR_PROFILE`, `PRIVS`, `LIMITPRIVS`.
- **Deps/Integration/Risks/Study:** Fast signal if extension-token tables regress.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test4.in`
- **Purpose/Symbols:** Continuation-line handling with anchored matches; second case intentionally malformed.
- **Deps/Integration/Risks/Study:** Regression for historical acceptance bug in continued alias lines.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test4.json.ok`
- **Purpose/Symbols:** Empty JSON due to malformed second block.
- **Deps/Integration/Risks/Study:** Confirms parse failure suppresses JSON output.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test4.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Converter should not emit partial objects on syntax errors.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test4.out.ok`
- **Purpose/Symbols:** Partial printed alias output from parse progression before error context.
- **Deps/Integration/Risks/Study:** Useful for understanding parser recovery behavior, not full success.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test4.toke.ok`
- **Purpose/Symbols:** First line valid alias chaining, second line tokenizes into `ERROR <*>`.
- **Deps/Integration/Risks/Study:** Lexer/parser interaction test for continuation misuse.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test5.in`
- **Purpose/Symbols:** Empty string member in alias and empty quoted user in rule.
- **Deps/Integration/Risks/Study:** Negative grammar test to reject empty principals.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test5.json.ok`
- **Purpose/Symbols:** Empty JSON expected.
- **Deps/Integration/Risks/Study:** Prevents invalid empty identifiers from being serialized.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test5.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Ensures invalid entries do not reach LDAP artifacts.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test5.out.ok`
- **Purpose/Symbols:** No parse-success output.
- **Deps/Integration/Risks/Study:** Guards parser against accepting zero-length names.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test5.toke.ok`
- **Purpose/Symbols:** Token stream includes `BEGINSTR ENDSTR` followed by error markers.
- **Deps/Integration/Risks/Study:** Lexer proves empty string tokenization is recognized then rejected semantically.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test6.in`
- **Purpose/Symbols:** Numeric uid/gid syntax (`#123`, `#0`, `%#0`) in Defaults, users, runas.
- **Deps/Integration/Risks/Study:** Tests numeric identity parsing in multiple grammar contexts and quoted/unquoted forms.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test6.json.ok`
- **Purpose/Symbols:** JSON uses `userid`/`usergid` typed fields; runas group remains textual `#0`.
- **Deps/Integration/Risks/Study:** Important type-mapping check for numeric IDs.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test6.ldif.ok`
- **Purpose/Symbols:** Shows unsupported Defaults translation comments; role entries for numeric users/groups with escaped `cn`.
- **Deps/Integration/Risks/Study:** Converter limitation + escaping behavior in LDAP DN fields.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test6.ldif2sudo.ok`
- **Purpose/Symbols:** Round-trip groups multiple roles into compact lines for `#0` and `%#0`.
- **Deps/Integration/Risks/Study:** Study note: role merging may alter original line granularity.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test6.out.ok`
- **Purpose/Symbols:** `Parses OK` and normalized numeric identity lines.
- **Deps/Integration/Risks/Study:** Acceptance check for numeric principal parser paths.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test6.toke.ok`
- **Purpose/Symbols:** Token coverage for numeric IDs in Defaults and command specs.
- **Deps/Integration/Risks/Study:** Lexer reference for `#`-prefixed identity tokens.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test7.in`
- **Purpose/Symbols:** Invalid minimal `%`, `%:`, `+` group/netgroup forms, quoted and unquoted.
- **Deps/Integration/Risks/Study:** Negative tests for rejecting incomplete group/netgroup identifiers.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test7.json.ok`
- **Purpose/Symbols:** Empty JSON expected.
- **Deps/Integration/Risks/Study:** Confirms invalid alias members don’t leak into AST.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test7.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** Converter should remain silent on malformed aliases.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test7.out.ok`
- **Purpose/Symbols:** No success output.
- **Deps/Integration/Risks/Study:** Ensures strict syntax enforcement for group markers.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test7.toke.ok`
- **Purpose/Symbols:** Token stream explicitly marks each invalid member with `ERROR <*>`.
- **Deps/Integration/Risks/Study:** Lexer/grammar oracle for malformed group tokens.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test8.in`
- **Purpose/Symbols:** Quoted string handling: escaped newline in string vs illegal raw newline inside string.
- **Deps/Integration/Risks/Study:** Tests multi-line string folding and error on unterminated quote.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test8.json.ok`
- **Purpose/Symbols:** Empty JSON expected due to trailing invalid alias.
- **Deps/Integration/Risks/Study:** Confirms parse failure despite earlier valid lines.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test8.ldif.ok`
- **Purpose/Symbols:** Empty LDIF expected.
- **Deps/Integration/Risks/Study:** No conversion output when file contains fatal quote error.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test8.out.ok`
- **Purpose/Symbols:** Partial printed aliases for valid prefix before error.
- **Deps/Integration/Risks/Study:** Shows parser recovery/printing behavior under quote errors.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test8.toke.ok`
- **Purpose/Symbols:** Demonstrates string token composition (`STRBODY STRBODY`) and error on unterminated string.
- **Deps/Integration/Risks/Study:** Essential lexer regression target for quote-state transitions.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test9.in`
- **Purpose/Symbols:** Empty file baseline (second empty-input case).
- **Deps/Integration/Risks/Study:** Redundant sanity coverage for harness paths expecting input files.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test9.json.ok`
- **Purpose/Symbols:** Empty expected JSON.
- **Deps/Integration/Risks/Study:** Confirms no default object emission on empty parse.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test9.ldif.ok`
- **Purpose/Symbols:** Empty expected LDIF.
- **Deps/Integration/Risks/Study:** No LDAP output for no-policy input.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test9.out.ok`
- **Purpose/Symbols:** `Parses OK` with no body.
- **Deps/Integration/Risks/Study:** Acceptance baseline for empty file parse path.

## `sources/base-system/sudo/plugins/sudoers/regress/sudoers/test9.toke.ok`
- **Purpose/Symbols:** Empty token oracle.
- **Deps/Integration/Risks/Study:** Lexer EOF baseline, useful for harness consistency checks.

