# Research: sources/base-system/bash/eval.c

## Purpose
Implements core read-parse-execute loops and prompt-time command execution for Bash, including timeout handling and some interactive integration behavior.

## Important Symbols / Functions
- Main loops:
  - `reader_loop` executes until EOF/jump conditions.
  - `pretty_print_loop` parses and prints normalized command text.
- Parse/read path:
  - `parse_command` runs traps, optional `PROMPT_COMMAND`, parser (`yyparse`), and here-doc gathering.
  - `read_command` sets prompt level, optional `TMOUT` alarm, and invokes `parse_command`.
- Prompt helpers:
  - `execute_prompt_command` supports string or indexed-array `PROMPT_COMMAND` (assoc arrays rejected).
  - `execute_array_command` (under `ARRAY_VARS`) dispatches each array element.
- Interactive utilities:
  - `send_pwd_to_eterm` emits emacs-term directory escape sequence.
  - `alrm_catcher` handles idle timeout auto-logout.

## Dependencies
- Parser/executor globals and APIs: `global_command`, `read_command`, `execute_command`, `dispose_command`, `yyparse`, trap APIs.
- Optional modules by compile flags: `HISTORY`, `JOB_CONTROL`, `ARRAY_VARS`, `READLINE`, `PROCESS_SUBSTITUTION`.
- Uses longjmp-style control flow (`setjmp_nosigs(top_level)`) with jump codes (`ERREXIT`, `DISCARD`, `EXITPROG`, etc.).

## Integration Role
This is the orchestrator connecting input subsystem, parser, trap handling, execution engine, and command-object lifecycle. It is one of the highest-impact control-flow files in Bash.

## Risks
- Complex jump/cleanup control flow can leak state if new paths fail to dispose `current_command` or restore signal masks.
- `PROMPT_COMMAND` execution timing affects user-visible latency and side effects before each prompt.
- Timeout signal handling (`TMOUT`) can surprise users/scripts if enabled in unintended contexts.
- Feature-gated behavior (array prompt commands, job-control cleanup) can diverge between builds.

## Study Notes
- For execution-loop bugs, trace `reader_loop` cases for each jump code and verify cleanup ordering.
- For prompt anomalies, inspect `parse_command` gating conditions around interactivity and alias expansion state.
