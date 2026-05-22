# Research: sources/base-system/bash/tests/varenv18.sub

## Purpose
Exercises local array initialization and copy semantics when a global array exists, including indirect expansion (`${!name}`) under `set -u`.

## Important symbols/config
- Global `arr=(zero one two)` and scalar `four=four`.
- `f`: `local -a arr=("${arr[@]}")`, appends elements, prints with `declare -p`.
- `f1`: `local -a arr=(three $four five)` tests unquoted scalar in array literal.
- `set -u` and `name='arr[@]'`.
- `f2`: `local -a arr=("${!name}")` tests indirect array retrieval.

## Dependencies
- Bash array support, `local -a`, indirect parameter expansion, nounset mode.

## Integration role
Part of variable-environment regression coverage to ensure local array handling does not corrupt global state and indirect expansion remains valid in strict mode.

## Risks
- `$four` is unquoted in one array literal; behavior depends on splitting rules.
- Assumes Bash-specific array + `local` semantics; non-portable to POSIX `sh`.

## Study notes
- Compare `declare -p arr` inside/outside function to validate scope isolation.
- `set -u` combined with `${!name}` is the key edge case being guarded.
