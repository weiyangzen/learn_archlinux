# Research: sources/base-system/bash/tests/redir11.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: foo
  - Variable assignments: a
  - Shell option lines: None obvious
  - Key builtins seen: command, echo, local, declare, exec, unset, typeset, eval, source
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: echo, grep
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Redirection tests depend on clean filesystem state and predictable file descriptors.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 2254 bytes, 78 lines.
