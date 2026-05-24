# Research: sources/base-system/linux-pam/xtests/tst-pam_assemble_line1.pamd

Source group: `group-003770-9ff58d1c216a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/xtests/access.conf`
- **Purpose:** Shared `pam_access` policy fixture for access tests.
- **Key config:**  
  `-:ALL EXCEPT (tstpamaccess) tstpamaccess3 :LOCAL` and `-:ALL:127.0.0.1`.
- **Integration:** Installed to `/etc/security/access.conf` by `run-xtests.sh`; consumed by `tst-pam_access{1..4}`.
- **Risks/study notes:** Rule ordering matters; mixes group exemption, explicit user exemption, and host deny behavior.

### `sources/base-system/linux-pam/xtests/group.conf`
- **Purpose:** Fixture for `pam_group` behavior.
- **Key config:** `tst-pam_group1;tty1;tstpamgrp;Al0000-2400;tstpamgrpg`.
- **Integration:** Installed as `/etc/security/group.conf`; used by `tst-pam_group1`.
- **Risks/study notes:** Time/TTY/service/user matching is strict; typo in fields can silently change expected group grants.

### `sources/base-system/linux-pam/xtests/limits.conf`
- **Purpose:** Fixture for `pam_limits` nice-limit test.
- **Key config:** soft nice `19`, hard nice `-20`.
- **Integration:** Installed to `/etc/security/limits.conf`; verified by `tst-pam_limits1`.
- **Risks/study notes:** Test expectation maps kernel `RLIMIT_NICE` values (`cur=1`, `max=40`), not literal file values.

### `sources/base-system/linux-pam/xtests/meson.build`
- **Purpose:** Builds C xtest binaries and registers all xtests.
- **Key symbols/config:** `xtest_progs`, `xtest_scripts`, executable build with `-DLIBPAM_COMPILE`, `libpam_dep`, `libpam_misc_dep`.
- **Integration:** Every test runs through `run-xtests.sh`; `is_parallel: false` serializes execution.
- **Risks/study notes:** Adding a new test requires list entry and matching file naming (`prog.c`, optional `.sh`/`.pamd`).

### `sources/base-system/linux-pam/xtests/run-xtests.sh`
- **Purpose:** Root-only test harness that stages configs, runs tests, restores system state.
- **Key behavior:** Backs up `/etc/security/*`, `/etc/shells`, installs fixtures, installs per-test PAM stacks, runs binary/script, counts PASS/FAIL/SKIP.
- **Integration:** Invoked by Meson test rules for all xtests.
- **Risks/study notes:** Touches real system files and users/groups; interrupted runs can leave residue if cleanup path is bypassed.

### `sources/base-system/linux-pam/xtests/shells.conf`
- **Purpose:** Controlled `/etc/shells` fixture for `pam_shells` tests.
- **Key config:** Includes `/bin/testbash`, excludes `/bin/testnoshell`.
- **Integration:** Installed as `/etc/shells` by harness.
- **Risks/study notes:** Global replacement of shells file can affect concurrent system processes.

### `sources/base-system/linux-pam/xtests/time.conf`
- **Purpose:** Fixture for `pam_time` account gating tests.
- **Key config:** Deny users `you|me` and `x|y` for all times (`!Al0000-2400`).
- **Integration:** Installed to `/etc/security/time.conf`; used by `tst-pam_time1`.
- **Risks/study notes:** Pattern tokenization (`|`) is central; test confirms exact user matches, not substrings.

### `sources/base-system/linux-pam/xtests/tst-pam_access1.c`
- **Purpose:** Verifies group-exempt local access succeeds.
- **Key symbols:** `fake_conv`, `pam_start("tst-pam_access1")`, `pam_set_item(PAM_TTY,"/dev/tty1")`, expects `PAM_SUCCESS`.
- **Integration:** Works with `tst-pam_access1.pamd` + fixture `access.conf`.
- **Risks/study notes:** Depends on external user/group setup from `.sh`; memory in conv is not freed in test (acceptable for short-lived process).

### `sources/base-system/linux-pam/xtests/tst-pam_access1.pamd`
- **Purpose:** PAM stack for access test 1.
- **Key config:** `auth required pam_access.so nodefgroup`; others `pam_permit.so`.
- **Integration:** Installed as `/etc/pam.d/tst-pam_access1`.
- **Risks/study notes:** `nodefgroup` ensures explicit group parsing behavior under test.

