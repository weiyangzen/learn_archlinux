# Research: sources/base-system/shadow/tests/su/03/su_run_command06.test

Source group: `group-006944-542f922013a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/03/su_run_command01.test`
- **Purpose:** Baseline `su myuser -c 'ls config'` execution test; verifies command dispatch to target user.
- **Key symbols/config:** `set -e`, `save_config/change_config/restore_config`, failure `trap`, `log_start/log_status`, output files `tmp/out` and `tmp/err`.
- **Dependencies:** `/bin/su`, shared harness `../../common/config.sh` and `../../common/log.sh`, expected fixture `data/ls.out`.
- **Integration role:** Canonical “run command with `-c`” behavior check in the `su/03` matrix.
- **Risks:** Depends on deterministic `ls config` output and test fixture accuracy; locale/filesystem ordering can affect output.
- **Study notes:** Uses strict stderr emptiness check via `wc -c`, and prints captured streams for diagnostics.

## `sources/base-system/shadow/tests/su/03/su_run_command02.test`
- **Purpose:** Validates `su -- myuser -c 'ls config'` parsing with explicit `--`.
- **Key symbols/config:** Same harness lifecycle (`save/change/restore`, `trap`) and diff against `data/ls.out`.
- **Dependencies:** Same as 01 plus option-parser behavior in `su`.
- **Integration role:** Confirms end-of-options marker before username does not break `-c` handling.
- **Risks:** Parser behavior may vary across implementations; this test assumes shadow `su` semantics.
- **Study notes:** No verbose diagnostics beyond checks, so failures rely on diff/error output.

## `sources/base-system/shadow/tests/su/03/su_run_command03.test`
- **Purpose:** Checks `su myuser -- -c 'ls config'` where `--` appears after user.
- **Key symbols/config:** Standard trap/log/setup and `diff -au data/ls.out tmp/out`.
- **Dependencies:** `su` argument parser, harness scripts, fixture file.
- **Integration role:** Ensures post-user `--` still permits command option delivery to `su` as intended by this suite.
- **Risks:** Ambiguous CLI forms are implementation-sensitive; portability risk outside this test target.
- **Study notes:** Same stderr-empty assertion pattern as prior tests.

## `sources/base-system/shadow/tests/su/03/su_run_command04.test`
- **Purpose:** Validates classic ordering `su -c 'ls config' myuser`.
- **Key symbols/config:** Shared setup + stdout fixture comparison.
- **Dependencies:** `/bin/su`, common test libs, fixture file.
- **Integration role:** Covers common user-last syntax and compares to alternate orderings.
- **Risks:** Output fixture dependence; assumes target user/environment prepared by shared config helpers.
- **Study notes:** Minimal diagnostic output; primarily pass/fail assertions.

## `sources/base-system/shadow/tests/su/03/su_run_command05.test`
- **Purpose:** Tests `su -c 'ls config' -- myuser` variant (with explicit separator before user).
- **Key symbols/config:** Standard harness flow and output/stderr checks.
- **Dependencies:** Same harness + `su` option parsing.
- **Integration role:** Confirms equivalent behavior between `myuser` and `-- myuser` forms.
- **Risks:** CLI compatibility differences if option parsing changes.
- **Study notes:** Keeps expected behavior identical to tests 01/02/04 (`data/ls.out`, empty stderr).

## `sources/base-system/shadow/tests/su/03/su_run_command06.test`
- **Purpose:** Verifies working directory for `su myuser -c pwd` (non-login mode).
- **Key symbols/config:** `case` pattern `*/su/03` on `tmp/out`; stderr must be empty.
- **Dependencies:** `su`, harness scripts, shell builtins (`case`, `cat`).
- **Integration role:** Establishes that non-login `su` keeps current working directory.
- **Risks:** Path assertion assumes test location suffix `su/03`; brittle if directory layout changes.
- **Study notes:** Failure message prints actual vs expected directory suffix for quick triage.

## `sources/base-system/shadow/tests/su/03/su_run_command07.test`
- **Purpose:** Checks login-shell form `su - myuser -c pwd` changes cwd to `/home`.
- **Key symbols/config:** `case "$(cat tmp/out)" in /home)`.
- **Dependencies:** `su` login behavior and environment/home setup from shared config.
- **Integration role:** Distinguishes login mode (`-`) from non-login cwd behavior.
- **Risks:** Hardcoded `/home` expectation may fail on systems using different home paths.
- **Study notes:** Strongly environment-coupled test; useful to map intended fixture user home.

## `sources/base-system/shadow/tests/su/03/su_run_command08.test`
- **Purpose:** Same cwd-login assertion using `su - -- myuser -c pwd`.
- **Key symbols/config:** Login flag plus `--` separator before username.
- **Dependencies:** `su` parser for combined login + separator syntax.
- **Integration role:** Ensures parser normalization: `- -- myuser` behaves like `- myuser`.
- **Risks:** Nonstandard argument shape may vary in other `su` implementations.
- **Study notes:** Mirrors 07 expectations exactly (`/home`, empty stderr).

