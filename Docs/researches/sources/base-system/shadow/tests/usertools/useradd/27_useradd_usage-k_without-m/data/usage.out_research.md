# Research: sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/data/usage.out

Source group: `group-007804-e8c360136cb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/data/usage.out`

### Purpose
This file is a captured expected CLI output for a `useradd` misuse case: passing `-k` without `-m`.  
It records both:
1. The specific validation error: `-k flag is only allowed with the -m flag`
2. Full `useradd` usage/help text.

### Important symbols / configuration
- Error contract under test: `-k` (`--skel`) requires `-m` (`--create-home`).
- Usage signatures documented:
  - `useradd [options] LOGIN`
  - `useradd -D`
  - `useradd -D [options]`
- Option surface snapshot includes account defaults, home/group/uid controls, login.defs override (`-K`), chroot (`-R`), SELinux mapping (`-Z`), etc.

### Dependencies
- Depends on `useradd` behavior/output format from the Shadow suite.
- Test reliability implicitly depends on stable help text and option ordering.
- Likely locale-sensitive; output assumes English messages.

### Integration role
- Acts as a golden/output fixture in the `27_useradd_usage-k_without-m` test case.
- The test harness likely diffs actual stderr/stdout against this file to verify argument validation and usage rendering.

### Risks
- Brittle to upstream wording/format changes in help text (even non-functional edits).
- Locale/environment differences can cause false failures.
- Option list drift across versions may require fixture refreshes.

### Study notes
- This fixture captures a policy-level CLI rule, not just parsing.
- Good anchor for regression checks when touching argument validation around `-m/-M`, skeleton handling, or help generation.
- If failures occur only in formatting lines, distinguish cosmetic drift from semantic regression (`-k` without `-m` must still be rejected).

