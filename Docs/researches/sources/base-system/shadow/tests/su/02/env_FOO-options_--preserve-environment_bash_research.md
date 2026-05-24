# Research: sources/base-system/shadow/tests/su/02/env_FOO-options_--preserve-environment_bash

Source group: `group-006942-99ad7efc7e12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/02/config.txt`
- **Purpose:** Test fixture notes for `su` env-behavior tests.
- **Key symbols/config:** Documents expected credentials (`rootF00barbaz`, `myuserF00barbaz`) and states `/etc/profile` is intentionally empty to avoid shell startup side effects.
- **Dependencies & integration:** External precondition consumed implicitly by all `.exp` scripts.
- **Risks & study notes:** If real system passwords, UID/GID mappings, or `/etc/profile` differ, assertions may fail for non-code reasons.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_`
- **Purpose:** Generic driver for `env_FOO` expect test matching script basename.
- **Key symbols/config:** `HOME=/root`; derives `testname`; `_bash` suffix maps to `command="-c bash"`; uses `save_config/change_config/restore_config`.
- **Dependencies & integration:** Sources `../../common/config.sh` and `../../common/log.sh`; executes `./$testname.exp`.
- **Risks & study notes:** `log_start` fallback uses `$test` (undefined, likely typo); highly duplicated harness pattern across many files.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-`
- **Purpose:** Same harness, targeting `env_FOO-options_-.exp`.
- **Key symbols/config:** Basename-driven selection; optional `_bash` behavior.
- **Dependencies & integration:** Common config/log helpers + expect script.
- **Risks & study notes:** Same `$test` typo and duplication risk.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_--login`
- **Purpose:** Same harness, runs `su --login` FOO test.
- **Key symbols/config:** Preserves/changes config via helper functions; trap restore on failure.
- **Dependencies & integration:** Shared helper scripts + `env_FOO-options_--login.exp`.
- **Risks & study notes:** Same typo/duplication concerns.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_--login.exp`
- **Purpose:** Verifies `su --login` clears arbitrary env var `FOO`.
- **Key symbols/config:** `timeout 2`; `expect_after` hard-fail; checks `id`, sets `FOO=bar`, runs `/bin/su --login ... myuser`, expects `FOO=""`.
- **Dependencies & integration:** Requires `expect`, `/bin/bash`, `/bin/su`, root shell, and fixture user `myuser` UID/GID `424242`.
- **Risks & study notes:** Brittle to prompt format, UID/GID, timeout, and platform-specific shell/env defaults.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_--login_bash`
- **Purpose:** Harness variant enabling command-shell path (`-c bash`) for `--login` test.
- **Key symbols/config:** `_bash` suffix triggers command injection.
- **Dependencies & integration:** Same common helpers + `.exp` counterpart.
- **Risks & study notes:** Same harness duplication and typo risk.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_--preserve-environment`
- **Purpose:** Harness for preserve-environment semantics test.
- **Key symbols/config:** Basename-driven `.exp`; optional `_bash` handling.
- **Dependencies & integration:** Shared helper scripts; runs corresponding expect file.
- **Risks & study notes:** Same `$test` typo risk.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_--preserve-environment.exp`
- **Purpose:** Verifies `su -m`/`--preserve-environment` keeps `FOO=bar`.
- **Key symbols/config:** Calls `/bin/su ... -m myuser`; expects post-switch `FOO="bar"`.
- **Dependencies & integration:** Needs expect runtime + root context + `myuser` fixture.
- **Risks & study notes:** Uses `-m` while filename says `--preserve-environment` (semantic alias, but easy to misread).

## `sources/base-system/shadow/tests/su/02/env_FOO-options_--preserve-environment_bash`
- **Purpose:** `_bash` harness variant for preserve-environment test.
- **Key symbols/config:** Passes `-c bash` to expect script.
- **Dependencies & integration:** Same as other harness wrappers.
- **Risks & study notes:** Same duplication/maintenance risk.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-.exp`
- **Purpose:** Verifies `su -` login mode clears `FOO`.
- **Key symbols/config:** Executes `/bin/su - ... myuser`; expects `FOO=""`.
- **Dependencies & integration:** Same fixture assumptions and expect mechanics.
- **Risks & study notes:** Login-shell behavior may vary with PAM/profile setup if fixture isolation drifts.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-_bash`
- **Purpose:** `_bash` harness wrapper for `su -` case.
- **Key symbols/config:** Basename transform strips `_bash`.
- **Dependencies & integration:** Shared helper + `.exp`.
- **Risks & study notes:** Same harness pitfalls.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-l`
- **Purpose:** Harness for `-l` alias login test.
- **Key symbols/config:** Same driver logic.
- **Dependencies & integration:** Shared helpers and `env_FOO-options_-l.exp`.
- **Risks & study notes:** Same typo/duplication issue.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-l-m`
- **Purpose:** Harness for combined `-l -m` behavior test.
- **Key symbols/config:** Same generic execution pattern.
- **Dependencies & integration:** Shared harness dependencies.
- **Risks & study notes:** Same harness risks.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-l-m.exp`
- **Purpose:** Verifies `su -l -m` preserves `FOO` despite login mode.
- **Key symbols/config:** Executes `/bin/su -l -m ... myuser`; expects `FOO="bar"`.
- **Dependencies & integration:** Expect + root + fixture account.
- **Risks & study notes:** Tests precedence between login and preserve flags; behavior is implementation-sensitive.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-l-m_bash`
- **Purpose:** `_bash` harness for `-l -m` scenario.
- **Key symbols/config:** Adds `-c bash` path.
- **Dependencies & integration:** Common harness stack.
- **Risks & study notes:** Same duplication risk.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-l.exp`
- **Purpose:** Verifies `su -l` (implemented via `su -`) clears `FOO`.
- **Key symbols/config:** Command line uses `/bin/su - ... myuser`; expects empty `FOO`.
- **Dependencies & integration:** Same expect and fixture assumptions.
- **Risks & study notes:** Name says `-l` but command uses `-` shorthand; intentional alias test.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-l_bash`
- **Purpose:** `_bash` wrapper for `-l`/`-` alias FOO test.
- **Key symbols/config:** Basename-based target selection.
- **Dependencies & integration:** Common config/log scripts and expect script.
- **Risks & study notes:** Same harness issues.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-m`
- **Purpose:** Harness for `-m` preserve-env case.
- **Key symbols/config:** Standard shared runner logic.
- **Dependencies & integration:** Shared helpers + expect file.
- **Risks & study notes:** Same typo in log message path.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-m.exp`
- **Purpose:** Verifies `su -m` preserves `FOO`.
- **Key symbols/config:** Runs `/bin/su ... -m myuser`; expects `FOO="bar"`.
- **Dependencies & integration:** Root shell/expect/user fixture.
- **Risks & study notes:** Equivalent to preserve-environment long option; duplicated test semantics.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-m_bash`
- **Purpose:** `_bash` harness for `-m` FOO test.
- **Key symbols/config:** Adds command argument for bash execution.
- **Dependencies & integration:** Shared driver dependencies.
- **Risks & study notes:** Same duplication/typo concerns.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-p`
- **Purpose:** Harness for `-p` preserve-env alias test.
- **Key symbols/config:** Same runner skeleton.
- **Dependencies & integration:** Common scripts + `.exp`.
- **Risks & study notes:** Same harness issues.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-p-`
- **Purpose:** Harness for combined `-p` and `-` case.
- **Key symbols/config:** Basename maps to `env_FOO-options_-p-.exp`.
- **Dependencies & integration:** Shared helper stack.
- **Risks & study notes:** Same runner duplication.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-p-.exp`
- **Purpose:** Verifies `su -p - myuser` preserves `FOO` even with login-style `-`.
- **Key symbols/config:** Executes `/bin/su -p ... - myuser`; expects `FOO="bar"`.
- **Dependencies & integration:** Expect, root prompt, fixture user.
- **Risks & study notes:** Flag precedence differs from pure login tests; sensitive to distro `su` semantics.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-p-_bash`
- **Purpose:** `_bash` harness for `-p -` test.
- **Key symbols/config:** `_bash` suffix path injection.
- **Dependencies & integration:** Shared harness and expect file.
- **Risks & study notes:** Same typo/duplication concerns.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-p.exp`
- **Purpose:** Verifies `-p` behavior (implemented here via `-m`) preserves `FOO`.
- **Key symbols/config:** Uses `/bin/su ... -m myuser`; expects `FOO="bar"`.
- **Dependencies & integration:** Same root/expect/fixture needs.
- **Risks & study notes:** File naming (`-p`) vs tested switch (`-m`) can confuse maintenance.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_-p_bash`
- **Purpose:** `_bash` harness for `-p` case.
- **Key symbols/config:** Standard generic wrapper.
- **Dependencies & integration:** Shared helper + expect.
- **Risks & study notes:** Same harness risks.

