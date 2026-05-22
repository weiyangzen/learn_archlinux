# Research: sources/base-system/bash/tests/array32.sub

- Purpose: subtest script consumed by a .tests driver in the Bash test corpus vendored under sources/base-system/bash/tests.
- Important symbols/config: indexed arrays, arithmetic evaluation, command substitution, input/read builtins, variable attributes
- Dependencies: No explicit sibling file names referenced; depends primarily on Bash runtime and shared harness conventions.
- Integration role: Works with same-prefix test artifacts where .tests drives execution, .sub contains scenario logic, and .right captures expected stdout/stderr.
- Risks: Edge-case parser/expansion behavior may change with option toggles and patch revisions.
- Study notes:
  - Metadata: size=1985 bytes; lines=98; type=ASCII text; sha256=93043d5f9fe281efc2deaeb1e9e1749d98ead89c688b7b4990dffb480784ca72.
  - Representative line(s): export subscript='$(echo INJECTION! >&2 ; echo 0)'
shopt -s array_expand_once
  - Adjacent context to review together: array32* in sources/base-system/bash/tests.
