# Research: sources/base-system/util-linux/tests/expected/login/logindefs

Source group: `group-009343-d391b1ea3198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/util-linux/tests/expected/login/islocal](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/expected/login/islocal)

- **Purpose**
  - Golden output for a login-related `islocal` test: each line encodes expected classification as `0|1:<input>`.

- **Important symbols/configuration**
  - `1:` and `0:` are the key result markers (likely pass/fail of “is local” for each candidate token).
  - Test inputs include edge-like names: empty (`0:`), short (`1:al`), long-ish (`1:long`), near-collisions (`1:nobody` vs `0:nobo`, `0:znobody`), and malformed-like tokens (`0:malformed`, `1:nonl`).

- **Dependencies**
  - Depends on the corresponding `islocal` test binary/script output format matching this file byte-for-byte.
  - Coupled to fixture user/token set used by the login test harness.

- **Integration role**
  - Acts as regression oracle for login-name locality/classification behavior in util-linux tests.

- **Risks**
  - Very brittle to formatting/output changes (prefix, colon, ordering).
  - Ambiguous semantics without test source: values are clear, rationale per name is not.
  - Edge-case coverage is implicit; maintainers may misread “why” behind specific `0/1` decisions.

- **Study notes**
  - Next file to read for meaning: the test driver that generates `islocal` output (to map `0/1` to exact function semantics).

---

### [sources/base-system/util-linux/tests/expected/login/logindefs](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/expected/login/logindefs)

- **Purpose**
  - Golden output for login.defs parsing/lookup behavior, including raw reads from `logindefs.data` and macro/key retrieval behavior.

- **Important symbols/configuration**
  - `logindefs.data: $KEY: 'value'` lines show parsed values for keys such as `$END`, `$EMPTY`, `$CRAZY*`, `$BOOLEAN`, `$NUMBER`, `$STRING`, `$HELLO_WORLD`.
  - Follow-up `$KEY: 'value'` lines appear to validate lookup/default logic:
    - `$BOOLEAN` returns `'Y'` (normalized from `'yEs'` in source).
    - `$EMPTY` returns `''` even though source print shows `'(null)'` in one context.
    - `$UNKNOWN` resolves to `'DEFAULT'`.

- **Dependencies**
  - Depends on `logindefs.data` fixture contents and parser/normalizer behavior in login code.
  - Depends on exact output quoting and key ordering expected by harness.

- **Integration role**
  - Regression contract for config parsing, normalization, null/empty handling, and fallback-default behavior in login.defs support.

- **Risks**
  - Null-vs-empty semantics are subtle (`'(null)'` vs `''`) and easy to regress.
  - Case normalization for booleans (`yEs` -> `Y`) can break with parser changes.
  - Output order assumptions may cause false failures if implementation changes iteration strategy.

- **Study notes**
  - Verify parser code paths for:
    - key normalization rules,
    - boolean canonicalization,
    - unknown-key default handling,
    - distinction between missing, null, and empty values.