## `sources/base-system/shadow/tests/su/03/su_run_command09.test`
- **Purpose:** Tests `su - myuser -- -c pwd` cwd behavior in login mode.
- **Key symbols/config:** Login flag with separator after username.
- **Dependencies:** Option parsing + login cwd resolution.
- **Integration role:** Adds another position variant for `--` while preserving login semantics.
- **Risks:** Ambiguous token ordering increases parser-compatibility risk.
- **Study notes:** Same `/home` assertion indicates expected semantic equivalence.

## `sources/base-system/shadow/tests/su/03/su_run_command10.test`
- **Purpose:** Validates `su -l myuser -c pwd` (`-l` login alias) cwd behavior.
- **Key symbols/config:** Uses `-l` instead of bare `-`; checks for `/home`.
- **Dependencies:** `su` support for `-l`.
- **Integration role:** Confirms `-l` is equivalent to login-shell `-` for cwd.
- **Risks:** Alias behavior can diverge if option handling regresses.
- **Study notes:** Useful pair with 07 to ensure both login spellings remain consistent.

## `sources/base-system/shadow/tests/su/03/su_run_command11.test`
- **Purpose:** Verifies long option login form `su --login -- myuser -c pwd`.
- **Key symbols/config:** `--login` plus explicit `--` separator, `/home` expectation.
- **Dependencies:** GNU-style long-option parsing in `su`.
- **Integration role:** Completes login option coverage across short/long forms.
- **Risks:** Long-option support may be build/config dependent.
- **Study notes:** Confirms parser accepts layered separators without changing behavior.

## `sources/base-system/shadow/tests/su/03/su_run_command12.test`
- **Purpose:** Tests `su -l myuser -- -c pwd` with separator after user under login mode.
- **Key symbols/config:** `-l` + post-user `--`; cwd must be `/home`.
- **Dependencies:** `su` parser, home-directory setup.
- **Integration role:** Reinforces login behavior invariance across argument permutations.
- **Risks:** Depends on nuanced parser precedence around `-c` and `--`.
- **Study notes:** Same assertion profile as other login cwd tests.

## `sources/base-system/shadow/tests/su/03/su_run_command13.test`
- **Purpose:** Checks `su -p -c pwd -- - myuser` where preserve-env interacts with login token.
- **Key symbols/config:** `export SHELL=/bin/sh`, flags `-p` and `-`, expected cwd `*/su/03` (not `/home`), richer stderr failure print.
- **Dependencies:** `su` support for `-p` preserve environment, shell selection behavior.
- **Integration role:** Critical precedence test: preserve mode should keep current cwd despite login indicator.
- **Risks:** Behavior may differ across `su` variants and PAM/session configs; strong coupling to shell/env handling.
- **Study notes:** Good target for regression around option-order precedence and env-preservation semantics.

## `sources/base-system/shadow/tests/su/03/su_run_command14.test`
- **Purpose:** Similar to 13 using `su -p -c pwd - myuser` (no `--`).
- **Key symbols/config:** `SHELL=/bin/sh`, expects cwd suffix `*/su/03`, stderr empty.
- **Dependencies:** `su` parser and preserve-env/login precedence.
- **Integration role:** Verifies same semantic result without explicit separator token.
- **Risks:** More parser ambiguity than separated form; can detect subtle parsing regressions.
- **Study notes:** Companion test to 13 for `--` sensitivity.

## `sources/base-system/shadow/tests/su/03/su_run_command15.test`
- **Purpose:** Tests reordered flags `su -c pwd -p - myuser`.
- **Key symbols/config:** Same cwd expectation (`*/su/03`), plus explicit stdout/stderr diagnostic dump.
- **Dependencies:** `su` option reordering behavior with mixed flags.
- **Integration role:** Ensures parser is order-robust for `-c`, `-p`, and login marker.
- **Risks:** Option-order bugs are common; this test is valuable for command-line parser refactors.
- **Study notes:** Diagnostic prints make this one easier to debug than neighboring tests.

## `sources/base-system/shadow/tests/su/03/su_run_command16.test`
- **Purpose:** Validates `su -c pwd - -p myuser` (login marker before `-p`) still preserves cwd.
- **Key symbols/config:** `SHELL=/bin/sh`; expects `*/su/03`.
- **Dependencies:** Parser precedence when login marker and preserve-env are interleaved.
- **Integration role:** Expands permutation coverage of flags impacting cwd/session setup.
- **Risks:** Could be sensitive to whether parser stops option scanning at standalone `-`.
- **Study notes:** Important edge-case form for CLI grammar stability.

## `sources/base-system/shadow/tests/su/03/su_run_command17.test`
- **Purpose:** Checks trailing preserve flag form `su -c pwd - myuser -p`.
- **Key symbols/config:** `SHELL=/bin/sh`, expected cwd `*/su/03`, empty stderr.
- **Dependencies:** Parser acceptance of option-like token after username.
- **Integration role:** Final permutation in this group; stresses user/option boundary handling.
- **Risks:** Some parsers treat post-user tokens as command args, so portability is low.
- **Study notes:** High-value regression probe for “late option” handling and parse disambiguation across releases.

