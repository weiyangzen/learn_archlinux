# Research: sources/base-system/bash/tests/heredoc.right

## Purpose
Expected-output golden file used to compare runtime behavior of the matching test driver/subtests.

## File Profile
- Path: sources/base-system/bash/tests/heredoc.right
- Type: Ruby script text, ASCII text
- Size: 2537 bytes
- Line count: 168

## Important Symbols / Configuration
- Declared functions: 33:fff () ,44:fff ()  55:foo () ,134:foo ()  145:foo () 
- Notable assignments / env toggles:
  - 41:    aa=1
  - 52:    aa=1

## Dependencies & Calls
  - 35:    ed ${TMPDIR}/foo <<ENDOFINPUT > /dev/null
  - 46:    ed ${TMPDIR}/foo <<ENDOFINPUT > /dev/null
  - 58:    cat <<END
  - 62:    cat <<EOF
  - 74:./heredoc3.sub: line 20: warning: here-document at line 18 delimited by end-of-file (wanted `EOF')
  - 76:./heredoc3.sub: line 26: warning: here-document at line 24 delimited by end-of-file (wanted `EOF')
  - 78:./heredoc3.sub: line 32: warning: here-document at line 30 delimited by end-of-file (wanted `EOF')
  - 80:./heredoc3.sub: line 38: warning: here-document at line 36 delimited by end-of-file (wanted `EOF')
  - 97:./heredoc3.sub: line 98: warning: here-document at line 96 delimited by end-of-file (wanted `EOF')
  - 98:./heredoc3.sub: line 99: syntax error: unexpected end of file from `(' command on line 96
  - 127:./heredoc7.sub: line 17: warning: command substitution: 1 unterminated here-document
  - 129:./heredoc7.sub: line 21: after: command not found

## Integration Role
Serves as approval baseline for regression detection when running the matching tests entrypoint.

## Risks
- Snapshot output is sensitive to locale, terminal quoting, and exact Bash diagnostics; drift may be expected across platforms.

## Study Notes
- Opening context (first lines):
```text
    a
    b
    c
    a
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
