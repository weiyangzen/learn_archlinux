# Research: sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/data/usage.out

Source group: `group-008085-c5a488c4cce7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/data/usage.out`

**Purpose**
- Golden output fixture for a `shadow` `usermod` test case validating that `-L` (lock), `-p` (set encrypted password), and `-U` (unlock) are mutually exclusive.
- Captures both the specific error line and full usage/help text expected from `usermod`.

**Important symbols/configuration**
- Key diagnostic string: `usermod: the -L, -p, and -U flags are exclusive`.
- Invocation form in output: `Usage: usermod [options] LOGIN`.
- Enumerates supported options at test time, including account fields (`-c`, `-d`, `-e`, `-f`), group/UID changes (`-g`, `-G`, `-u`, `-o`), auth state (`-L`, `-U`, `-p`), chroot (`-R`), subordinate ID ranges (`-v/-V/-w/-W`), and SELinux mapping (`-Z`).

**Dependencies**
- Depends on `usermod` CLI help formatting and option set from the built `shadow` version under test.
- Indirectly tied to locale/output stability (this fixture assumes English text and exact spacing/line wrapping).

**Integration role**
- Used by the test harness as expected stdout/stderr content for this negative-argument-combination scenario.
- Helps ensure both semantic validation (exclusive flags rejected) and UX contract (usage text shown) remain stable.

**Risks**
- Brittle against benign upstream changes: option ordering, wrapping width, wording, or newly added/removed options can fail the test without behavioral regression.
- Potential cross-environment instability if locale, terminal width assumptions, or distro patches alter usage output.

**Study notes**
- This fixture implies the test checks strict textual compatibility, not just exit code.
- When updating `usermod` options/help text, this file likely requires synchronized refresh.
- For robust future testing, consider whether matching only the exclusivity error plus key usage header would reduce false positives.

