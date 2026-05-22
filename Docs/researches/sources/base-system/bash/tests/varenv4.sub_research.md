# Research: sources/base-system/bash/tests/varenv4.sub

## Purpose
Exercises `declare -g` and `declare -ga` interactions with existing local variables and dynamic variable names.

## Important symbols/config
- First scenario: `f` has local arrays `v/w`; `g` uses `declare -ga "$aux=( asdf fdsa )"` and `declare -ga w=(...)`.
- Second scenario: local scalars `v/w`; `g` uses `declare -g w=one` and dynamic `declare -g "$aux=two"`.
- Error-propagation check: `aaa` declares global indexed array `unique`, `bbb` redeclares as associative (`-A`), prints `$?`.

## Dependencies
- Bash global declaration flags (`-g`, `-ga`, `-A`), nameref-like indirection via variable-containing-name string.

## Integration role
Covers scope override behavior and failure status propagation when incompatible attributes are reapplied.

## Risks
- Type flip (`-a` to `-A`) is expected to error; downstream scripts must not ignore exit status.
- Dynamic declaration strings are easy injection points if adapted unsafely.

## Study notes
- Compare printed values in `g`, `f`, and `FIN` lines to track true mutation target.