## `sources/base-system/shadow/tests/su/02/env_FOO-options_.exp`
- **Purpose:** Baseline: regular `su myuser` should preserve non-special `FOO`.
- **Key symbols/config:** Runs `/bin/su myuser`; expects `FOO="bar"`.
- **Dependencies & integration:** Core reference for comparison with login/preserve option cases.
- **Risks & study notes:** Assumes FOO is not sanitized by PAM/local policy.

## `sources/base-system/shadow/tests/su/02/env_FOO-options__bash`
- **Purpose:** `_bash` harness for baseline regular `su` FOO test.
- **Key symbols/config:** Strips `_bash`, passes `-c bash`.
- **Dependencies & integration:** Common harness dependencies.
- **Risks & study notes:** Same duplicated runner concerns.

## `sources/base-system/shadow/tests/su/02/env_special-options_`
- **Purpose:** Generic harness for `PATH`/special-env (`HOME USER LOGNAME SHELL`) tests for non-root target.
- **Key symbols/config:** Same wrapper logic as FOO runners.
- **Dependencies & integration:** Common config/log + paired `.exp`.
- **Risks & study notes:** Same undefined `$test` in non-`_bash` log message.

## `sources/base-system/shadow/tests/su/02/env_special-options_-l`
- **Purpose:** Harness for non-root login special-env test.
- **Key symbols/config:** Basename-driven selection.
- **Dependencies & integration:** Shared runner stack.
- **Risks & study notes:** Same harness duplication.

