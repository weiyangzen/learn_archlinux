# Research: sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/data/usage.out

Source group: `group-008093-a2b92a7952d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/20_usermod_usage-p-U_exclusive/data/usage.out`

**Purpose**
- Golden output fixture for a `usermod` CLI test case validating that `-L`, `-p`, and `-U` cannot be combined.
- Captures both the specific error line and full usage/help text expected from the command.

**Important symbols / configuration**
- Key diagnostic string: `usermod: the -L, -p, and -U flags are exclusive`.
- Usage contract: `Usage: usermod [options] LOGIN`.
- Option table includes account/profile/group/UID/subuid/subgid/SELinux flags; this snapshot encodes expected option set and formatting at test time.

**Dependencies**
- Depends on `usermod` argument-validation and help-rendering behavior in the built `shadow` tools.
- Depends on test harness doing exact or near-exact output comparison against this file.
- Implicitly sensitive to locale/output language if not forced to `C` locale.

**Integration role**
- Acts as expected-output data under a specific test directory (`20_usermod_usage-p-U_exclusive`), likely paired with a test driver that invokes invalid flag combinations and compares emitted text.

**Risks**
- High brittleness: any wording, option ordering, spacing, wrapping, or newly added/removed options can fail the test.
- If help text evolves for unrelated reasons, this fixture must be updated, creating maintenance churn.
- Locale/environment drift can cause false negatives.

**Study notes**
- Treat first line (exclusivity error) as the semantic assertion; remaining usage block is broader UX/output contract.
- If refactoring CLI parsing, re-check this fixture for both diagnostic correctness and help consistency.
- Consider whether future tests should assert key substrings vs full help block if reducing fragility is desired.

