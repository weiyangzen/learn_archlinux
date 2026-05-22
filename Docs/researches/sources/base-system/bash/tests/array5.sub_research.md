# Research: sources/base-system/bash/tests/array5.sub

- Purpose: subtest script consumed by a .tests driver in the Bash test corpus vendored under sources/base-system/bash/tests.
- Important symbols/config: indexed arrays
- Dependencies: No explicit sibling file names referenced; depends primarily on Bash runtime and shared harness conventions.
- Integration role: Works with same-prefix test artifacts where .tests drives execution, .sub contains scenario logic, and .right captures expected stdout/stderr.
- Risks: Edge-case parser/expansion behavior may change with option toggles and patch revisions.
- Study notes:
  - Metadata: size=1038 bytes; lines=47; type=ASCII text; sha256=3f3daddaca0efcee40fbc8d7547a8bf506383380b15d0a6f28b8e88d33347d6a.
  - Representative line(s): : ${TMPDIR:=/tmp}
mkdir $TMPDIR/bash-test-$$
  - Adjacent context to review together: array5* in sources/base-system/bash/tests.