### `sources/base-system/linux-pam/xtests/tst-pam_access1.sh`
- **Purpose:** Test setup/teardown for access1.
- **Key steps:** create group/user, run binary, delete user/group.
- **Integration:** Called by harness instead of direct binary run.
- **Risks/study notes:** Requires `/usr/sbin/useradd/groupadd`; cleanup suppresses errors.

### `sources/base-system/linux-pam/xtests/tst-pam_access2.c`
- **Purpose:** Verifies non-member user is denied by same access rule.
- **Key symbols:** same flow as access1, expects `PAM_PERM_DENIED`.
- **Integration:** Uses `tst-pam_access2` PAM service.
- **Risks/study notes:** Negative test ensures group exception does not overmatch.

### `sources/base-system/linux-pam/xtests/tst-pam_access2.pamd`
- **Purpose:** PAM stack for access2.
- **Key config:** same as access1 (`pam_access.so nodefgroup` + permits).
- **Integration:** Service-specific name isolates per-test setup.
- **Risks/study notes:** Behavior entirely driven by `access.conf` and runtime user membership.

### `sources/base-system/linux-pam/xtests/tst-pam_access2.sh`
- **Purpose:** Setup for denied-user scenario.
- **Key steps:** create group but user not in it; run binary; cleanup.
- **Integration:** Confirms deny path from shared fixture.
- **Risks/study notes:** If system useradd defaults add supplementary groups unexpectedly, result could vary.

### `sources/base-system/linux-pam/xtests/tst-pam_access3.c`
- **Purpose:** Verifies explicit user exemption (`tstpamaccess3`) succeeds.
- **Key symbols:** authenticate with user `tstpamaccess3`, expects success.
- **Integration:** Uses same `pam_access` module config.
- **Risks/study notes:** Tests user token parsing without group syntax.

### `sources/base-system/linux-pam/xtests/tst-pam_access3.pamd`
- **Purpose:** PAM stack for access3.
- **Key config:** identical access module invocation with `nodefgroup`.
- **Integration:** Dedicated service name.
- **Risks/study notes:** No unique logic beyond service isolation.

### `sources/base-system/linux-pam/xtests/tst-pam_access3.sh`
- **Purpose:** Setup/teardown for explicit-user-allow test.
- **Key steps:** create user only, run test, delete user.
- **Integration:** Minimal environment mutation.
- **Risks/study notes:** Assumes no preexisting username collision.

### `sources/base-system/linux-pam/xtests/tst-pam_access4.c`
- **Purpose:** Multi-step host/tty access decision test.
- **Key symbols:** sequential `pam_authenticate` after setting `PAM_TTY`, then `PAM_RHOST` to `www.example.com`, then `localhost`; expects deny/success/deny.
- **Integration:** Validates interplay of both lines in `access.conf`.
- **Risks/study notes:** Reusing one PAM handle across multiple auth calls is intentional edge coverage.

### `sources/base-system/linux-pam/xtests/tst-pam_access4.pamd`
- **Purpose:** PAM stack for access4.
- **Key config:** same `pam_access.so nodefgroup`.
- **Integration:** Used by access4 binary.
- **Risks/study notes:** Result depends on module reading both tty and remote-host items correctly.

### `sources/base-system/linux-pam/xtests/tst-pam_access4.sh`
- **Purpose:** Setup for access4 host/tty matrix.
- **Key steps:** create user, run test, cleanup.
- **Integration:** No group setup needed for this case.
- **Risks/study notes:** Hostname resolution assumptions avoided by literal `localhost`/`www.example.com`.

