# Research: sources/base-system/bash/tests/array6.sub

- Purpose: subtest script consumed by a .tests driver in the Bash test corpus vendored under sources/base-system/bash/tests.
- Important symbols/config: case pattern matching, command substitution, case-modifying parameter expansion
- Dependencies: No explicit sibling file names referenced; depends primarily on Bash runtime and shared harness conventions.
- Integration role: Works with same-prefix test artifacts where .tests drives execution, .sub contains scenario logic, and .right captures expected stdout/stderr.
- Risks: Edge-case parser/expansion behavior may change with option toggles and patch revisions.
- Study notes:
  - Metadata: size=2133 bytes; lines=128; type=ASCII text; sha256=365606d9e92fdb3d5e128e3a367c95a0ca5b83a6a7a73bbd2cc3347c43e23db2.
  - Representative line(s): oIFS="$IFS"
a=(a b c)
  - Adjacent context to review together: array6* in sources/base-system/bash/tests.
