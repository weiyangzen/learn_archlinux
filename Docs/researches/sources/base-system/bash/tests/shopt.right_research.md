# Research: sources/base-system/bash/tests/shopt.right

- Purpose: Golden expected-output fixture consumed by harness diff/compare checks.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: shopt -u array_expand_once, shopt -u assoc_expand_once, shopt -u autocd, shopt -u bash_source_fullpath, shopt -u cdable_vars, shopt -s cdspell, shopt -u checkhash, shopt -u checkjobs, shopt -u checkwinsize, shopt -s cmdhist
  - Key builtins seen: shopt, set, history
- Dependencies:
  - Referenced local test artifacts: shopt.tests
  - External command usage hints: None obvious
- Integration role:
  - Acts as the canonical stdout/stderr comparison target for regression detection.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Golden output is brittle to intentional message-format changes and locale differences.
- Study notes:
  - Use with `diff -u` against runtime output to understand expected semantics.
  - File stats: 6205 bytes, 314 lines.