### `sources/base-system/linux-pam/xtests/tst-pam_assemble_line1.pamd`
- **Purpose:** Regression fixture for long-line parsing in PAM config assembler.
- **Key config:** very long continued lines using trailing `\`, ending with `auth required pam_deny.so`.
- **Integration:** Used by `tst-pam_assemble_line1.sh` via auth-fail binary.
- **Risks/study notes:** Targets crash/overflow class bug, not semantic auth logic.

### `sources/base-system/linux-pam/xtests/tst-pam_assemble_line1.sh`
- **Purpose:** Executes long-line parser test.
- **Key behavior:** `exec ./tst-pam_authfail tst-pam_assemble_line1`.
- **Integration:** Reuses common failure-check binary.
- **Risks/study notes:** `exec` replaces shell; cleanup relies on harness.

### `sources/base-system/linux-pam/xtests/tst-pam_authfail.c`
- **Purpose:** Generic helper asserting auth stack must fail.
- **Key symbols:** accepts optional stack name arg; uses `misc_conv`; requires `pam_authenticate != PAM_SUCCESS`.
- **Integration:** Reused by multiple `.sh` wrappers (e.g., assemble/substack fail scenarios).
- **Risks/study notes:** Minimal assertion granularity (any non-success accepted).

### `sources/base-system/linux-pam/xtests/tst-pam_authfail.pamd`
- **Purpose:** Verifies required failure dominates later sufficient success.
- **Key config:** `required pam_debug auth=perm_denied` then `sufficient pam_debug auth=success`.
- **Integration:** Directly exercised by `tst-pam_authfail`.
- **Risks/study notes:** Encodes control-flag precedence invariant.

### `sources/base-system/linux-pam/xtests/tst-pam_authsucceed.c`
- **Purpose:** Generic helper asserting auth stack succeeds.
- **Key symbols:** configurable service name, expects `pam_authenticate == PAM_SUCCESS`.
- **Integration:** Used by substack success-oriented wrappers.
- **Risks/study notes:** Like authfail helper, broad assertion with little introspection.

### `sources/base-system/linux-pam/xtests/tst-pam_authsucceed.pamd`
- **Purpose:** Verifies failed sufficient does not block later required success.
- **Key config:** `sufficient auth_err` then `required success`.
- **Integration:** Target stack for authsucceed helper.
- **Risks/study notes:** Exercises non-terminal nature of failing sufficient module.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch1.c`
- **Purpose:** Regression test for dispatch return mapping (Bugzilla 196859).
- **Key symbols:** `test1()`, expects `PAM_PERM_DENIED` not `PAM_IGNORE`.
- **Integration:** Uses `tst-pam_dispatch1.pamd`.
- **Risks/study notes:** Guards application-visible return code normalization.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch1.pamd`
- **Purpose:** Dispatch bug reproducer stack.
- **Key config:** `auth [default=bad] pam_debug.so auth=ignore`.
- **Integration:** Should evaluate to deny.
- **Risks/study notes:** Bracket control syntax is central to bug class.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch2.c`
- **Purpose:** Second regression variant for same dispatch bug.
- **Key symbols:** expects `PAM_PERM_DENIED` for `[default=die]` mapping.
- **Integration:** Uses dispatch2 PAM file.
- **Risks/study notes:** Distinguishes `bad` vs `die` mapping behavior.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch2.pamd`
- **Purpose:** Dispatch mapping variant.
- **Key config:** `auth [default=die] pam_debug.so auth=ignore`.
- **Integration:** Drives dispatch2 expectation.
- **Risks/study notes:** Ensures ignore token cannot leak to caller.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch3.c`
- **Purpose:** Tests optional-error ignore and sufficient short-circuit.
- **Key symbols:** expects overall auth success.
- **Integration:** Depends on stacked controls in `.pamd`.
- **Risks/study notes:** Only auth phase checked; account-phase side effects in file are intentionally unreachable.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch3.pamd`
- **Purpose:** Complex control-flow auth stack.
- **Key config:** optional auth_err, sufficient success, required perm_denied, plus account required expired.
- **Integration:** Designed so sufficient success bypasses failing required auth.
- **Risks/study notes:** Good study file for control-flag precedence.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch4.c`
- **Purpose:** Validates jump control semantics across auth and account stacks.
- **Key symbols:** expects auth success, account failure.
- **Integration:** Uses jump directives in `.pamd`.
- **Risks/study notes:** Asserts “jump to end” semantics differ when prior OK state exists.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch4.pamd`
- **Purpose:** Jump-processing scenario definition.
- **Key config:** `auth [success=1 default=ignore]` and account analog with `pam_deny`.
- **Integration:** First path should pass, second should fail.
- **Risks/study notes:** Subtle state machine behavior; good candidate for regression breakage.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch5.c`
- **Purpose:** Ensures out-of-range jump does not crash and returns deny.
- **Key symbols:** expects `PAM_PERM_DENIED`.
- **Integration:** Executes stack with `success=2` jump over short list.
- **Risks/study notes:** Crash-safety regression coverage.