## `sources/base-system/shadow/tests/su/02/env_special-options_-l-p`
- **Purpose:** Harness for combined `-l` and preserve (`-p`) non-root special-env case.
- **Key symbols/config:** Standard wrapper behavior.
- **Dependencies & integration:** Calls corresponding `.exp`.
- **Risks & study notes:** Same runner risks.

## `sources/base-system/shadow/tests/su/02/env_special-options_-l-p.exp`
- **Purpose:** Tests precedence: with `-p` + login, `PATH` resets to login default, while other vars may remain caller-like.
- **Key symbols/config:** `export PATH=bar:$PATH`; runs `/bin/su -p ... -l myuser`; expects fixed user PATH and checks `HOME/USER/LOGNAME/SHELL` as root-like values.
- **Dependencies & integration:** Encodes nuanced `su` env policy for regression detection.
- **Risks & study notes:** Expected `HOME/USER/...` values are surprising and implementation-dependent; easy false failures across environments.

## `sources/base-system/shadow/tests/su/02/env_special-options_-l-p_bash`
- **Purpose:** `_bash` harness for non-root `-l -p` special-env test.
- **Key symbols/config:** Passes command override into expect.
- **Dependencies & integration:** Shared harness flow.
- **Risks & study notes:** Same duplication issue.

## `sources/base-system/shadow/tests/su/02/env_special-options_-l.exp`
- **Purpose:** Verifies login su to non-root resets PATH and sets target account identity vars.
- **Key symbols/config:** Runs `/bin/su - ... myuser`; expects user PATH and `'HOME''USER''LOGNAME''SHELL'` = `'/home/'myuser'myuser'/bin/sh'`.
- **Dependencies & integration:** Validates login-profile environment reconstruction.
- **Risks & study notes:** Hard-coded home/shell are fixture-specific and may not match real passwd entries.

## `sources/base-system/shadow/tests/su/02/env_special-options_-l_bash`
- **Purpose:** `_bash` harness for non-root login special-env case.
- **Key symbols/config:** Standard basename `_bash` transform.
- **Dependencies & integration:** Shared helpers + expect.
- **Risks & study notes:** Same harness risks.

## `sources/base-system/shadow/tests/su/02/env_special-options_-p`
- **Purpose:** Harness for non-root preserve-env special var case.
- **Key symbols/config:** Generic runner.
- **Dependencies & integration:** Shared script dependencies.
- **Risks & study notes:** Same typo/duplication concern.

## `sources/base-system/shadow/tests/su/02/env_special-options_-p.exp`
- **Purpose:** Tests `-m`/`-p` non-root switch where PATH is still sanitized/reset.
- **Key symbols/config:** Captures caller PATH via regex; runs `/bin/su ... -m myuser`; expects PATH reset plus root-like `USER/LOGNAME/SHELL`.
- **Dependencies & integration:** Guards special-case behavior where PATH is protected even when env preservation requested.
- **Risks & study notes:** Name says `-p` but command uses `-m`; assumption that PATH reset is universal may not hold in all builds.

## `sources/base-system/shadow/tests/su/02/env_special-options_-p_bash`
- **Purpose:** `_bash` harness for non-root `-p` special-env test.
- **Key symbols/config:** Same wrapper mechanics.
- **Dependencies & integration:** Common helper scripts + `.exp`.
- **Risks & study notes:** Same harness duplication.

## `sources/base-system/shadow/tests/su/02/env_special-options_.exp`
- **Purpose:** Baseline non-root regular `su` special-env behavior; PATH reset despite general env preservation.
- **Key symbols/config:** Runs `/bin/su myuser`; expects default non-root PATH and target identity vars.
- **Dependencies & integration:** Reference behavior for comparisons with option variants.
- **Risks & study notes:** Contrasts with FOO tests; highlights protected-variable whitelist/blacklist logic in `su`.

