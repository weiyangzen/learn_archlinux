# Research: sources/base-system/bash/tests/varenv22.sub

## Purpose
Checks `FUNCNAME` visibility in `trap` handlers across `parse_and_execute` contexts (`-c`, `eval`, heredoc script body).

## Important symbols/config
- Runs `${THIS_SH} -c 'trap ...; f(){ exit;}; f' bash`.
- Runs `${THIS_SH}` with heredoc containing `eval "trap ..."`.
- Runs non-`eval` heredoc variant.
- Final in-process `trap 'echo trap:$FUNCNAME' EXIT; f(){ exit;}; f` (must be last).

## Dependencies
- `${THIS_SH}` harness variable, `trap`, `FUNCNAME`, function exit behavior.

## Integration role
Ensures consistent debug/introspection semantics for trap execution paths driven by runtime parsing APIs.

## Risks
- Heavy dependence on harness and invocation style; output order can vary if shell startup behavior changes.

## Study notes
- Distinction between parse-and-execute and normal execution is the core behavioral axis.