### `sources/base-system/linux-pam/xtests/tst-pam_dispatch5.pamd`
- **Purpose:** Minimal “jump past end” stack.
- **Key config:** `auth [success=2 default=bad] pam_permit.so` then `auth required pam_deny.so`.
- **Integration:** Drives dispatch5 safety check.
- **Risks/study notes:** Exercises boundary handling in dispatcher.

### `sources/base-system/linux-pam/xtests/tst-pam_group1.c`
- **Purpose:** Tests `pam_group` conditional supplementary group assignment.
- **Key symbols:** `run_test(user,groupid,needit)`, `pam_setcred(PAM_ESTABLISH_CRED)`, `getgroups`.
- **Integration:** Uses `/etc/security/group.conf` rule + `tst-pam_group1.pamd`.
- **Risks/study notes:** Sensitive to runtime UID/group context and current process group state.

### `sources/base-system/linux-pam/xtests/tst-pam_group1.pamd`
- **Purpose:** Enables `pam_group` in auth chain.
- **Key config:** `auth required pam_group.so` then permit modules.
- **Integration:** Credential establishment in C test triggers group change.
- **Risks/study notes:** Requires proper tty/service/user match to activate.

### `sources/base-system/linux-pam/xtests/tst-pam_group1.sh`
- **Purpose:** Creates test users/groups for group assignment checks.
- **Key steps:** add `tstpamgrpg`, users `tstpamgrp`/`tstpamgrp2`, run test, cleanup.
- **Integration:** Prepares identities matching `group.conf`.
- **Risks/study notes:** Residual accounts/groups possible on interrupted runs.

### `sources/base-system/linux-pam/xtests/tst-pam_limits1.c`
- **Purpose:** Validates `pam_limits` applies `RLIMIT_NICE`.
- **Key symbols:** `pam_open_session`, `getrlimit(RLIMIT_NICE)`, expects `cur=1`, `max=40`; skip(77) if no `RLIMIT_NICE`.
- **Integration:** Requires session stack with `pam_limits.so`.
- **Risks/study notes:** Conditional compile/runtime behavior across kernels/libcs.

### `sources/base-system/linux-pam/xtests/tst-pam_limits1.pamd`
- **Purpose:** Session-focused stack for limits test.
- **Key config:** `session required pam_limits.so`; auth/account/password permit.
- **Integration:** Used by limits C test.
- **Risks/study notes:** Only session phase materially relevant.

### `sources/base-system/linux-pam/xtests/tst-pam_limits1.sh`
- **Purpose:** Setup wrapper for limits test user.
- **Key steps:** add `tstpamlimits`, run test, cleanup.
- **Integration:** Ensures non-root user context exists.
- **Risks/study notes:** If useradd defaults conflict, test may be noisy.

### `sources/base-system/linux-pam/xtests/tst-pam_motd.c`
- **Purpose:** Generic runner for `pam_motd` session open/close behavior.
- **Key symbols:** `pam_start(service_arg,NULL)`, `pam_open_session`, `pam_close_session`.
- **Integration:** Invoked by motd case scripts with service names `tst-pam_motd{1..4}`.
- **Risks/study notes:** Does little error checking before `pam_end`; focused on output side effects.

### `sources/base-system/linux-pam/xtests/tst-pam_motd.sh`
- **Purpose:** Aggregates motd case scripts.
- **Key behavior:** `set -e`; runs 1→4 sequentially.
- **Integration:** Single xtest entry covering four scenarios.
- **Risks/study notes:** Any case failure aborts subsequent cases.

### `sources/base-system/linux-pam/xtests/tst-pam_motd1.pamd`
- **Purpose:** Motd single-file plus one motd.d directory config.
- **Key config:** `pam_motd.so motd=.../etc/motd motd_dir=.../etc/motd.d`.
- **Integration:** Used by `tst-pam_motd1.sh`.
- **Risks/study notes:** Tests baseline inclusion of both direct file and directory entries.

