# Research: sources/base-system/bash/tests/array7.sub

- Purpose: subtest script consumed by a .tests driver in the Bash test corpus vendored under sources/base-system/bash/tests.
- Important symbols/config: arithmetic evaluation, command substitution
- Dependencies: No explicit sibling file names referenced; depends primarily on Bash runtime and shared harness conventions.
- Integration role: Works with same-prefix test artifacts where .tests drives execution, .sub contains scenario logic, and .right captures expected stdout/stderr.
- Risks: Edge-case parser/expansion behavior may change with option toggles and patch revisions.
- Study notes:
  - Metadata: size=297 bytes; lines=14; type=ASCII text; sha256=200cf47a4c564ef9eb6ad2401e57bef2cde3778e87cd2b441657378ad7ee20b5.
  - Representative line(s): LNAME=nordholz
echo ${LNAME[$(( 0 ))]//h/!}
  - Adjacent context to review together: array7* in sources/base-system/bash/tests.