## `sources/base-system/shadow/tests/su/02/env_special-options__bash`
- **Purpose:** `_bash` harness for baseline non-root special-env test.
- **Key symbols/config:** Passes `-c bash` to expect script.
- **Dependencies & integration:** Same shared harness stack.
- **Risks & study notes:** Same runner maintenance burden.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_`
- **Purpose:** Generic harness for root-target special-env tests.
- **Key symbols/config:** Same baseline wrapper behavior.
- **Dependencies & integration:** Common scripts + root-focused expect files.
- **Risks & study notes:** Same `$test` typo and duplication.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-l`
- **Purpose:** Harness for `su -l root` special-env test.
- **Key symbols/config:** Standard runner.
- **Dependencies & integration:** Shared config/log and expect file.
- **Risks & study notes:** Same harness risks.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-l-p`
- **Purpose:** Harness for root-target combined login/preserve option case.
- **Key symbols/config:** Basename to `.exp` mapping.
- **Dependencies & integration:** Shared helper scripts.
- **Risks & study notes:** Same duplication issue.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-l-p.exp`
- **Purpose:** Verifies root login with `-p` still resets PATH to secure root default.
- **Key symbols/config:** Runs `/bin/su -p ... - root`; expects root PATH and root identity vars.
- **Dependencies & integration:** Encodes privileged-path policy for root transitions.
- **Risks & study notes:** Prompt stays `#`; `exit` returns to same-looking prompt, so state transitions rely on `id` checks only.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-l-p_bash`
- **Purpose:** `_bash` harness for root `-l -p` special-env test.
- **Key symbols/config:** Same `_bash` command injection.
- **Dependencies & integration:** Shared helper infrastructure.
- **Risks & study notes:** Same harness duplication.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-l.exp`
- **Purpose:** Verifies `su -l root` sets root login PATH and root identity vars.
- **Key symbols/config:** Runs `/bin/su ... -l root`; expects secure root PATH and `'HOME''USER''LOGNAME''SHELL'` for root.
- **Dependencies & integration:** Root-target baseline for option comparisons.
- **Risks & study notes:** Assumes `/bin/bash` root shell and fixed PATH layout.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-l_bash`
- **Purpose:** `_bash` harness for root login special-env test.
- **Key symbols/config:** Standard generic runner behavior.
- **Dependencies & integration:** Common helper scripts + expect.
- **Risks & study notes:** Same duplicated logic risk.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-p`
- **Purpose:** Harness for root preserve-env special case.
- **Key symbols/config:** Same wrapper skeleton.
- **Dependencies & integration:** Shared dependencies.
- **Risks & study notes:** Same typo in fallback log message.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-p.exp`
- **Purpose:** Tests root `-p`/`-m` behavior: PATH still reset to root secure path.
- **Key symbols/config:** Captures pre-su PATH; runs `/bin/su ... -m`; expects root PATH and root identity vars.
- **Dependencies & integration:** Validates protected PATH handling under privileged switch.
- **Risks & study notes:** Filename/option mismatch (`-p` vs `-m`) can obscure intent.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_-p_bash`
- **Purpose:** `_bash` harness for root `-p` special-env test.
- **Key symbols/config:** Adds `-c bash`.
- **Dependencies & integration:** Shared harness + expect.
- **Risks & study notes:** Same maintenance duplication.

## `sources/base-system/shadow/tests/su/02/env_special_root-options_.exp`
- **Purpose:** Baseline regular `su` to root: PATH reset and root identity vars asserted.
- **Key symbols/config:** Runs `/bin/su`; expects root PATH and root env identity tuple.
- **Dependencies & integration:** Reference case for root option variants.
- **Risks & study notes:** Hard-coded root PATH list may vary by distro policy or build options.

## `sources/base-system/shadow/tests/su/02/env_special_root-options__bash`
- **Purpose:** `_bash` harness for baseline root special-env test.
- **Key symbols/config:** Basename stripping + `-c bash` pass-through.
- **Dependencies & integration:** Same common harness.
- **Risks & study notes:** Same duplicated-script debt.

## `sources/base-system/shadow/tests/su/02/run_env_test.sh`
- **Purpose:** Canonical shared runner script (content-identical to many option wrapper files).
- **Key symbols/config:** Drives `.exp` by basename, supports `_bash` mode, uses `save_config/change_config/restore_config`, failure trap.
- **Dependencies & integration:** Central mechanism expected to be reused, though many wrappers duplicate full content instead of invoking it.
- **Risks & study notes:** Strong refactor candidate: replace duplicated wrappers with thin exec/symlink to reduce drift; fix undefined `$test` in `log_start` fallback.