### `sources/base-system/linux-pam/xtests/tst-pam_motd1.sh`
- **Purpose:** Verifies both motd file and motd.d entry are displayed.
- **Key steps:** build temp tree, run runner, grep expected lines, cleanup.
- **Integration:** Consumes output from `tst-pam_motd`.
- **Risks/study notes:** Output-format dependent grep checks.

### `sources/base-system/linux-pam/xtests/tst-pam_motd2.pamd`
- **Purpose:** Multi-path motd and motd_dir precedence test config.
- **Key config:** colon-separated `motd` and `motd_dir` for `etc`, `run`, `usr/lib`.
- **Integration:** Used by motd2 script.
- **Risks/study notes:** Encodes override priority behavior across filesystem layers.

### `sources/base-system/linux-pam/xtests/tst-pam_motd2.sh`
- **Purpose:** Validates precedence/override suppression in motd directories.
- **Key steps:** create overlapping filenames in multiple dirs; ensure “not show” strings absent.
- **Integration:** Exercises complex selection logic in `pam_motd`.
- **Risks/study notes:** Relies on textual sentinel markers (“will show”/“not show”).

### `sources/base-system/linux-pam/xtests/tst-pam_motd3.pamd`
- **Purpose:** Same multi-layer motd config for symlink-specific behavior.
- **Key config:** identical path lists to motd2.
- **Integration:** Used by motd3 script.
- **Risks/study notes:** Enables testing of symlink overrides, including `/dev/null` masking.

### `sources/base-system/linux-pam/xtests/tst-pam_motd3.sh`
- **Purpose:** Tests symlink override semantics in motd.d.
- **Key steps:** create regular entries, symlink to real file (should show), symlink to `/dev/null` (should hide), grep output.
- **Integration:** Uses generic motd runner.
- **Risks/study notes:** Symlink resolution and relative paths are platform-sensitive.

### `sources/base-system/linux-pam/xtests/tst-pam_motd4.pamd`
- **Purpose:** Motd config with only single `motd=` and no `motd_dir`.
- **Key config:** `session optional pam_motd.so motd=.../etc/motd`.
- **Integration:** Used by motd4 script.
- **Risks/study notes:** Covers minimal configuration fallback.

### `sources/base-system/linux-pam/xtests/tst-pam_motd4.sh`
- **Purpose:** Verifies single-file motd still displays without `motd_dir`.
- **Key steps:** create file, run, grep expected line, cleanup.
- **Integration:** Final motd scenario in suite.
- **Risks/study notes:** Simple positive case; no override complexity.

### `sources/base-system/linux-pam/xtests/tst-pam_pwhistory1.c`
- **Purpose:** End-to-end `pam_pwhistory` remember-window enforcement test.
- **Key symbols:** password sequence array, `in_test` index, `pam_chauthtok` loop; expects success for first 10 + new password, `PAM_MAXTRIES` for reused ones.
- **Integration:** Uses stack with `pam_pwhistory` + `pam_unix use_authtok`.
- **Risks/study notes:** Stateful and order-dependent; interacts with `/etc/security/opasswd` handling by harness.

### `sources/base-system/linux-pam/xtests/tst-pam_pwhistory1.pamd`
- **Purpose:** Password-change stack with history enforcement.
- **Key config:** `pam_pwhistory.so remember=10 retry=1 enforce_for_root`; followed by `pam_unix.so use_authtok md5`.
- **Integration:** Drives reuse rejection semantics in C loop.
- **Risks/study notes:** Uses legacy `md5`; behavior may differ if module defaults/policies change.

### `sources/base-system/linux-pam/xtests/tst-pam_pwhistory1.sh`
- **Purpose:** Creates/deletes user for pwhistory test.
- **Key steps:** `useradd`, run binary, `userdel`.
- **Integration:** Minimal wrapper.
- **Risks/study notes:** Password history files may persist if cleanup interrupted.

### `sources/base-system/linux-pam/xtests/tst-pam_shells.c`
- **Purpose:** Verifies `pam_shells` allows listed shell and denies unlisted shell.
- **Key symbols:** `ASSERT_EQ` checks on two users (`tstpamshells`, `tstnoshell`), expects `PAM_SUCCESS` then `PAM_AUTH_ERR`.
- **Integration:** Requires harness-installed `/etc/shells` fixture.
- **Risks/study notes:** Uses custom `test_assert.h`; failure reporting depends on that macro implementation.

