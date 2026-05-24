# Research: sources/base-system/systemd/test/test-sysusers/test-00-basic.expected-passwd

Source group: `group-009166-e8ffa085dd3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-sysusers/.gitattributes`
- **Purpose/role:** Marks fixture outputs as generated artifacts in this test directory.
- **Key symbols/config:** `/*.initial* generated`, `/*.expected* generated`.
- **Dependencies/integration:** Git attribute metadata consumed by tooling/review flows, not runtime tests directly.
- **Risks:** Broad globs could classify newly added files unexpectedly.
- **Study note:** This keeps diff/noise expectations clear for golden-test files.

### FILE: `sources/base-system/systemd/test/test-sysusers/inline.expected-group`
- **Purpose/role:** Golden expected `/etc/group` fragment for an inline sysusers test.
- **Key symbols/config:** `g1:x:111:` and `u1:x:222:` (user-private group creation behavior visible).
- **Dependencies/integration:** Compared against sysusers output when inline definitions are used.
- **Risks:** Assumes deterministic IDs from the paired input.
- **Study note:** Confirms both explicit group and implicit user group entries.

### FILE: `sources/base-system/systemd/test/test-sysusers/inline.expected-passwd`
- **Purpose/role:** Golden expected `/etc/passwd` fragment for inline mode.
- **Key symbols/config:** `u1:x:222:222::/:/bin/zsh` confirms UID/GID pairing and shell override.
- **Dependencies/integration:** Bound to inline input path and parser defaults.
- **Risks:** Shell field differs from many other tests (`/bin/zsh` vs `NOLOGIN`), so mismatch is easy to miss.
- **Study note:** Useful to verify non-default shell propagation.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-00-basic.expected-group`
- **Purpose/role:** Baseline expected system groups for a “basic” profile.
- **Key symbols/config:** Fixed IDs for `root`, `nobody`, `adm`, hardware/access groups, `users`.
- **Dependencies/integration:** Golden output of `test-00-basic.input`.
- **Risks:** Hard-coded numeric IDs are policy-sensitive; changes in defaults require fixture updates.
- **Study note:** Acts as canonical map of default group creation semantics.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-00-basic.expected-passwd`
- **Purpose/role:** Baseline expected users from basic config.
- **Key symbols/config:** `root` with `/bin/sh`; `nobody` with `NOLOGIN` and description.
- **Dependencies/integration:** Verifies only declared users are present and fields render correctly.
- **Risks:** Login shell token normalization (`NOLOGIN`) must match harness behavior.
- **Study note:** Confirms GECOS and home handling for explicit entries.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-00-basic.input`
- **Purpose/role:** Source definitions for baseline sysusers test.
- **Key symbols/config:** `g` and `u` lines, explicit IDs, quoted GECOS, `-` placeholders.
- **Dependencies/integration:** Parsed by `systemd-sysusers`; paired with `test-00-basic.expected-*`.
- **Risks:** Large fixture; small order/id edits cascade into many golden diffs.
- **Study note:** Good reference for the core input grammar.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-1.expected-group`
- **Purpose/role:** Expected group output for trivial smoke test.
- **Key symbols/config:** One explicit group `g1` and one implicit user group `u1`.
- **Dependencies/integration:** Directly tied to `test-1.input`.
- **Risks:** Minimal fixture can miss edge regressions beyond creation basics.
- **Study note:** Fast sanity check for parser+emitter pipeline.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-1.expected-passwd`
- **Purpose/role:** Expected passwd output for trivial smoke test.
- **Key symbols/config:** `u1:x:222:222::/:NOLOGIN` default home/shell behavior.
- **Dependencies/integration:** Golden match for `test-1.input`.
- **Risks:** Depends on default shell tokening (`NOLOGIN`).
- **Study note:** Verifies default field filling when only required fields are supplied.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-1.input`
- **Purpose/role:** Simplest valid sysusers definition set.
- **Key symbols/config:** `u u1 222` and `g g1 111`.
- **Dependencies/integration:** Drives smoke-level coverage of user/group creation.
- **Risks:** Doesn’t exercise ordering conflicts or dynamic IDs.
- **Study note:** Minimal reproducible template for local debugging.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-10.expected-group`
- **Purpose/role:** Expected group state for membership-vs-user conflict test.
- **Key symbols/config:** `u1:x:300:u2` plus `u2:x:SYSTEM_UGID_MAX:`.
- **Dependencies/integration:** Validates interaction of `u` and `m` directives.
- **Risks:** Placeholder `SYSTEM_UGID_MAX` must be interpreted by harness consistently.
- **Study note:** Shows `m` can force creation/association without conflicting with prior `u`.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-10.expected-passwd`
- **Purpose/role:** Expected passwd for test-10.
- **Key symbols/config:** `u1` fixed UID 300; `u2` dynamically allocated UID/GID.
- **Dependencies/integration:** Checks side effects of `m` on account materialization.
- **Risks:** Dynamic-ID resolution can vary if test harness setup drifts.
- **Study note:** Demonstrates auto-generated user from membership line.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-10.input`
- **Purpose/role:** Reproduces `m`-line behavior against an existing `u` line.
- **Key symbols/config:** `u u1 300`, `m u2 u1`.
- **Dependencies/integration:** Parser must process membership semantics without duplicate conflicts.
- **Risks:** Directive ordering/interpretation regressions likely here.
- **Study note:** Targeted regression fixture for user-membership interactions.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-11.expected-group`
- **Purpose/role:** Expected merged group file preserving legacy/NIS-style special entries.
- **Key symbols/config:** Adds `g1`, `u1` while keeping `+giant`, `-transport`, `+:::` lines.
- **Dependencies/integration:** Uses initial group seed (`test-11.initial-group`) plus input.
- **Risks:** Parsers that normalize or drop plus/minus entries would break compatibility.
- **Study note:** Confirms append/merge behavior with nonstandard group records.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-11.expected-passwd`
- **Purpose/role:** Expected passwd merge with existing system users and NIS marker.
- **Key symbols/config:** Preserves existing `root/systemd-*` and `+::::::`; adds `u1`.
- **Dependencies/integration:** Depends on initial passwd seed plus new definitions.
- **Risks:** Record ordering and preservation semantics are regression-prone.
- **Study note:** Important compatibility test for mixed managed/unmanaged passwd entries.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-11.initial-group`
- **Purpose/role:** Initial `/etc/group` fixture simulating preexisting environment.
- **Key symbols/config:** Includes one normal group (`o1`) and NIS control entries.
- **Dependencies/integration:** Input state for merge behavior in test-11.
- **Risks:** Missing trailing field variants could expose parser strictness differences.
- **Study note:** Encodes legacy format tolerance requirements.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-11.initial-passwd`
- **Purpose/role:** Initial passwd seed for merge-preservation test.
- **Key symbols/config:** Existing `root`, `systemd-network`, `systemd-resolve`, `systemd-timesync`, plus NIS `+::::::`.
- **Dependencies/integration:** Baseline before applying `test-11.input`.
- **Risks:** Any canonicalization of these lines may break expected output.
- **Study note:** Verifies sysusers is non-destructive for unrelated records.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-11.input`
- **Purpose/role:** Adds one user and one group to preseeded account files.
- **Key symbols/config:** `u u1 222`, `g g1 111`.
- **Dependencies/integration:** Evaluated against `test-11.initial-*`.
- **Risks:** Merge ordering ambiguity if implementation changes sorting policy.
- **Study note:** Isolates additive behavior in presence of legacy records.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-12.expected-group`
- **Purpose/role:** Expected group file after adding `systemd-coredump`.
- **Key symbols/config:** `root:x:0:` and `systemd-coredump:x:1:`.
- **Dependencies/integration:** Uses initial root-only group seed.
- **Risks:** Low-ID allocation semantics are sensitive and security-relevant.
- **Study note:** Confirms explicit low numeric IDs are accepted and materialized.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-12.expected-passwd`
- **Purpose/role:** Expected passwd with explicit service user addition.
- **Key symbols/config:** `systemd-coredump:x:1:1:systemd Core Dumper:/:NOLOGIN`.
- **Dependencies/integration:** Matches `test-12.input` plus initial passwd state.
- **Risks:** Description quoting and shell defaults must remain stable.
- **Study note:** Good check for service-account style entries.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-12.initial-group`
- **Purpose/role:** Preexisting group file containing only root group.
- **Key symbols/config:** `root:x:0:`.
- **Dependencies/integration:** Baseline for additive test-12 behavior.
- **Risks:** Minimal seed may not catch collisions with existing non-root IDs.
- **Study note:** Isolates creation logic cleanly.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-12.initial-passwd`
- **Purpose/role:** Preexisting passwd file with only root user.
- **Key symbols/config:** `root:x:0:0:root:/root:/bin/bash`.
- **Dependencies/integration:** Input for test-12 merge.
- **Risks:** Root shell path differences across environments are intentionally fixed here.
- **Study note:** Keeps baseline deterministic.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-12.input`
- **Purpose/role:** Defines one service account with explicit UID.
- **Key symbols/config:** `u systemd-coredump 1 "systemd Core Dumper"`.
- **Dependencies/integration:** Should create both passwd and matching group entries.
- **Risks:** ID `1` overlaps common system users in many distros; fixture assumes empty seed except root.
- **Study note:** Validates explicit UID-only syntax with quoted GECOS.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-13.expected-group`
- **Purpose/role:** Expected group results for `uid:groupname` semantics including dynamic group.
- **Key symbols/config:** `yyy:x:SYSTEM_UGID_MAX:` and fixed groups (`hoge`, `baz`, `foo`, `ccc`).
- **Dependencies/integration:** Paired with test-13 input using named primary groups.
- **Risks:** Dynamic placeholder handling and group auto-creation can regress.
- **Study note:** Distinguishes named-group resolution from numeric-GID path.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-13.expected-passwd`
- **Purpose/role:** Expected passwd showing users bound to named groups.
- **Key symbols/config:** `aaa`/`bbb` use GID 302 (`baz`), `zzz` uses dynamic group `yyy`.
- **Dependencies/integration:** Verifies cross-reference resolution within same input.
- **Risks:** Resolution order bugs could fail late-defined group references.
- **Study note:** Important for `uid:groupname` parser correctness.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-13.input`
- **Purpose/role:** Regression fixture for `uid:groupname` interpretation.
- **Key symbols/config:** Mixed explicit groups/users; line `u zzz 306:yyy` depends on `g yyy -`.
- **Dependencies/integration:** Exercises named-group lookup and dynamic ID assignment.
- **Risks:** If implicit group creation rules change, this test catches drift.
- **Study note:** Complements test-3 (`uid:gid`) with name-based variant.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-14.expected-group`
- **Purpose/role:** Expected group file when using preexisting group as primary.
- **Key symbols/config:** Only `pre:x:987:` remains (no new group).
- **Dependencies/integration:** Requires `test-14.initial-group` seed.
- **Risks:** Implementation must avoid duplicate creation of existing primary group.
- **Study note:** Verifies reuse path for existing system group.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-14.expected-passwd`
- **Purpose/role:** Expected passwd for user bound to preexisting group.
- **Key symbols/config:** `aaa:x:SYSTEM_UGID_MAX:987::/:NOLOGIN`.
- **Dependencies/integration:** Validates `-:pre` syntax in input.
- **Risks:** Dynamic UID allocation and name-to-GID mapping both must succeed.
- **Study note:** Edge case for groupname lookup against initial state.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-14.initial-group`
- **Purpose/role:** Seed group file containing required preexisting group.
- **Key symbols/config:** `pre` at GID 987.
- **Dependencies/integration:** Input state consumed by test-14.
- **Risks:** If seed is absent/corrupt, user creation should fail; this fixture prevents that.
- **Study note:** Encodes prerequisite for reuse scenario.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-14.input`
- **Purpose/role:** Defines a user with dynamic UID and named existing primary group.
- **Key symbols/config:** `u aaa -:pre`.
- **Dependencies/integration:** Requires successful lookup of `pre` from initial group database.
- **Risks:** Ambiguous behavior if group missing is covered separately in unhappy tests.
- **Study note:** Minimal reproducer for “preexisting group as primary” behavior.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-15.expected-group`
- **Purpose/role:** Expected group output when passwd already contains matching user.
- **Key symbols/config:** Ensures `root:x:0:` group exists.
- **Dependencies/integration:** Works with initial passwd only (no initial group listed).
- **Risks:** Synchronization logic between passwd/group can be fragile.
- **Study note:** Confirms group backfill from existing user entry.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-15.expected-passwd`
- **Purpose/role:** Expected passwd unchanged from initial state.
- **Key symbols/config:** `root::0:0::/root:/bin/sh` (empty password field preserved).
- **Dependencies/integration:** Validates non-destructive behavior on existing account.
- **Risks:** Rewriting passwd line could accidentally alter auth-relevant fields.
- **Study note:** Critical for idempotency/safe-update semantics.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-15.initial-passwd`
- **Purpose/role:** Seed passwd with root user already present.
- **Key symbols/config:** Empty password placeholder retained.
- **Dependencies/integration:** Used to test group creation without passwd mutation.
- **Risks:** Format-sensitive; double-colon placement matters.
- **Study note:** Good fixture for preservation of legacy passwd formatting.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-15.input`
- **Purpose/role:** Requests creation/update of root user metadata.
- **Key symbols/config:** `u root 0 "Super User" /root`.
- **Dependencies/integration:** Should detect matching existing user and only ensure group consistency.
- **Risks:** Overeager update logic might overwrite existing passwd content.
- **Study note:** Guards against destructive “recreate root” behavior.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-16.expected-group`
- **Purpose/role:** Expected group state for regression tied to issue #33547.
- **Key symbols/config:** Only `foo:x:SYSTEM_UGID_MAX:` created.
- **Dependencies/integration:** Checks that `bar` reuses `foo` primary group by name.
- **Risks:** Bug likely involved ordering/race in group materialization.
- **Study note:** Targeted regression lock for dynamic first user then dependent user.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-16.expected-passwd`
- **Purpose/role:** Expected passwd for two-user dependency case.
- **Key symbols/config:** `foo` dynamic UID/GID; `bar` fixed UID 300 with primary GID of `foo`.
- **Dependencies/integration:** Validates name-based group reuse across sequential lines.
- **Risks:** If `foo` group ID resolution is delayed, `bar` mapping can fail.
- **Study note:** Confirms fix for cross-line dependency evaluation.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-16.input`
- **Purpose/role:** Reproducer for GitHub issue linked in comment.
- **Key symbols/config:** `u foo -` then `u bar 300:foo`.
- **Dependencies/integration:** Requires immediate availability of newly created group `foo`.
- **Risks:** Parser/executor split bugs can reintroduce failure.
- **Study note:** Keep when refactoring ID allocation pipeline.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-2.expected-group`
- **Purpose/role:** Expected group output for dynamic and explicit ID user cases.
- **Key symbols/config:** `u1` dynamic group, `u2/u3/u4` fixed 777/778/779.
- **Dependencies/integration:** Golden output for field-substitution test.
- **Risks:** Any change in default “user-private group” behavior breaks this.
- **Study note:** Verifies group creation side effects from user declarations.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-2.expected-passwd`
- **Purpose/role:** Expected passwd with full-field replacement checks.
- **Key symbols/config:** Mix of explicit GECOS/home/shell and `-` fallback substitution.
- **Dependencies/integration:** Paired with test-2 input grammar coverage.
- **Risks:** Field defaulting rules are easy to regress during parser cleanup.
- **Study note:** Strong fixture for column-wise parsing correctness.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-2.input`
- **Purpose/role:** Exercises dynamic ID generation and optional-field replacement.
- **Key symbols/config:** Comment states replacement “up to login shell”; uses quoted GECOS and `-`.
- **Dependencies/integration:** Feeds expected dynamic placeholder and explicit shells.
- **Risks:** Column parsing errors (especially spacing/quotes) can mis-map fields.
- **Study note:** Reference case for user line with all optional fields.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-3.expected-group`
- **Purpose/role:** Expected groups for `uid:gid` numeric syntax.
- **Key symbols/config:** Explicit groups plus implicit groups for users with standalone IDs.
- **Dependencies/integration:** Validates numeric GID linking from user lines.
- **Risks:** Confusion between creating vs reusing groups with numeric ids.
- **Study note:** Baseline for numeric primary-group semantics.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-3.expected-passwd`
- **Purpose/role:** Expected passwd mapping users to numeric group IDs.
- **Key symbols/config:** `aaa`/`bbb` -> GID 302 (`baz`), others self-group.
- **Dependencies/integration:** Output of test-3 numeric ID definitions.
- **Risks:** Parser must interpret `303:302` as UID:GID, not UID:groupname.
- **Study note:** Compare with test-13 to understand dual syntax handling.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-3.input`
- **Purpose/role:** Defines numeric UID:GID semantics regression.
- **Key symbols/config:** Mixed declarations: explicit groups + user references to numeric GID.
- **Dependencies/integration:** Core syntax coverage for `u` entries with colon form.
- **Risks:** Ambiguity between numeric group IDs and unresolved groups.
- **Study note:** Primary fixture for numeric path before name-based path.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-4.expected-group`
- **Purpose/role:** Expected group output ensuring existing group reuse.
- **Key symbols/config:** Single group `xxx:x:310:`.
- **Dependencies/integration:** Derived from input with one explicit group and two users sharing GID 310.
- **Risks:** Duplicate-group creation would violate this expected minimal output.
- **Study note:** Confirms no extra implicit groups when primary GID already exists.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-4.expected-passwd`
- **Purpose/role:** Expected passwd for users bound to existing group 310.
- **Key symbols/config:** `yyy` UID 311 GID 310; `xxx` UID 312 GID 310.
- **Dependencies/integration:** Ensures user named same as group (`xxx`) does not force separate private group.
- **Risks:** Name-collision behavior can regress if implicit-group heuristics change.
- **Study note:** Important for avoiding redundant group entries.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-4.input`
- **Purpose/role:** Regression for “reuse created groups with uid:gid syntax”.
- **Key symbols/config:** `g xxx 310`, then users referencing `:310`.
- **Dependencies/integration:** Must process group before dependent users.
- **Risks:** If processing becomes order-insensitive incorrectly, failures can appear.
- **Study note:** Good directed test for declaration order effects.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-5.expected-group`
- **Purpose/role:** Large expected group database mirroring Debian `base-passwd`.
- **Key symbols/config:** Extensive fixed ID map across system groups.
- **Dependencies/integration:** Golden output for portability/policy replication test.
- **Risks:** High maintenance; any policy update means broad fixture churn.
- **Study note:** Serves as real-world-scale regression corpus.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-5.expected-passwd`
- **Purpose/role:** Large expected passwd database corresponding to Debian-style defaults.
- **Key symbols/config:** Multiple system users with explicit homes and `NOLOGIN`; mixed UID/GID mappings.
- **Dependencies/integration:** Verifies parser/output at scale and with heterogenous mappings.
- **Risks:** Formatting/token changes (e.g., shell path constants) can trigger many false diffs.
- **Study note:** Stress test for correctness across many entries.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-5.input`
- **Purpose/role:** Input spec to recreate Debian `master.passwd/group`.
- **Key symbols/config:** Many `g` and `u` lines; includes explicit `uid:gid` forms.
- **Dependencies/integration:** Drives the largest positive-path fixture in this set.
- **Risks:** Dense data makes manual review error-prone.
- **Study note:** Valuable sample for distro-compatibility behavior.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-6.expected-group`
- **Purpose/role:** Expected group output for “do not reuse existing IDs by default”.
- **Key symbols/config:** `g1` fixed 111; `u1` assigned `SYSTEM_UGID_MAX` group, not 111.
- **Dependencies/integration:** Validates allocator behavior when requested UID collides with existing GID.
- **Risks:** Allocation policy changes could alter expected placeholder.
- **Study note:** Captures non-reuse safety invariant.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-6.expected-passwd`
- **Purpose/role:** Expected passwd for collision-avoidance case.
- **Key symbols/config:** `u1` gets dynamic UID/GID despite input requesting 111.
- **Dependencies/integration:** Confirms ID collision handling across namespaces.
- **Risks:** Misinterpreting UID/GID collision rules could break backwards compatibility.
- **Study note:** Regression target for allocator conflict logic.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-6.input`
- **Purpose/role:** Input intentionally requesting conflicting ID reuse.
- **Key symbols/config:** `g g1 111`, `u u1 111`.
- **Dependencies/integration:** Expects allocator to pick alternate user ID.
- **Risks:** If implementation starts allowing reuse, this test should fail.
- **Study note:** Clear statement of default “no reuse” behavior.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-7.expected-group`
- **Purpose/role:** Expected Arch-like group defaults with nonmatching user/group IDs.
- **Key symbols/config:** Includes `mail` group GID 12, `ftp` group GID 11, plus user groups `bin/daemon/http`.
- **Dependencies/integration:** Reproduces issue #8315 scenario.
- **Risks:** Distinct UID/GID conventions for same names are easy to mishandle.
- **Study note:** Validates separation of username from group numeric identity.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-7.expected-passwd`
- **Purpose/role:** Expected passwd for Arch defaults.
- **Key symbols/config:** `mail:x:8:12`, `ftp:x:14:11` demonstrate deliberate UID/GID mismatch.
- **Dependencies/integration:** Ensures parser honors explicit primary GID resolution.
- **Risks:** Auto-private-group heuristics could override intended GIDs.
- **Study note:** Key regression for distro-specific account layouts.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-7.input`
- **Purpose/role:** Input reproducer for issue #8315.
- **Key symbols/config:** Groups declared first, then users; comment explains mismatch rationale.
- **Dependencies/integration:** Requires correct ordering and mapping for cross-referenced IDs.
- **Risks:** Reordering logic could break mismatched UID/GID cases.
- **Study note:** Practical example of why declaration order and explicit GIDs matter.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-8.expected-group`
- **Purpose/role:** Expected group output for numeric group reference with dynamic user UID.
- **Key symbols/config:** `groupname:x:300:`.
- **Dependencies/integration:** Paired with `u username -:300`.
- **Risks:** Numeric group reference must not trigger unintended new group.
- **Study note:** Verifies `-:gid` handling path.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-8.expected-passwd`
- **Purpose/role:** Expected passwd for user linked to existing numeric GID.
- **Key symbols/config:** `username` gets dynamic UID, primary GID 300.
- **Dependencies/integration:** Ensures dynamic UID generation coexists with fixed primary group.
- **Risks:** Parser may mis-handle mixed dynamic+fixed tuple syntax.
- **Study note:** Simple but important syntax combination test.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-8.input`
- **Purpose/role:** Minimal fixture for `-:300` semantics.
- **Key symbols/config:** `g groupname 300`, `u username -:300`.
- **Dependencies/integration:** Requires prior group declaration or lookup.
- **Risks:** If numeric parsing is strict/overflow-prone, failures surface here.
- **Study note:** Compact reference for dynamic UID plus fixed numeric GID.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-9.expected-group`
- **Purpose/role:** Expected group output when one user’s private group is reused by another.
- **Key symbols/config:** Only `user1:x:300:`.
- **Dependencies/integration:** From `u user1 300` then `u user2 -:300`.
- **Risks:** Could accidentally create extra `user2` private group.
- **Study note:** Confirms explicit primary GID suppresses private-group creation.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-9.expected-passwd`
- **Purpose/role:** Expected passwd for two users sharing primary GID 300.
- **Key symbols/config:** `user1` fixed 300:300; `user2` dynamic UID with GID 300.
- **Dependencies/integration:** Checks reuse of group created via prior user line.
- **Risks:** Order-dependent behavior can break if execution stages are refactored.
- **Study note:** Bridges user-created group and subsequent user reference.

