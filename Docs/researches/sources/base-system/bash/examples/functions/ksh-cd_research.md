# Research: sources/base-system/bash/examples/functions/ksh-cd
- Purpose: Reimplements ksh-style `cd` including substitution form `cd old new`.
- Important symbols/config: Parses `-L/-P`; on two args substitutes `${PWD//$old/$new}` then changes directory and echoes new `PWD`.
- Dependencies: Bash `getopts`, parameter substitution, builtin `cd`.
- Integration role: Compatibility utility for users expecting Korn shell navigation semantics.
- Risks: Overrides standard `cd` behavior if sourced globally; substitution semantics can be surprising with multiple matches.
- Study notes: Same core implementation is embedded in broader `kshenv` profile script.