### `sources/base-system/linux-pam/xtests/tst-pam_shells.pamd`
- **Purpose:** Minimal stack invoking `pam_shells`.
- **Key config:** single line `auth required pam_shells.so`.
- **Integration:** Consumed by shells C test.
- **Risks/study notes:** Directly isolates module behavior without other controls.

### `sources/base-system/linux-pam/xtests/tst-pam_shells.sh`
- **Purpose:** Prepares users with allowed/disallowed shells.
- **Key steps:** create group and two users (`/bin/testbash`, `/bin/testnoshell`), run test, cleanup.
- **Integration:** Depends on `shells.conf` installed globally.
- **Risks/study notes:** User shell paths are synthetic and must match fixture exactly.

### `sources/base-system/linux-pam/xtests/tst-pam_substack1.pamd`
- **Purpose:** Substack control test: sufficient success inside substack must not override outer required failure.
- **Key config:** `auth substack tst-pam_substack1a` then `auth required ...auth_err`.
- **Integration:** Executed through `tst-pam_authfail`.
- **Risks/study notes:** Confirms substack scoping of control effects.

### `sources/base-system/linux-pam/xtests/tst-pam_substack1.sh`
- **Purpose:** Runs substack1 using generic fail checker.
- **Key behavior:** `exec ./tst-pam_authfail tst-pam_substack1`.
- **Integration:** Lightweight dispatcher script.
- **Risks/study notes:** No local setup; relies purely on PAM config semantics.

### `sources/base-system/linux-pam/xtests/tst-pam_substack1a.pamd`
- **Purpose:** Substack body for case 1.
- **Key config:** `auth sufficient pam_debug.so auth=success`.
- **Integration:** Included by parent substack1 stack.
- **Risks/study notes:** Intentionally simple to isolate outer-stack interaction.

### `sources/base-system/linux-pam/xtests/tst-pam_substack2.pamd`
- **Purpose:** Tests reset behavior after failing substack.
- **Key config:** substack with requisite failure, then `[success=reset] pam_permit.so`, then required success.
- **Integration:** Should produce overall success via `tst-pam_authsucceed`.
- **Risks/study notes:** Uses advanced control action `reset`.

### `sources/base-system/linux-pam/xtests/tst-pam_substack2.sh`
- **Purpose:** Executes substack2 expecting success.
- **Key behavior:** `exec ./tst-pam_authsucceed tst-pam_substack2`.
- **Integration:** Generic success checker wrapper.
- **Risks/study notes:** Sensitive to dispatcher reset semantics.

### `sources/base-system/linux-pam/xtests/tst-pam_substack2a.pamd`
- **Purpose:** Failing substack for case 2.
- **Key config:** `auth requisite pam_debug.so auth=auth_err`.
- **Integration:** Included by parent substack2.
- **Risks/study notes:** Requisite should stop substack evaluation immediately.

### `sources/base-system/linux-pam/xtests/tst-pam_substack3.pamd`
- **Purpose:** Tests reset inside substack restores state at substack entry.
- **Key config:** outer `required pam_permit.so`, then substack.
- **Integration:** Evaluated via success checker.
- **Risks/study notes:** State checkpointing semantics are subtle and regression-prone.

### `sources/base-system/linux-pam/xtests/tst-pam_substack3.sh`
- **Purpose:** Runs substack3 expecting success.
- **Key behavior:** `exec ./tst-pam_authsucceed tst-pam_substack3`.
- **Integration:** Uses shared helper.
- **Risks/study notes:** No environment setup; pure logic test.

### `sources/base-system/linux-pam/xtests/tst-pam_substack3a.pamd`
- **Purpose:** Substack body implementing failure then reset.
- **Key config:** `required auth_err` then `[success=reset] pam_permit.so`.
- **Integration:** Included by substack3 parent.
- **Risks/study notes:** Validates reset erases accumulated failure inside substack scope.