### FILE: `sources/base-system/systemd/test/test-sysusers/test-9.input`
- **Purpose/role:** Input for shared-primary-group scenario.
- **Key symbols/config:** `u user1 300` then `u user2 -:300`.
- **Dependencies/integration:** Expects first line to materialize group before second resolution.
- **Risks:** Deferred group creation would break second line.
- **Study note:** Another critical sequential dependency case.

### FILE: `sources/base-system/systemd/test/test-sysusers/unhappy-1.expected-err`
- **Purpose/role:** Golden stderr for invalid oversized UID.
- **Key symbols/config:** Error text includes `Failed to parse UID` and `Numerical result out of range`.
- **Dependencies/integration:** Compared in negative-path harness assertions.
- **Risks:** Error-string wording changes can cause brittle failures.
- **Study note:** Locks diagnostics quality for overflow cases.

### FILE: `sources/base-system/systemd/test/test-sysusers/unhappy-1.input`
- **Purpose/role:** Negative test input with out-of-range UID.
- **Key symbols/config:** `u u1 9999999999 - -`.
- **Dependencies/integration:** Must trigger parse-time failure before file mutation.
- **Risks:** Integer parsing behavior may vary if code paths/platform types change.
- **Study note:** Validates robust numeric bounds checking.

### FILE: `sources/base-system/systemd/test/test-sysusers/unhappy-2.expected-err`
- **Purpose/role:** Golden stderr for forbidden implicit group creation (`uid:gid`).
- **Key symbols/config:** `Failed to create u1: please create GID 100`.
- **Dependencies/integration:** Negative assertion for strict explicit-group policy.
- **Risks:** Message wording brittleness similar to other unhappy tests.
- **Study note:** Encodes policy that numeric GID must preexist.

