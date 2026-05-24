# Research: sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test10.out.ok

Source group: `group-008368-77e3b708f984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/sudoers`
- **Purpose:** Canonical, feature-rich sudoers sample used as primary input fixture for filter/expand/prune/round-trip tests.
- **Key symbols/config:** `Defaults` with all binding types (`global`, `>runas`, `:user`, `@host`, `!cmnd`), aliases (`User_Alias`, `Runas_Alias`, `Host_Alias`, `Cmnd_Alias`), negation (`!SERVERS`, `!SU`, `!SHELLS`), digest command (`sha224:...`), directory commands (`/usr/oper/bin/`), escaped comma in mount options.
- **Dependencies/integration:** Parsed by `cvtsudoers` under many option combinations; drives expected outputs in `test1..19` and conversion scenarios.
- **Risks/study notes:** Highly order/format sensitive; exercises edge parsing (regex-like args, negated commands, alias references) where serializer stability and alias retention semantics matter.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/sudoers.defs`
- **Purpose:** Compact fixture focused on Defaults+alias interactions (without privilege specs).
- **Key symbols/config:** Mixed-case `Defaults>ROOT`, scoped defaults by user/host/command, alias sets for all alias types.
- **Dependencies/integration:** Used by `test11..14` to validate defaults-type filtering and alias pruning behavior.
- **Risks/study notes:** Case handling (`ROOT` vs `root`) and whether alias declarations survive filtering are key regression points.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/sudoers1`
- **Purpose:** Baseline modern sudoers template variant used in merge tests.
- **Key symbols/config:** `Host_Alias WEBSERVERS=www1..www3`, `Defaults secure_path=...`, `Defaults log_output` plus command-specific negations, minimal privileges (`root`, `ALL /usr/bin/id`).
- **Dependencies/integration:** Input to merge tests (`test34+`) with host-bound file syntax (`host:file`).
- **Risks/study notes:** Merge conflict resolution around aliases/defaults is sensitive to naming and host binding.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/sudoers2`
- **Purpose:** Variant of `sudoers1` introducing alias-content conflict.
- **Key symbols/config:** `WEBSERVERS` includes `www4` (vs `www3` baseline); same defaults/logging block.
- **Dependencies/integration:** Used in merge conflict normalization tests (`test34..37`).
- **Risks/study notes:** Conflicting alias definitions should be renamed or split deterministically during merge.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/sudoers3`
- **Purpose:** Alternate fixture with renamed host alias and logging disabled comments.
- **Key symbols/config:** `Host_Alias WEBSERVERS_1=www1,www2,www3,www5`; `Defaults log_output` lines commented out.
- **Dependencies/integration:** Used in merge tests to check host-scoped defaults synthesis (`test34,35,38`).
- **Risks/study notes:** Distinguishes active config from comments; ensures merge doesn’t import commented defaults.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/sudoers4`
- **Purpose:** `sudoers3`-like fixture differing in `secure_path`.
- **Key symbols/config:** `secure_path` prepends `/opt/sudo/bin`.
- **Dependencies/integration:** Paired with `sudoers3` in `test38` for conflicting default resolution under host binding.
- **Risks/study notes:** Verifies conflict splits into host-specific `Defaults@host` instead of lossy overwrite.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test1.out.ok`
- **Purpose:** Golden output for user+host filtering without alias expansion.
- **Key symbols/config:** Retains relevant `Defaults`, preserves alias declarations (`CDROM`, `FULLTIMERS`, `PAGERS`), emits filtered privileges.
- **Dependencies/integration:** Compared against `test1.sh` output.
- **Risks/study notes:** Confirms filter retains supporting aliases and preserves escaped mount syntax wrapping.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test1.sh`
- **Purpose:** Executes filter test for `user=millert,host=hercules`.
- **Key symbols/config:** `-f sudoers -m user=...,host=...`.
- **Dependencies/integration:** Depends on `$CVTSUDOERS`, `$TESTDIR/sudoers`; baseline of filter semantics.
- **Risks/study notes:** No explicit failure guard; harness must diff stdout externally.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test10.out.ok`
- **Purpose:** Golden output for command-defaults-only filtering.
- **Key symbols/config:** Single line `Defaults!PAGERS noexec`.
- **Dependencies/integration:** Expected for `test10.sh`.
- **Risks/study notes:** Minimal output ensures suppression flags and defaults-type selector interact correctly.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test10.sh`
- **Purpose:** Filters by defaults type `command` while suppressing aliases/privileges.
- **Key symbols/config:** `-s aliases,privileges -d command`.
- **Dependencies/integration:** Uses `sudoers` fixture.
- **Risks/study notes:** Validates suppression pipeline before formatting.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test11.out.ok`
- **Purpose:** Expected output when filtering command defaults from `sudoers.defs`.
- **Key symbols/config:** Keeps `Defaults!PAGERS` and only aliases still referenced/relevant.
- **Dependencies/integration:** Validates alias-pruning logic tied to defaults filtering.
- **Risks/study notes:** Mis-pruning could drop needed aliases or keep dead ones.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test11.sh`
- **Purpose:** Runs command-default filter on defs fixture.
- **Key symbols/config:** `-d command $TESTDIR/sudoers.defs`.
- **Dependencies/integration:** Pair with `test11.out.ok`.
- **Risks/study notes:** Comment says aliases removed; output demonstrates selective retention, so “removed” means “unneeded removed”.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test12.out.ok`
- **Purpose:** Golden output for user-default filtering.
- **Key symbols/config:** `Defaults:FULLTIMERS`, `Defaults:millert`, plus supporting aliases.
- **Dependencies/integration:** Output target for `test12.sh`.
- **Risks/study notes:** Checks alias expansion/pruning boundary for user-scoped defaults.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test12.sh`
- **Purpose:** Executes user-default filter.
- **Key symbols/config:** `-d user`.
- **Dependencies/integration:** Uses `sudoers.defs`.
- **Risks/study notes:** Regression surface for user alias dependency tracking.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test13.out.ok`
- **Purpose:** Expected host-default filtering output.
- **Key symbols/config:** `Defaults@SERVERS ...` and necessary `SERVERS` alias retained.
- **Dependencies/integration:** Paired with `test13.sh`.
- **Risks/study notes:** Host alias retention is essential; dropping it would produce invalid output.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test13.sh`
- **Purpose:** Runs host-default type filter.
- **Key symbols/config:** `-d host`.
- **Dependencies/integration:** Uses `sudoers.defs`.
- **Risks/study notes:** Verifies scoped-default filter classification.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test14.out.ok`
- **Purpose:** Expected runas-default filtering output.
- **Key symbols/config:** `Defaults>ROOT !set_logname` and retained `Runas_Alias ROOT`.
- **Dependencies/integration:** Target for `test14.sh`.
- **Risks/study notes:** Case normalization and runas alias dependency are tested together.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test14.sh`
- **Purpose:** Runs runas-default filter on defs fixture.
- **Key symbols/config:** `-d runas`.
- **Dependencies/integration:** Pair with `.out.ok`.
- **Risks/study notes:** Ensures parser classifies `Defaults>...` correctly.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test15.out.ok`
- **Purpose:** Golden output for prune+user filter from inline sudoers text.
- **Key symbols/config:** Only `user1` remains in user list.
- **Dependencies/integration:** Expected for `test15.sh`.
- **Risks/study notes:** Validates list element pruning, not whole rule deletion.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test15.sh`
- **Purpose:** Tests pruning with `user=user1`.
- **Key symbols/config:** `-p -m user=user1` with heredoc input.
- **Dependencies/integration:** No fixture file needed.
- **Risks/study notes:** Confirms parser/pruner handles mixed users and groups in one spec.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test16.out.ok`
- **Purpose:** Golden output for simultaneous user+host pruning.
- **Key symbols/config:** Reduced to `user2 host2 = ALL`.
- **Dependencies/integration:** Target for `test16.sh`.
- **Risks/study notes:** Demonstrates conjunctive filter behavior.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test16.sh`
- **Purpose:** Tests `-p -m user=user2,host=host2`.
- **Key symbols/config:** Inline mixed principal/host rule.
- **Dependencies/integration:** Uses heredoc.
- **Risks/study notes:** Confirms host list pruning symmetry with user list pruning.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test17.out.ok`
- **Purpose:** Golden output for group+host pruning.
- **Key symbols/config:** `%group1 host1 = ALL`.
- **Dependencies/integration:** Expected from `test17.sh`.
- **Risks/study notes:** Group filter path distinct from user filter path.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test17.sh`
- **Purpose:** Executes prune filter by Unix group and host.
- **Key symbols/config:** `-m group=group1,host=host1`.
- **Dependencies/integration:** Inline sudoers.
- **Risks/study notes:** Exercises `%group` selector parsing.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test18.out.ok`
- **Purpose:** Expected output when host filter misses but rule has `ALL`.
- **Key symbols/config:** `%group1 ALL = ALL` preserved.
- **Dependencies/integration:** Output for `test18.sh`.
- **Risks/study notes:** Confirms wildcard host matching semantics during filtering.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test18.sh`
- **Purpose:** Tests group filter with unmatched concrete host against `ALL` host spec.
- **Key symbols/config:** `-m group=group1,host=somehost`.
- **Dependencies/integration:** Inline input.
- **Risks/study notes:** Prevents over-pruning when wildcard host should match.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test19.out.ok`
- **Purpose:** Golden output for prune with alias-name matches (`user=FULLTIMERS,host=SERVERS`).
- **Key symbols/config:** Keeps alias definitions unchanged; emits `FULLTIMERS ALL = NOPASSWD: ALL`.
- **Dependencies/integration:** Expected for `test19.sh`.
- **Risks/study notes:** Explicitly verifies alias contents are not pruned when matching by alias token.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test19.sh`
- **Purpose:** Tests prune behavior with alias-based match values.
- **Key symbols/config:** `-p -m user=FULLTIMERS,host=SERVERS`.
- **Dependencies/integration:** Uses main `sudoers` fixture.
- **Risks/study notes:** Ensures matcher distinguishes alias symbol vs expanded members.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test2.out.ok`
- **Purpose:** Golden output for same filter as test1 but with alias expansion enabled.
- **Key symbols/config:** Expanded defaults bindings/lists (`FULLTIMERS` expanded to explicit users; `PAGERS` expanded to explicit commands).
- **Dependencies/integration:** Expected for `test2.sh`.
- **Risks/study notes:** Expansion must preserve semantics and escaping during line wrap.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test2.sh`
- **Purpose:** Runs user+host filter with `-e` alias expansion.
- **Key symbols/config:** `-e -m user=millert,host=hercules`.
- **Dependencies/integration:** Uses primary fixture.
- **Risks/study notes:** Good baseline for “expanded vs symbolic” output differences.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test20.conf`
- **Purpose:** Config-file driven cvtsudoers invocation settings.
- **Key symbols/config:** `defaults=global`, `expand_aliases=yes`, `match=user=user2`, `prune_matches=yes`, `input/output_format=sudoers`.
- **Dependencies/integration:** Consumed by `test20.sh`.
- **Risks/study notes:** Tests config parser and precedence versus CLI defaults.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test20.out.ok`
- **Purpose:** Expected result of config-driven alias expansion + prune.
- **Key symbols/config:** Single rule `user2 ALL = /usr/bin/id`.
- **Dependencies/integration:** Verifies `test20.conf` behavior.
- **Risks/study notes:** Confirms alias-to-member rewrite before pruning.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test20.sh`
- **Purpose:** Executes config file test with heredoc input.
- **Key symbols/config:** `-c $TESTDIR/test20.conf`.
- **Dependencies/integration:** Input defines `Defaults:SOMEUSERS` and `User_Alias SOMEUSERS`.
- **Risks/study notes:** Ensures defaults tied to pruned-out entities don’t leak.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test21.conf`
- **Purpose:** Config for sudoers→LDIF conversion with custom ordering.
- **Key symbols/config:** `order_start=1000`, `order_increment=10`, `suppress=defaults`, `sudoers_base=...`.
- **Dependencies/integration:** Used by `test21.sh`.
- **Risks/study notes:** Order arithmetic and suppression behavior are critical LDAP interop aspects.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test21.out.ok`
- **Purpose:** Expected LDIF output using config-based order and suppression.
- **Key symbols/config:** Two role entries with `sudoOrder: 1000/1010`; includes empty `sudoRunAsUser:` for `(:)` input.
- **Dependencies/integration:** Golden for `test21.sh`.
- **Risks/study notes:** Empty runas serialization is subtle and schema-sensitive.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test21.sh`
- **Purpose:** Runs config-driven sudoers→LDIF conversion.
- **Key symbols/config:** `-c test21.conf` with heredoc policies.
- **Dependencies/integration:** Exercises parsing of runas tuple forms `(:)` and `(ALL:ALL)`.
- **Risks/study notes:** Regression risk in runas normalization and order generation.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test22.out.ok`
- **Purpose:** Expected output after LDIF base DN filtering.
- **Key symbols/config:** Keeps only entries under `ou=SUDOers,dc=sudo,dc=ws`; recomputed `sudoOrder` as 10/20.
- **Dependencies/integration:** Golden for `test22.sh`.
- **Risks/study notes:** Confirms non-sudoRole and out-of-base entries are ignored.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test22.sh`
- **Purpose:** Tests LDAP base filtering from mixed LDIF tree.
- **Key symbols/config:** `-i ldif -b ... -I 10 -O 10`.
- **Dependencies/integration:** Uses heredoc with organizational and role entries.
- **Risks/study notes:** Verifies ordering override and subtree selection.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test23.out.ok`
- **Purpose:** Canonical sudoers used for round-trip sudoers→LDIF→sudoers validation.
- **Key symbols/config:** Netgroups (`+admins`), network hosts, digest command, sudoedit command, preserved ordering.
- **Dependencies/integration:** First stage input for `test23.sh`.
- **Risks/study notes:** Round-trip must preserve semantics despite format transformations.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test23.sh`
- **Purpose:** Pipelines conversion sudoers→LDIF then LDIF→sudoers.
- **Key symbols/config:** `-b ... | -i LDIF -f sudoers | grep -v '^#'`.
- **Dependencies/integration:** Uses `test23.out.ok` as source fixture.
- **Risks/study notes:** `grep -v '^#'` intentionally ignores comment churn; semantic diff focus.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test24.out.ok`
- **Purpose:** LDIF fixture/output for reverse round-trip LDIF→sudoers→LDIF.
- **Key symbols/config:** Escaped DN `cn=\+admins`, split multi-valued `sudoHost`/`sudoCommand`, sequential `sudoOrder`.
- **Dependencies/integration:** Consumed by `test24.sh`.
- **Risks/study notes:** DN escaping and command digest formatting are high-risk serialization points.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test24.sh`
- **Purpose:** Round-trip in opposite direction to test23.
- **Key symbols/config:** `-i LDIF -f sudoers ... | -b ...`.
- **Dependencies/integration:** Uses `test24.out.ok` as LDIF input.
- **Risks/study notes:** Detects non-idempotence in parser/serializer pair.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test25.out.ok`
- **Purpose:** Expected output validating LDIF base64 decoding support.
- **Key symbols/config:** Decoded entries identical to plain-text variant with orders 10/20.
- **Dependencies/integration:** Golden for `test25.sh`.
- **Risks/study notes:** Base64 decode must tolerate legal whitespace and preserve attributes.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test25.sh`
- **Purpose:** Tests parsing of base64-encoded LDIF `dn::` and `sudoOption::`.
- **Key symbols/config:** Provides encoded attributes, base filter, ordering options.
- **Dependencies/integration:** Uses heredoc encoded records.
- **Risks/study notes:** Covers RFC-style encoded values and spacing variance.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test26.err.ok`
- **Purpose:** Expected stderr for invalid base64 LDIF attributes.
- **Key symbols/config:** Three `invalid LDIF attribute` diagnostics with malformed payloads.
- **Dependencies/integration:** Compared with stderr from `test26.sh`.
- **Risks/study notes:** Exact error text stability matters for regression harness.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test26.out.ok`
- **Purpose:** Expected stdout is empty when LDIF decode fails.
- **Key symbols/config:** Empty file sentinel.
- **Dependencies/integration:** Pair with `test26.sh`.
- **Risks/study notes:** Ensures parser aborts without partial output on malformed input.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test26.sh`
- **Purpose:** Negative test for invalid base64 attributes plus non-zero exit requirement.
- **Key symbols/config:** Malformed `sudoOption::` and `dn::`; explicit exit check block.
- **Dependencies/integration:** Uses heredoc; relies on shell `$?`.
- **Risks/study notes:** Guards against silent acceptance and partial parse vulnerabilities.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test27.out.ok`
- **Purpose:** Expected LDIF with base64 encoding for non-safe UTF-8 strings.
- **Key symbols/config:** `dn::` and `sudoOption::` encoded due to `©` and `¡`.
- **Dependencies/integration:** Golden for `test27.sh`.
- **Risks/study notes:** Validates encoder path, not just decoder.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test27.sh`
- **Purpose:** Tests automatic base64 encoding on LDIF output for unsafe chars.
- **Key symbols/config:** `-b "ou=SUDOers©,..."` and `Defaults badpass_message="Bad password¡"`.
- **Dependencies/integration:** Sudoers input via heredoc.
- **Risks/study notes:** Unicode handling and charset preservation are critical.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test28.out.ok`
- **Purpose:** Expected sudoers ordering derived from LDAP `sudoOrder`.
- **Key symbols/config:** Comment headers `# sudoRole ...`; role order `millert` before `root` before `%wheel`.
- **Dependencies/integration:** Golden for `test28.sh`.
- **Risks/study notes:** Stable ordering is necessary for deterministic policy files.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test28.sh`
- **Purpose:** Converts LDIF to sudoers to verify `sudoOrder` sort behavior.
- **Key symbols/config:** Includes defaults role + three privilege roles with orders 5/10/20.
- **Dependencies/integration:** Base-filtered LDIF heredoc input.
- **Risks/study notes:** Tie/absence behavior not covered here; only ordered distinct values.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test29.out.ok`
- **Purpose:** Expected merge of two LDAP roles with same effective sudoUser and command set.
- **Key symbols/config:** Combined line `ALL, NOPASSWD: ALL` under comment listing both role CNs.
- **Dependencies/integration:** Golden for `test29.sh`.
- **Risks/study notes:** Demonstrates consolidation semantics across distinct LDAP entries.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test29.sh`
- **Purpose:** Tests conversion where two sudoRole objects target same principal with different options.
- **Key symbols/config:** `millert` and `millert2` CNs, both `sudoUser: millert`, different `sudoOrder` and `sudoOption`.
- **Dependencies/integration:** LDIF heredoc to sudoers.
- **Risks/study notes:** Consolidation ordering and option precedence are potential ambiguity points.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test3.out.ok`
- **Purpose:** Golden output for group+host filtering without alias expansion.
- **Key symbols/config:** Retains only relevant defaults, `Cmnd_Alias PAGERS`, and `%wheel` rule.
- **Dependencies/integration:** Expected for `test3.sh`.
- **Risks/study notes:** Ensures group filter keeps command-default dependencies.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test3.sh`
- **Purpose:** Executes filter by `group=wheel,host=blackhole`.
- **Key symbols/config:** `-m group=wheel,host=blackhole`.
- **Dependencies/integration:** Uses main sudoers fixture.
- **Risks/study notes:** Host likely unmatched except global/ALL paths; checks wildcard handling.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test30.out.ok`
- **Purpose:** JSON golden output verifying alias expansion in JSON backend.
- **Key symbols/config:** Expanded `User_List` and `Commands`, including `negated:true` for `!CMDB`.
- **Dependencies/integration:** Expected for bug-regression `test30.sh`.
- **Risks/study notes:** JSON schema fidelity for negation is key interoperability point.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test30.sh`
- **Purpose:** Regression for bug 853 around alias expansion to JSON.
- **Key symbols/config:** `-e -f json`; defines command/user aliases then uses them in rule.
- **Dependencies/integration:** Self-contained heredoc.
- **Risks/study notes:** Catches incomplete expansion or negation loss during JSON conversion.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test31.conf`
- **Purpose:** Config variant adding `order_padding`.
- **Key symbols/config:** `order_start=1000`, `order_increment=5`, `order_padding=2`.
- **Dependencies/integration:** Used by `test31.sh`.
- **Risks/study notes:** Padding changes numeric scaling of `sudoOrder`; easy off-by-factor bug area.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test31.out.ok`
- **Purpose:** Expected LDIF with padded ordering math.
- **Key symbols/config:** `sudoOrder: 100000` and `100005`.
- **Dependencies/integration:** Golden for `test31.sh`.
- **Risks/study notes:** Confirms interpretation of padding as decimal-place shift, not string format only.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test31.sh`
- **Purpose:** Runs config test validating order padding behavior.
- **Key symbols/config:** `-c test31.conf`.
- **Dependencies/integration:** Same heredoc input style as test21.
- **Risks/study notes:** Helps differentiate `order_padding` from `order_increment`.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test32.err.ok`
- **Purpose:** Expected error when padded ordering space overflows configured limit.
- **Key symbols/config:** `too many sudoers entries, maximum 10`.
- **Dependencies/integration:** stderr oracle for `test32.sh`.
- **Risks/study notes:** Enforces guardrails preventing duplicate/overflow `sudoOrder` values.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test32.out.ok`
- **Purpose:** Partial LDIF output produced before overflow error condition.
- **Key symbols/config:** Entries `user0`..`user10`; `sudoOrder` absent on final overflowing entry.
- **Dependencies/integration:** stdout oracle for `test32.sh`.
- **Risks/study notes:** Confirms failure can be late and non-atomic; downstream tools must treat stderr/exit as authoritative.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test32.sh`
- **Purpose:** Stress test invalid padding via CLI (`-P 1`) with 11 entries.
- **Key symbols/config:** `-O 1000 -P 1` and 11 sudoers lines.
- **Dependencies/integration:** Uses heredoc; exits 0 regardless, implying harness inspects outputs separately.
- **Risks/study notes:** Important to validate both stdout and stderr; script alone won’t fail on parser error.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test33.out.ok`
- **Purpose:** Expected sudoers conversion of LDAP negated runas user/group lists.
- **Key symbols/config:** `millert ALL = (ALL, !bin, !root : ALL, !wheel) ALL`.
- **Dependencies/integration:** Golden for `test33.sh`.
- **Risks/study notes:** Ordering/placement of `ALL` with negations affects semantic meaning.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test33.sh`
- **Purpose:** Validates LDIF `sudoRunAsUser/Group` negation handling.
- **Key symbols/config:** Multiple runas attrs including negated values.
- **Dependencies/integration:** LDIF heredoc to sudoers conversion.
- **Risks/study notes:** Parser must merge repeated attrs into a single coherent runas tuple.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test34.out.ok`
- **Purpose:** Expected merged sudoers from three input files with mixed host binding.
- **Key symbols/config:** Three `Host_Alias` variants (`WEBSERVERS`, `_1`, `_2`), common defaults block.
- **Dependencies/integration:** Golden for `test34.sh`.
- **Risks/study notes:** Merge should retain conflicting aliases via renaming, not overwrite.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test34.sh`
- **Purpose:** Merge test: one host-bound + one global + one host-bound file.
- **Key symbols/config:** `-l /dev/null` plus args `xerxes:file1 file2 xyzzy:file3`.
- **Dependencies/integration:** Uses `sudoers1/2/3`.
- **Risks/study notes:** Argument order can influence conflict resolution and naming suffixes.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test35.out.ok`
- **Purpose:** Expected merge output where `log_output` becomes host-scoped.
- **Key symbols/config:** `Defaults@xerxes, xyzzy log_output`.
- **Dependencies/integration:** Golden for `test35.sh`.
- **Risks/study notes:** Demonstrates host-binding propagation into defaults during merge.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test35.sh`
- **Purpose:** Merge test with two host-bound files and one global.
- **Key symbols/config:** `xerxes:sudoers1 xyzzy:sudoers2 sudoers3`.
- **Dependencies/integration:** Compares with test34 permutation.
- **Risks/study notes:** Validates commutativity-like behavior under changed binding order.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test36.out.ok`
- **Purpose:** Expected merge when all files are host-bound and two are identical.
- **Key symbols/config:** Retains one `WEBSERVERS_1` alias (from sudoers2) plus defaults from sudoers1.
- **Dependencies/integration:** Golden for `test36.sh`.
- **Risks/study notes:** Deduping identical inputs must avoid duplicate aliases/policies.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test36.sh`
- **Purpose:** Merge test with three host-bound files (`sudoers1`, `sudoers2`, `sudoers2`).
- **Key symbols/config:** `xerxes`, `xyzzy`, `plugh` host labels.
- **Dependencies/integration:** Uses merge engine path.
- **Risks/study notes:** Exercises dedup + conflict handling across multiple host scopes.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test37.out.ok`
- **Purpose:** Expected output for two host-bound files differing mainly in `WEBSERVERS`.
- **Key symbols/config:** Alias conflict represented as `WEBSERVERS` + `WEBSERVERS_1`.
- **Dependencies/integration:** Golden for `test37.sh`.
- **Risks/study notes:** Ensures deterministic alias renaming in minimal-conflict scenario.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test37.sh`
- **Purpose:** Targeted merge conflict test with only two inputs.
- **Key symbols/config:** `xerxes:sudoers1 xyzzy:sudoers2`.
- **Dependencies/integration:** Simplifies merge case from test36.
- **Risks/study notes:** Good candidate for bisect when alias-merge regressions occur.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test38.out.ok`
- **Purpose:** Expected merge output for conflicting `secure_path` defaults.
- **Key symbols/config:** Split into `Defaults@xerxes secure_path=...` and `Defaults@xyzzy secure_path=...`.
- **Dependencies/integration:** Golden for `test38.sh`.
- **Risks/study notes:** Confirms host-qualified defaults are generated to preserve both values.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test38.sh`
- **Purpose:** Merge test where only secure_path differs.
- **Key symbols/config:** Inputs `xerxes:sudoers3` and `xyzzy:sudoers4`.
- **Dependencies/integration:** Exercises defaults conflict resolver.
- **Risks/study notes:** Prevents silent clobber of security-critical path settings.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test39.out.ok`
- **Purpose:** Empty stdout expectation for malformed EOF-continuation LDIF input.
- **Key symbols/config:** Blank output file.
- **Dependencies/integration:** Oracle for crash-regression `test39.sh`.
- **Risks/study notes:** Emphasizes safety over partial parsing for malformed continuation.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test39.sh`
- **Purpose:** Regression for EOF backslash handling (ASan crash fix reference).
- **Key symbols/config:** `printf 'dn: cn= Manager\\' | cvtsudoers ... -i ldif`.
- **Dependencies/integration:** Streams malformed one-line LDIF.
- **Risks/study notes:** Memory-safety regression guard (use-after-read/out-of-bounds path).

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test4.out.ok`
- **Purpose:** Golden output for group+host filtering with alias expansion.
- **Key symbols/config:** Expanded command default target list instead of `PAGERS` alias.
- **Dependencies/integration:** Expected from `test4.sh`.
- **Risks/study notes:** Checks expansion consistency between defaults and alias declarations.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test4.sh`
- **Purpose:** Same scenario as test3 with `-e`.
- **Key symbols/config:** `-e -m group=wheel,host=blackhole`.
- **Dependencies/integration:** Uses main sudoers fixture.
- **Risks/study notes:** Validates expansion path doesn’t alter filter matching.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test40.out.ok`
- **Purpose:** Expected output for command-filter + prune case tied to past UAF.
- **Key symbols/config:** Single sanitized role entry with `sudoCommand: /bin/ls`.
- **Dependencies/integration:** Golden for `test40.sh`.
- **Risks/study notes:** Ensures invalid/empty subsequent roles don’t corrupt retained result.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test40.sh`
- **Purpose:** Memory-safety regression test for command filtering on LDIF input.
- **Key symbols/config:** `-m cmd='/bin/ls' -p`; includes malformed/empty runas+command attributes.
- **Dependencies/integration:** Self-contained LDIF heredoc.
- **Risks/study notes:** Protects against use-after-free in prune/filter path.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test41.out.ok`
- **Purpose:** JSON expected output for undefined-alias behavior under `--expand-aliases`.
- **Key symbols/config:** Keeps undefined tokens literally (`CLI_USR`, `SUN_HST`) in `Binding`; `REBOT` misspelling yields command-binding token in defaults.
- **Dependencies/integration:** Golden for issue-381 regression test.
- **Risks/study notes:** Confirms robustness when alias references are unresolved instead of hard failure.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test41.sh`
- **Purpose:** Reproduces undefined alias references with JSON output and expansion enabled.
- **Key symbols/config:** Intentionally mismatched alias names (`CLI_USER` vs `CLI_USR`, `SUN_HOST` vs `SUN_HST`, `REBOOT` vs `REBOT`), `-f json -e`.
- **Dependencies/integration:** Self-contained heredoc.
- **Risks/study notes:** Critical for tolerant parsing and preventing crashes on bad admin configs.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test5.out.ok`
- **Purpose:** Golden output for `-d all` defaults filtering.
- **Key symbols/config:** Includes all five defaults scope variants from main fixture.
- **Dependencies/integration:** Expected for `test5.sh`.
- **Risks/study notes:** Baseline for comparing narrower defaults filters (`test6..10`).

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test5.sh`
- **Purpose:** Runs defaults filtering with aliases/privileges suppressed.
- **Key symbols/config:** `-s aliases,privileges -d all`.
- **Dependencies/integration:** Uses main `sudoers`.
- **Risks/study notes:** Checks category filter completeness.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test6.out.ok`
- **Purpose:** Golden output for global defaults only.
- **Key symbols/config:** `Defaults syslog=auth`.
- **Dependencies/integration:** Oracle for `test6.sh`.
- **Risks/study notes:** Ensures no scoped defaults leak into global mode.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test6.sh`
- **Purpose:** Executes `-d global` filter.
- **Key symbols/config:** `-s aliases,privileges -d global`.
- **Dependencies/integration:** Main fixture input.
- **Risks/study notes:** Simple sanity for defaults classifier.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test7.out.ok`
- **Purpose:** Golden for user-scoped defaults only.
- **Key symbols/config:** `Defaults:FULLTIMERS`, `Defaults:millert`.
- **Dependencies/integration:** Expected for `test7.sh`.
- **Risks/study notes:** Distinguishes user scope from runas/host scope.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test7.sh`
- **Purpose:** Runs `-d user` defaults filter.
- **Key symbols/config:** `-s aliases,privileges -d user`.
- **Dependencies/integration:** Uses main sudoers fixture.
- **Risks/study notes:** Detects misclassification of scoped defaults entries.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test8.out.ok`
- **Purpose:** Golden for runas-scoped defaults only.
- **Key symbols/config:** `Defaults>root !set_logname`.
- **Dependencies/integration:** Expected for `test8.sh`.
- **Risks/study notes:** Runas binding parser is distinct syntax branch (`>`).

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test8.sh`
- **Purpose:** Executes `-d runas` defaults filtering.
- **Key symbols/config:** `-s aliases,privileges -d runas`.
- **Dependencies/integration:** Main fixture.
- **Risks/study notes:** Guards runas defaults tokenization.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test9.out.ok`
- **Purpose:** Golden for host-scoped defaults only.
- **Key symbols/config:** `Defaults@SERVERS log_year, logfile=/var/log/sudo.log`.
- **Dependencies/integration:** Expected for `test9.sh`.
- **Risks/study notes:** Host alias resolution remains symbolic in this mode.

## `sources/base-system/sudo/plugins/sudoers/regress/cvtsudoers/test9.sh`
- **Purpose:** Executes `-d host` defaults filtering.
- **Key symbols/config:** `-s aliases,privileges -d host`.
- **Dependencies/integration:** Main fixture input.
- **Risks/study notes:** Completes defaults-type matrix used across tests 5–10.