### `sources/base-system/linux-pam/xtests/tst-pam_substack4.pamd`
- **Purpose:** Verifies substack counts as one module for jump offsets.
- **Key config:** `auth [success=1] pam_permit.so`, substack, then required permit.
- **Integration:** Should skip substack as one unit and succeed.
- **Risks/study notes:** Off-by-one bugs in jump accounting are targeted.

### `sources/base-system/linux-pam/xtests/tst-pam_substack4.sh`
- **Purpose:** Executes substack4 as success case.
- **Key behavior:** `exec ./tst-pam_authsucceed tst-pam_substack4`.
- **Integration:** Reuses helper binary.
- **Risks/study notes:** Depends on accurate module counting in dispatcher.

### `sources/base-system/linux-pam/xtests/tst-pam_substack4a.pamd`
- **Purpose:** Failing substack body to prove it was skipped.
- **Key config:** three `required auth_err` lines.
- **Integration:** Included only if jump semantics are wrong.
- **Risks/study notes:** Strong negative sentinel for skipped execution.

### `sources/base-system/linux-pam/xtests/tst-pam_substack5.pamd`
- **Purpose:** Tests that `requisite` inside substack terminates substack path leading to overall fail.
- **Key config:** outer required permit + substack include.
- **Integration:** Executed via fail checker.
- **Risks/study notes:** Distinguishes substack termination behavior from full-stack termination rules.

### `sources/base-system/linux-pam/xtests/tst-pam_substack5.sh`
- **Purpose:** Runs substack5 expecting failure.
- **Key behavior:** `exec ./tst-pam_authfail tst-pam_substack5`.
- **Integration:** Simple wrapper.
- **Risks/study notes:** Any change in requisite semantics will flip result.

### `sources/base-system/linux-pam/xtests/tst-pam_substack5a.pamd`
- **Purpose:** Substack body for requisite termination test.
- **Key config:** `requisite auth_err` then `[success=reset] pam_permit.so`.
- **Integration:** Second line should be unreachable.
- **Risks/study notes:** Useful for verifying short-circuit correctness.

### `sources/base-system/linux-pam/xtests/tst-pam_succeed_if1.c`
- **Purpose:** Validates `pam_succeed_if user in ...` list matching for two users.
- **Key symbols:** `test_with_user`, users `tstpamtest` and `pamtest`, expects auth success.
- **Integration:** Uses service `tst-pam_succeed_if1`.
- **Risks/study notes:** Only positive membership tested; no negative case here.

### `sources/base-system/linux-pam/xtests/tst-pam_succeed_if1.pamd`
- **Purpose:** Stack under test for succeed_if.
- **Key config:** `auth required pam_succeed_if.so user in tstpamtest:pamtest`.
- **Integration:** Consumed by succeed_if C test.
- **Risks/study notes:** Colon-delimited list parsing is central behavior.

### `sources/base-system/linux-pam/xtests/tst-pam_succeed_if1.sh`
- **Purpose:** Creates both allowed users and runs test.
- **Key steps:** add users, run binary, cleanup.
- **Integration:** Ensures identities exist for membership checks.
- **Risks/study notes:** Lacks negative user provisioning by design.

### `sources/base-system/linux-pam/xtests/tst-pam_time1.c`
- **Purpose:** Checks `pam_time` account decisions for exact usernames.
- **Key symbols:** `tests[]` matrix with expected return codes (`0` or `6`), calls `pam_acct_mgmt`.
- **Integration:** Uses `time.conf` fixture and account stack.
- **Risks/study notes:** Encodes numeric expectation (`6`) rather than named constant; brittle readability.

### `sources/base-system/linux-pam/xtests/tst-pam_time1.pamd`
- **Purpose:** Account-phase time restriction stack.
- **Key config:** `account required pam_time.so`; other phases permit.
- **Integration:** Used exclusively by time1 binary.
- **Risks/study notes:** Tests account gating, not authentication prompts.

### `sources/base-system/linux-pam/xtests/tst-pam_unix1.c`
- **Purpose:** Confirms locked password marker `!!` cannot authenticate.
- **Key symbols:** fake conversation always returns `!!`; expects `PAM_AUTH_ERR`.
- **Integration:** Uses full `pam_unix` stack.
- **Risks/study notes:** Depends on shadow semantics for `!!`.

