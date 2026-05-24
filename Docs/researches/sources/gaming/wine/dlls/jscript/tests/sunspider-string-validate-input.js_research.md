# Research: sources/gaming/wine/dlls/jscript/tests/sunspider-string-validate-input.js

Source group: `group-018941-69c640971eaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/jscript/tests/sunspider-regexp-dna.js`

- **Purpose**: SunSpider regex benchmark workload using large FASTA-like DNA input; stresses regex match/replace performance and memory behavior.
- **Important symbols/config**:
  - `dnaInput`: huge embedded sequence corpus, then tripled (`dnaInput = dnaInput + dnaInput + dnaInput`).
  - `seqs`: 9 regex variants (case-insensitive/global) for motif counting.
  - `subs`: ambiguity-code substitution map (`B,D,H,K,M,N,R,S,V,W,Y` to grouped alternations).
  - `ilen`/`clen`: input length before/after stripping headers/newlines.
- **Core flow**:
  1. Remove FASTA headers/newlines via `replace(/>.*\n|\n/g,"")`.
  2. Count motif matches with `dnaInput.match(seqs[i])`.
  3. Apply substitutions with repeated `replace(k, subs[k])`.
- **Dependencies**: only JS built-ins (`RegExp`, `String.replace`, `String.match`); no external modules.
- **Integration role**: test input for Wine `jscript` SunSpider suite; validates and benchmarks regex-heavy behavior of the engine.
- **Risks/quirks**:
  - `dnaOutputString` declared but not initialized, so concatenation starts from `"undefined..."`.
  - `for (i in seqs)` / `for (k in subs)` iterates enumerable properties, not just indexes/own keys in hostile environments.
  - Substitutions are **non-global** (`replace(k, ...)`), matching the inline `FIXME`; only first occurrence per symbol replaced.
- **Study notes**: good file to inspect regex engine compatibility/perf gaps (global matching, alternation handling, large-string processing).

---

### `sources/gaming/wine/dlls/jscript/tests/sunspider-string-base64.js`

- **Purpose**: Base64 encode/decode benchmark adapted from Mozilla XML-RPC client code; stresses string indexing, bit operations, and loops.
- **Important symbols/config**:
  - `toBase64Table` and `base64Pad` (`=`) define encoding alphabet/padding.
  - `toBinaryTable`: 7-bit ASCII lookup table for decode.
  - `toBase64(data)`: 3-byte to 4-char encoding with padding handling.
  - `base64ToString(data)`: streaming 6-bit decode with `leftdata/leftbits`.
- **Core flow**:
  1. Build random lowercase string `str` (~8192 chars).
  2. For sizes 8192 and 16384: encode, decode, then double string.
  3. Null out `toBinaryTable` at end.
- **Dependencies**:
  - JS built-ins (`charCodeAt`, `String.fromCharCode`, bitwise ops, `Math.random`).
  - Uses `Components.Exception(...)` on corruption path (Mozilla/XPCOM-style object).
- **Integration role**: SunSpider string microbenchmark in Wine tests, primarily for throughput and correctness of base64-related string/bit manipulation.
- **Risks/quirks**:
  - `Components.Exception` may be environment-specific; if corruption path is hit outside compatible host, it can fail differently.
  - Random input means run-to-run data differs, but workload shape is stable.
  - Comment says “array of integers” but function actually expects string data.
- **Study notes**: useful for checking edge correctness around padding and for profiling bitwise-heavy decode loops in the JS engine.

---

### `sources/gaming/wine/dlls/jscript/tests/sunspider-string-validate-input.js`

- **Purpose**: Synthetic input-validation workload (email + ZIP checks) for string ops, regex testing, and branch-heavy loops.
- **Important symbols/config**:
  - Global arrays: `letters`, `numbers`, `colors` (only `letters` actively used).
  - `doTest()` runs 4000 email validations + 4000 ZIP validations.
  - Email regex: `/^[a-zA-Z0-9\-\._]+@[a-zA-Z0-9\-_]+(\.?[a-zA-Z0-9\-_]*)\.[a-zA-Z]{2,3}$/`.
  - `endResult` accumulates text output via `addResult`.
- **Core flow**:
  1. Generate random usernames (`makeName(6)`), alternate valid/invalid `@` formatting.
  2. Validate by regex and append message.
  3. Generate 4-char numeric-ish strings, alternate valid/invalid ZIP suffix.
  4. Validate characters and max length, append message.
- **Dependencies**: pure JS built-ins (`Math.random`, string concat/charAt, regex `.test()`).
- **Integration role**: SunSpider-style benchmark case for common validation logic; exercises interpreter/runtime string handling under many iterations.
- **Risks/quirks**:
  - Many undeclared variables (`username`, `email`, some `r`) leak to global scope.
  - `makeNumber` uses `Math.floor(9*Math.random())`, so digits are `0..8` (never `9`).
  - `numbers` and `colors` are dead data here.
  - Large `endResult` concatenation can dominate memory/time and mask pure validation cost.
- **Study notes**: good candidate for understanding legacy JS patterns (implicit globals, repeated string concatenation) and how they impact engine behavior/perf.

