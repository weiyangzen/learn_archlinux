# Research: sources/base-system/bash/tests/attr.right

- Purpose: This file is a golden expected-output fixture within the Bash upstream test corpus vendored in this repository.
- Important symbols/config: indexed arrays, variable attributes
- Dependencies: attr.tests,attr1.sub
- Integration role: Participates in  validation flow where  orchestrate execution,  provide focused cases, and  provide expected output baselines.
- Risks: Golden output can become stale across Bash version, locale, or formatting changes, causing false negatives.
- Study notes:
  - File metadata: size=1146 bytes; lines=37; type=ASCII text; sha256=7353d3b306723871486c97a185789e9c1d53856ac4fab5d964a6282657873872.
  - Representative content lines:
- `after f1:declare -ar a=([0]="1")`
- `./attr.tests: line 17: f2: a: readonly variable`
- `after f2:declare -ar a=([0]="1")`
  - Review together with same-prefix siblings (for example ) to map scenario input-to-output expectations.