### `sources/base-system/linux-pam/xtests/tst-pam_unix1.pamd`
- **Purpose:** Full-stack `pam_unix` service for unix1.
- **Key config:** auth/account/password/session all `pam_unix.so`.
- **Integration:** Generic unix behavior test service.
- **Risks/study notes:** Any distro-specific `pam_unix` defaults can influence outcomes.

### `sources/base-system/linux-pam/xtests/tst-pam_unix1.sh`
- **Purpose:** Provisions user with `!!` password marker and runs test.
- **Key steps:** `useradd -p '!!'`, run, cleanup.
- **Integration:** Setup required for lock-marker scenario.
- **Risks/study notes:** Must run as root; user state mutation.

### `sources/base-system/linux-pam/xtests/tst-pam_unix2.c`
- **Purpose:** Tests classic crypt handling with 8-char DES limit behavior.
- **Key symbols:** `in_test` drives responses (`pamunix0`, `pamunix01`, wrong), expects success/success/auth_err.
- **Integration:** User hash seeded by `.sh`.
- **Risks/study notes:** Assumes legacy crypt truncation semantics; portability risk on systems without that behavior.

### `sources/base-system/linux-pam/xtests/tst-pam_unix2.pamd`
- **Purpose:** Full `pam_unix` stack for unix2.
- **Key config:** all phases required `pam_unix.so`.
- **Integration:** Shared structure with unix1/3.
- **Risks/study notes:** No special module arguments; behavior comes from stored hash format.

### `sources/base-system/linux-pam/xtests/tst-pam_unix2.sh`
- **Purpose:** Creates user with known 13-char crypt hash and runs unix2.
- **Key config:** password hash `0aXKZztA.d1KY` for `pamunix0`.
- **Integration:** Supplies exact credential fixture.
- **Risks/study notes:** Hardcoded hash ties test to specific crypt algorithm availability.

### `sources/base-system/linux-pam/xtests/tst-pam_unix3.c`
- **Purpose:** Tests bigcrypt-style 9-char handling and mismatch cases.
- **Key symbols:** response sequence (`pamunix01`, shorter `pamunix0`, wrong `pamunix11`), expects success/auth_err/auth_err.
- **Integration:** Relies on long hash fixture from `.sh`.
- **Risks/study notes:** Bigcrypt behavior is platform-dependent; may not exist uniformly.

### `sources/base-system/linux-pam/xtests/tst-pam_unix3.pamd`
- **Purpose:** Full `pam_unix` stack for unix3.
- **Key config:** same 4 required `pam_unix.so` lines.
- **Integration:** Service target for unix3 binary.
- **Risks/study notes:** Mirrors unix2 config for comparable behavior.

### `sources/base-system/linux-pam/xtests/tst-pam_unix3.sh`
- **Purpose:** Creates user with extended hash for bigcrypt test.
- **Key config:** hash `0aXKZztA.d1KYIuFXArmd2jU` for `pamunix01`.
- **Integration:** Enables unix3 credential checks.
- **Risks/study notes:** Algorithm compatibility is an environmental dependency.

### `sources/base-system/linux-pam/xtests/tst-pam_unix4.c`
- **Purpose:** Verifies minimum password age enforcement on password changes.
- **Key symbols:** mode arg `pass|fail`, `setreuid` to target user, `pam_chauthtok`, scripted prompt responses.
- **Integration:** Paired with `.sh` that first allows change then sets `chage -m 10000` to force failure.
- **Risks/study notes:** Uses real UID switching and account policy changes; highly environment-sensitive.

### `sources/base-system/linux-pam/xtests/tst-pam_unix4.pamd`
- **Purpose:** Password-change stack for unix4.
- **Key config:** all phases `pam_unix.so`, password line with `debug`.
- **Integration:** Used by unix4 binary in pass/fail modes.
- **Risks/study notes:** Debug logging may expose details in test logs.

### `sources/base-system/linux-pam/xtests/tst-pam_unix4.sh`
- **Purpose:** Orchestrates two-phase unix4 test (expected pass then expected fail).
- **Key steps:** create user with known hash, run `pass`, reset hash, set min days via `chage -m 10000`, run `fail`, cleanup.
- **Integration:** Critical fixture logic for password-age scenario.
- **Risks/study notes:** Leaves user-policy side effects if interrupted; relies on `chage` availability.

