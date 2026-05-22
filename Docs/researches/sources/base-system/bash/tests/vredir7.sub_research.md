# Research: sources/base-system/bash/tests/vredir7.sub

## Purpose
Extends fd swizzle testing to array-indexed fd holders (`fd[0]`, `fd[1]`) and explicit cleanup.

## Important symbols/config
- `swizzle` allocates `fd[0]` and `fd[1]` from stdio.
- Moves to `stdin/stdout` with close-on-move.
- Reads/writes test line `a`, prints function definition.
- Closes both array-held fds and stdin/stdout vars explicitly.

## Dependencies
- Bash arrays, varredir with parameter expansion in fd position.

## Integration role
Catches parsing/runtime issues when fd variable names include array subscripts.

## Risks
- Descriptor close direction typo risk (`exec {fd[1]}<&-` uses input close op for output fd).
- Complex fd state may hide leaks without harness cleanup.

## Study notes
- Useful reference for legal syntax combining `{var}` with `${fd[0]}` expansions.
