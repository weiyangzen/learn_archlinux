# Research: sources/input/libxkbcommon/test/data/extra/rules/partial.post

Source group: `group-022772-eebb02fb530c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/extra/rules/partial.post`

**Purpose**
- Test-side rules fragment that maps `layout`/`option` inputs to `symbols` additions, likely used to validate merge/concatenation behavior in post-loaded rule fragments.

**Important symbols/configuration**
- Header `! layout[any] = symbols`:
  - `l2 = +extra-bis:%i` appends (`+`) symbols component `extra-bis` with variant placeholder `%i`.
- Header `! layout[any] option = symbols`:
  - `* opt:a = +a-bis:%i`
  - `* opt:b = +b:%i`
- `*` acts as wildcard for layout in option-qualified mapping.
- `%i` is an index/slot placeholder in XKB rules expansion.

**Dependencies**
- Depends on XKB rules parser semantics (header fields, wildcard matching, `%i` substitution, `+` append behavior).
- Depends on symbols definitions existing for `extra-bis`, `a-bis`, and `b` in test data.

**Integration role**
- Serves as a partial rules layer applied “post” other fragments, likely to verify additive symbol composition after baseline mappings are established.

**Risks**
- If `%i` expansion semantics change, these mappings may silently target wrong symbol group.
- Missing backing symbol files would produce resolution failures that look like parser issues.
- Wildcard `*` can mask specificity bugs if test expectations are too broad.

**Study notes**
- Compare with paired `partial.pre`/base rules to understand ordering expectations.
- Track whether tests assert final `symbols` chain order (important for append precedence).

---

## FILE: `sources/input/libxkbcommon/test/data/extra/rules/partial.pre`

**Purpose**
- Pre-fragment for test rules, focused on `model`-based mapping to `keycodes` and `symbols`, including repeated headers to test additive merge behavior.

**Important symbols/configuration**
- `! model = keycodes`
  - `m1 = m1-bis`
- Repeated `! model = keycodes`
  - `m1 = +m1-ter` appends additional keycodes mapping.
- `! model = symbols`
  - `m2 = m2`
- Repeated `! model = symbols`
  - `m2 = +m2-bis` appends symbols entry.
- Repetition of same matcher (`m1`, `m2`) across separate blocks is likely intentional to test rule accumulation, not replacement.

**Dependencies**
- Depends on parser handling of duplicate rule sections and cumulative `+` syntax.
- Depends on referenced components (`m1-bis`, `m1-ter`, `m2`, `m2-bis`) being present in test fixtures.

**Integration role**
- Provides early-stage (“pre”) mappings that should be combined with other fragments (including post fragments) to validate end-to-end rule resolution order.

**Risks**
- Ambiguity between overwrite vs append semantics can cause regressions if parser behavior changes.
- Duplicate section handling is a common edge case; brittle tests may fail across parser refactors.

**Study notes**
- Verify whether expected outputs distinguish `m1 = m1-bis + m1-ter` ordering explicitly.
- Useful probe case for “same key across multiple blocks” behavior in libxkbcommon rules engine.

