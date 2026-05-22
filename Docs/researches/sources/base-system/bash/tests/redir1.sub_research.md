# Research: sources/base-system/bash/tests/redir1.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: None obvious
  - Key builtins seen: echo, exec
- Dependencies:
  - Referenced local test artifacts: redir1.sub, redir2.sub
  - External command usage hints: echo
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Redirection tests depend on clean filesystem state and predictable file descriptors.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 142 bytes, 8 lines.
