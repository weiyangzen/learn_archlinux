# Research: sources/base-system/nftables/tests/shell/testcases/rule_management/dumps/0002addinsertlocation_1.json-nft

Source group: `group-004245-584a0b8b5503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `0001addinsertposition_0.json-nft`
- **Purpose:** Expected JSON dump after an add/insert-by-position rule-management case.
- **Important symbols/config:** `table ip t`, `chain c`; three rules in order: `drop`, `accept`, `accept`; `json_schema_version: 1`.
- **Dependencies:** nft JSON output format (`nft -j list ruleset` style), schema v1, test harness comparing dumps.
- **Integration role:** Machine-readable oracle for rule ordering semantics.
- **Risks:** All rule `handle` values are `0` placeholders, so this file validates content/order, not stable runtime handles.
- **Study notes:** Compare with matching `.nft` to confirm serializer parity and preserved rule sequence.

### `0001addinsertposition_0.nft`
- **Purpose:** Human-readable expected ruleset for the same add/insert-position scenario.
- **Important symbols/config:** `table ip t { chain c { drop; accept; accept; } }`.
- **Dependencies:** nft native syntax parser/pretty-printer.
- **Integration role:** Text oracle paired with JSON oracle for dual-format validation.
- **Risks:** Duplicate `accept` rules make position-sensitive assertions easy to break if normalization reorders.
- **Study notes:** Use as quick visual baseline for ordering behavior.

### `0002addinsertlocation_1.json-nft`
- **Purpose:** Expected JSON after add/insert-by-location case variant.
- **Important symbols/config:** Same `ip/t/c`; two `accept` rules only.
- **Dependencies:** JSON schema v1 + rule management test runner.
- **Integration role:** Validates resulting chain contents for a location-based insertion path.
- **Risks:** Homogeneous rules (`accept`, `accept`) can hide mistaken insertion target unless count/order are checked.
- **Study notes:** Contrast with `0001*` to see effect of insertion mode on final rule set.

### `0002addinsertlocation_1.nft`
- **Purpose:** Text-form oracle for `0002` scenario.
- **Important symbols/config:** Chain contains exactly two `accept` statements.
- **Dependencies:** nft syntax backend.
- **Integration role:** Human diff target in shell testcase dumps.
- **Risks:** Visual sameness of duplicate actions can mask accidental deduplication bugs.
- **Study notes:** Verify line count in chain, not just action type.

### `0003insert_0.json-nft`
- **Purpose:** Expected JSON for insert operation with match set/ranges and subsequent actions.
- **Important symbols/config:** Rule 1 matches `tcp sport` against two ranges (`3478-3497`, `16384-16387`), then `masquerade`, `drop`, `accept`.
- **Dependencies:** Expression encoding for `match`, `payload`, `set/range`; NAT keyword support (`masquerade`).
- **Integration role:** Exercises non-trivial expression serialization plus insertion order.
- **Risks:** Range encoding and proto-field mapping (`tcp/sport`) are common parser/serializer mismatch points.
- **Study notes:** Good specimen for studying JSON AST shape for range sets.

### `0003insert_0.nft`
- **Purpose:** Text-form oracle of the same insert case.
- **Important symbols/config:** `tcp sport { 3478-3497, 16384-16387 }`, then `masquerade`, `drop`, `accept`.
- **Dependencies:** nft set-literal and range syntax.
- **Integration role:** Confirms readable rendering of JSON expression tree.
- **Risks:** NAT statement placement is semantically important; reordering would change behavior.
- **Study notes:** Map each textual rule line to one JSON `expr` block in paired file.

### `0004replace_0.json-nft`
- **Purpose:** Expected JSON for a replace case involving sets and composite address matches.
- **Important symbols/config:** Defines sets `s1` and `s2` (`s2` has `flags: ["interval"]`); rule matches `ip saddr @s2` and `ip daddr` in literal set `{3.3.3.3,4.4.4.4}`.
- **Dependencies:** Set object schema, named set references (`@s2`), payload fields `saddr/daddr`.
- **Integration role:** Validates rule replacement when dependent objects (sets) are present.
- **Risks:** Unused `s1` may be intentional coverage for object retention; cleanup optimizations could wrongly remove it.
- **Study notes:** Focus on distinction between named set reference and inline literal set.

### `0004replace_0.nft`
- **Purpose:** Text-form oracle for replace-with-sets scenario.
- **Important symbols/config:** `set s1`, `set s2 flags interval`, chain rule `ip saddr @s2 ip daddr { 3.3.3.3, 4.4.4.4 }`.
- **Dependencies:** nft set declaration grammar and chained match syntax.
- **Integration role:** Ensures parser/pretty-printer keeps set declarations and rule expression intact.
- **Risks:** If formatter rewrites set ordering or spacing, strict textual tests may fail despite semantic equivalence.
- **Study notes:** Useful for learning compact combined-match style in nft syntax.

### `0005replace_1.json-nft`
- **Purpose:** Expected JSON for a replace variant yielding only table/chain skeleton.
- **Important symbols/config:** Metainfo + `table ip t` + empty `chain c`; no rules/sets.
- **Dependencies:** Base ruleset object emission even when chain is empty.
- **Integration role:** Regression check for replace operation that removes rule content.
- **Risks:** Tests may conflate “empty chain” with “deleted chain”; this file clearly expects chain retained.
- **Study notes:** Treat as minimal non-empty ruleset structure.

### `0005replace_1.nft`
- **Purpose:** Text oracle for empty-chain replace result.
- **Important symbols/config:** `table ip t { chain c { } }`.
- **Dependencies:** Pretty-printer handling of empty chain blocks.
- **Integration role:** Confirms structural persistence after replacement.
- **Risks:** Pretty-printer style changes (brace placement) can affect strict diff tests.
- **Study notes:** Pair with JSON to see identical semantic state across formats.

### `0006replace_1.json-nft`
- **Purpose:** Duplicate minimal replace outcome for another test path/id.
- **Important symbols/config:** Same as `0005replace_1.json-nft` (metainfo + table/chain only).
- **Dependencies:** Same serialization path; likely different command sequence in parent testcase.
- **Integration role:** Verifies convergent final state from alternate replace invocation.
- **Risks:** Duplicate fixtures can drift if one is updated without the other.
- **Study notes:** Good candidate for fixture deduplication review (outside this file).

### `0006replace_1.nft`
- **Purpose:** Text counterpart for `0006` minimal replace result.
- **Important symbols/config:** Empty chain in `table ip t`.
- **Dependencies:** nft text serializer.
- **Integration role:** Oracle for alternate replace flow ending in empty chain.
- **Risks:** Same as `0005` text fixture; duplicate maintenance burden.
- **Study notes:** Compare with `0005` to confirm intentional duplication.

### `0007delete_0.json-nft`
- **Purpose:** Expected JSON after delete scenario retaining one rule.
- **Important symbols/config:** `table ip t`, `chain c`, single `drop` rule.
- **Dependencies:** Delete operation correctness + JSON rule list output.
- **Integration role:** Checks selective deletion where one rule remains.
- **Risks:** If deletion criteria are index/handle-sensitive, placeholder handles (`0`) reduce direct traceability in fixture.
- **Study notes:** Validate remaining-rule identity via expression content (`drop`), not handle.

### `0007delete_0.nft`
- **Purpose:** Text oracle for delete case with one remaining rule.
- **Important symbols/config:** Chain has only `drop`.
- **Dependencies:** nft textual rendering for simple terminal action.
- **Integration role:** Human-readable check of post-delete state.
- **Risks:** Simple fixture may not catch subtle metadata regressions (counters/comments not present).
- **Study notes:** Use alongside richer fixtures for full deletion semantics coverage.

### `0008delete_1.json-nft`
- **Purpose:** Expected JSON for delete variant leaving chain empty.
- **Important symbols/config:** Only table + chain objects remain.
- **Dependencies:** Delete semantics preserving container objects.
- **Integration role:** Ensures deletion clears rules without dropping chain/table.
- **Risks:** Behavior differs from “flush table” or “delete chain”; tests must keep operation intent explicit upstream.
- **Study notes:** Minimal state useful to test idempotent post-delete operations.

### `0008delete_1.nft`
- **Purpose:** Text-form empty-chain delete result.
- **Important symbols/config:** Empty `chain c` under `table ip t`.
- **Dependencies:** Formatter for empty chains.
- **Integration role:** Paired text oracle for `0008`.
- **Risks:** Same structural ambiguity risk as JSON unless operation context is checked in testcase driver.
- **Study notes:** Compare with `0005/0006` empties to see shared terminal state across operations.

### `0009delete_1.json-nft`
- **Purpose:** Another delete variant converging to empty chain.
- **Important symbols/config:** Metainfo + table/chain only.
- **Dependencies:** Alternate delete path in testcase logic.
- **Integration role:** Confirms equivalent final ruleset across different delete command forms.
- **Risks:** Redundant fixture maintenance; accidental divergence can create false negatives.
- **Study notes:** Check corresponding test script to learn why both `0008` and `0009` are needed.

### `0009delete_1.nft`
- **Purpose:** Text counterpart of `0009` empty delete result.
- **Important symbols/config:** Empty `chain c`.
- **Dependencies:** nft printer consistency.
- **Integration role:** Human-readable oracle for alternate delete flow.
- **Risks:** Same as other empty-chain fixtures.
- **Study notes:** Semantically identical to several neighboring fixtures; distinction is scenario provenance.

### `0010replace_0.json-nft`
- **Purpose:** Expected JSON where only `metainfo` remains (no tables/chains).
- **Important symbols/config:** `nftables` array contains just schema/version metadata.
- **Dependencies:** Replace behavior capable of removing full ruleset content.
- **Integration role:** Boundary-case oracle for “effectively empty ruleset.”
- **Risks:** Distinguishing this from parse failure or truncated output is important; metainfo presence is the anchor.
- **Study notes:** Treat as canonical “zero objects” JSON dump.

### `0010replace_0.nft`
- **Purpose:** Text oracle for completely empty ruleset.
- **Important symbols/config:** Empty file content.
- **Dependencies:** Serializer behavior when no objects exist.
- **Integration role:** Confirms replace path can yield no textual declarations.
- **Risks:** Empty-file handling in tooling (newline normalization, diff tools) can create brittle checks.
- **Study notes:** Pair with JSON metainfo-only file to avoid ambiguity.

### `0011reset_0.json-nft`
- **Purpose:** Large reset scenario fixture covering multi-table, multi-chain, counters, dynamic set elements, and update action.
- **Important symbols/config:**  
  - `table ip t` with chains `c`, `c2`; `table inet t` with chain `c`; `table ip t2` with chain `c2`.  
  - Dynamic set `s` (`type ipv4_addr`, `size 65535`, `flags ["dynamic"]`, per-element counter).  
  - Rule expression includes `counter`, `set op:update` using `ip saddr` into `@s`, plus `accept/drop`.
- **Dependencies:** Advanced nft JSON AST for stateful objects (counters, dynamic sets, update op), cross-family table support (`ip`, `inet`).
- **Integration role:** High-coverage regression anchor for reset-related behavior and state normalization.
- **Risks:** Counter values and element metadata are stateful; test stability depends on deterministic snapshot expectations.
- **Study notes:** Best file in this group for understanding complex nft JSON object model and rule `expr` sequencing.

### `0011reset_0.nft`
- **Purpose:** Text-form equivalent of the complex reset fixture.
- **Important symbols/config:**  
  - Dynamic set declaration with `counter` and element `1.1.1.1 counter packets 1 bytes 11`.  
  - Rule `counter ... update @s { ip saddr } accept` demonstrates in-rule dynamic set update.  
  - Multiple tables/families/chains with counter-prefixed terminal actions.
- **Dependencies:** nft syntax for dynamic sets, counters, and update statements.
- **Integration role:** Readable oracle for verifying complex reset output against JSON AST.
- **Risks:** Minor formatting/comment differences (e.g., `# count 1`) may be printer-version sensitive.
- **Study notes:** Use this as the primary human-readable teaching example for reset semantics.

### `0012destroy_0.json-nft`
- **Purpose:** Expected JSON for destroy scenario leaving table/chain skeleton.
- **Important symbols/config:** `table ip t`, empty `chain c`, no rules.
- **Dependencies:** Destroy operation semantics as exercised by testcase (exact command context outside this fixture).
- **Integration role:** Endpoint oracle for rule-management “destroy” path.
- **Risks:** Filename suggests destructive action, but resulting state is not fully empty; operation scope must be confirmed from testcase script.
- **Study notes:** Interpret cautiously: fixture alone shows outcome, not command granularity.

### `0012destroy_0.nft`
- **Purpose:** Text counterpart of destroy scenario result.
- **Important symbols/config:** Empty chain under `table ip t`.
- **Dependencies:** nft text output of minimal remaining structure.
- **Integration role:** Final human-readable dump in this sequence.
- **Risks:** Same ambiguity as JSON about what exactly was destroyed (rule vs chain vs table) without parent test command.
- **Study notes:** Cross-check with testcase driver when analyzing destroy semantics in detail.

