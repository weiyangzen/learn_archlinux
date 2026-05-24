# Research: sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/data/usage.out

Source group: `group-008056-2163cdc31734`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/data/usage.out](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/data/usage.out)

- **Purpose**: Golden-output fixture for a negative CLI test (`usermod --foo`). It captures expected stderr/help text when an unrecognized long option is passed.
- **Important symbols/configuration**:
  - Error preface: `usermod: unrecognized option '--foo'`
  - Usage header: `Usage: usermod [options] LOGIN`
  - Full option table snapshot (`-c/-d/-e/.../-Z`) including feature-gated-looking flags like subordinate ID ranges and SELinux mapping.
  - Formatting matters (line wrapping/indentation), suggesting exact-text or near-exact diff checks.
- **Dependencies**:
  - `usermod` implementation from `shadow` and its argument parser/help generator.
  - Test harness comparison logic (likely file-vs-command-output diff).
  - Locale/environment stability (message language and wrapping).
- **Integration role**: Acts as a regression oracle in the `11_usermod_usage_bad_option` test case; validates that invalid-option handling still emits the expected diagnostic plus canonical usage/help block.
- **Risks**:
  - Brittle against benign upstream changes: option list/order, wording, spacing, wrap width.
  - Build-time feature variance (e.g., SELinux/subuid/subgid support) can change help output and fail fixture-based tests.
  - Locale-dependent output can break comparisons if tests are not forced to `C` locale.
- **Study notes**:
  - Check the paired test script for normalization strategy (exact match vs regex, stderr-only vs merged streams).
  - Confirm whether CI enforces locale and terminal width to keep wrapping deterministic.
  - If frequent drift occurs, consider matching key lines only (error + `Usage:`) while separately validating option presence.