### FILE: `sources/base-system/systemd/test/test-sysusers/unhappy-2.input`
- **Purpose/role:** Input that references missing numeric primary group.
- **Key symbols/config:** `u u1 100:100 -`.
- **Dependencies/integration:** Should fail without auto-creating group 100.
- **Risks:** If behavior changes to implicit creation, security/policy assumptions shift.
- **Study note:** Complements positive tests where group is declared first.

### FILE: `sources/base-system/systemd/test/test-sysusers/unhappy-3.expected-err`
- **Purpose/role:** Golden stderr for missing group name reference.
- **Key symbols/config:** `Group g1 not found.`
- **Dependencies/integration:** Negative-path check for `uid:groupname` lookup failure.
- **Risks:** Short exact string makes tests sensitive to punctuation/text edits.
- **Study note:** Ensures clear operator-facing diagnostics for missing groups.

### FILE: `sources/base-system/systemd/test/test-sysusers/unhappy-3.input`
- **Purpose/role:** Input referencing nonexistent named group.
- **Key symbols/config:** `u u1 100:g1 -`.
- **Dependencies/integration:** Must reject implicit named-group creation.
- **Risks:** Relaxing this rule would alter account provisioning semantics.
- **Study note:** Mirrors unhappy-2 for name-based group references.

