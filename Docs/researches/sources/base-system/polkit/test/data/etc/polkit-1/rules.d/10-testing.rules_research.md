# Research: sources/base-system/polkit/test/data/etc/polkit-1/rules.d/10-testing.rules

Source group: `group-004349-3c899a61b7b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [10-testing.rules](/home/sansha/Github/learn_archlinux/sources/base-system/polkit/test/data/etc/polkit-1/rules.d/10-testing.rules)

- **Purpose**: Main fixture for polkit JS-authority tests under `/etc/polkit-1/rules.d`, covering admin resolution, authorization outcomes, variable lookup, group/netgroup membership, helper spawning, and runaway-script handling.
- **Important symbols/config**:
  - `polkit.addAdminRule(...)`: maps specific `action.id` values to admin identities (`unix-group:*`, `unix-user:*`), plus a fallback admin list.
  - `polkit.addRule(...)`: action-specific policy decisions using `polkit.Result` (`YES`, `NO`, `AUTH_SELF`, `AUTH_ADMIN`).
  - `action.lookup("foo")`: tests dynamic action-detail handling.
  - `subject.user`, `subject.isInGroup(...)`, `subject.isInNetGroup(...)`: subject identity/membership checks.
  - `polkit.spawn([...])`: tests helper execution success/failure/output/timeout paths.
- **Dependencies**:
  - polkit JS rules engine and rule evaluation order.
  - Test action IDs expected by `test-polkitbackendjsauthority.c`.
  - System binaries (`/bin/true`, `/bin/false`, `echo`, `sleep`).
  - Runtime-specific timeout/error behavior (explicitly mentions Duktape model differences).
- **Integration role**:
  - Acts as canonical behavior matrix for backend tests validating rule parsing/execution and precedence in `/etc` rule directory.
  - Exercises both policy decision logic and JS runtime safety mechanisms (spawn timeout, runaway script killer).
- **Risks / fragility**:
  - Exact string matching on error text (timeout/runaway) is brittle across versions/locales/runtime backends.
  - External command/path assumptions can fail in constrained test environments.
  - Rule behavior depends on ordering and “first matching rule” semantics; accidental reordering changes outcomes.
- **Study notes**:
  - Track which tests assert “earlier rule wins” versus “fallback applies”.
  - Compare behavior across JS engines (noted Duktape timeout nuance).
  - Verify helper-timeout constants (10s spawn timeout, ~15s runaway kill) against current backend defaults.

## [15-testing.rules](/home/sansha/Github/learn_archlinux/sources/base-system/polkit/test/data/etc/polkit-1/rules.d/15-testing.rules)

- **Purpose**: Secondary fixture focused on cross-file ordering/precedence behavior.
- **Important symbols/config**:
  - `polkit.addRule(...)` for `net.company.order0`, `order1`, `order2`.
  - Comments indicate expectation that earlier definitions (likely in `10-testing.rules`) should override later conflicting ones for `order0`/`order1`.
- **Dependencies**:
  - Relies on lexicographic loading/order of rules files (`10-...` before `15-...`).
  - Depends on earlier file defining matching actions for precedence tests.
- **Integration role**:
  - Validates that multi-file rule processing preserves intended first-match/first-loaded behavior in test backend.
- **Risks / fragility**:
  - If load/evaluation order changes, these assertions can flip.
  - Semantics are implicit in comments; easy to misread without paired tests and `10-testing.rules`.
- **Study notes**:
  - Read together with `10-testing.rules` and backend test cases; alone, expected outcomes for `order0`/`order1` are intentionally contradictory.
  - `order2` returning `YES` likely serves as a control where no earlier conflicting rule exists.

