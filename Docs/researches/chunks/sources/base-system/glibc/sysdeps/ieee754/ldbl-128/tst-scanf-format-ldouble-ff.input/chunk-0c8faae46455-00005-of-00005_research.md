## CHUNK Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ff.input` (chunk `chunk-0c8faae46455-00005-of-00005`)

**Purpose**
- This tail chunk is the high-width stress section for uppercase `%LF` long-double scanning on `ldbl-128`.
- It validates that extremely long decimal tokens are parsed to the expected binary128 value, with correct assignment result and consumed-character count.

**Important symbols/configuration**
- Record protocol (from the shared scanf test skeleton):  
  `%...LF:<input>:<result>:<count>[:<expected-value>]:`
- `*` suppression rows (`%*5000LF`) intentionally expect `result=0` and omit `<expected-value>`.
- Width under test here is `5000`, so token truncation should not occur for these inputs.
- Key expected normalized outputs in this chunk:
  - `0x1.1a2b3c4d5e6f78091a2b3c4d5e6fp12346`
  - `0x1.ffffffffffffffffffffffffffffp16383` (max finite binary128)
  - `inf` for `+/-INFINITY`
- Observed large `count` checks (e.g., `3719`, `3722`, `4935`, `4938`) assert exact `%lln` behavior.

**Dependencies**
- Consumed by the `tst-scanf-format` skeleton driver in `stdio-common`, which checks return value, `%lln` count, and parsed value.
- Value comparison for real types uses the real-format verifier logic (`tst-scanf-format-real.h`) with canonical hex/special-value parsing.
- ABI-dependent expectations rely on `ldbl-128` semantics.

**Integration role**
- Acts as regression oracle for:
  - long-token decimal-to-binary128 rounding,
  - sign handling and leading-zero variants,
  - exact input-consumption accounting,
  - assignment suppression behavior,
  - special token acceptance (`INFINITY`).

**Risks**
- Very brittle to parser/tokenization changes because counts are exact.
- Hand-maintained giant literals are typo-prone and hard to review.
- Performance-sensitive path: huge-width, huge-digit scans can expose O(n²)-style regressions if implementation changes.

**Study notes**
- Read rows in pairs: `%5000LF` vs `%*5000LF` for the same input.
- Compare same numeric payload with formatting variants (`+`, leading `0`, trailing `.0`) to understand `count` deltas.
- The file ending with `+INFINITY` rows marks completion of extreme finite + special-value coverage for this width tier.
