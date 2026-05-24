# Research: sources/base-system/lvm2/libdm/regex/parse_rx.h

Source group: `group-003849-06625d353a6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/libdm/regex/matcher.c`
- **Purpose:** Builds and executes a DFA matcher from parsed regex AST nodes (`rx_node`). Supports multiple patterns, returns best matching pattern index, and can fingerprint the resulting DFA.
- **Important symbols/config:**
  - `struct dm_regex`: owns DFA start state, AST tables (`nodes`, `charsets`), scratch structures, and lazy-state caches.
  - `struct dfa_state`: transition table `lookup[256]`, `bits` (set of regex positions), `final`.
  - `TARGET_TRANS` (`'\0'`): sentinel transition marking pattern boundary/final acceptance.
  - `HAT_CHAR` / `DOLLAR_CHAR`: synthetic start/end anchors consumed in `dm_regex_match`.
  - Core routines: `_calc_functions` (nullable/firstpos/lastpos/followpos), `_calc_state` (lazy DFA expansion), `dm_regex_create`, `dm_regex_match`, `dm_regex_fingerprint`.
- **Dependencies:** `parse_rx.h` AST/types, `ttree` for interning DFA states by bitset key, `dmlib` pool allocator + bitset ops + logging.
- **Integration role:** Runtime engine layered above parser; takes parsed tree and exposes public APIs for create/match/fingerprint.
- **Risks:**
  - Matcher mutates shared internal state during matching (lazy DFA build), so concurrent use of one `dm_regex*` is likely unsafe without external synchronization.
  - Assumes byte alphabet size 256 and uses reserved control chars (`0x02`, `0x03`, `'\0'`) semantically.
  - Recursion in AST preprocessing can be deep for pathological expressions.
- **Study notes:** Implements classic direct regex-to-DFA construction using `firstpos/lastpos/followpos`; DFA minimization is intentionally skipped, so fingerprints are structural, not language-canonical.

### `sources/base-system/lvm2/libdm/regex/parse_rx.c`
- **Purpose:** Tokenizes regex text, builds AST (`rx_node`) via recursive descent, then runs a tree optimizer to factor common prefixes/suffixes around `OR`.
- **Important symbols/config:**
  - `struct parse_sp`: parser scratch state (`cursor`, current token type, temporary charset bitset).
  - Tokenizer `_rx_get_token`: handles `[]`, ranges, negated classes, escapes (`\n \r \t`), `.`, grouping/operators.
  - Grammar stages: `_term` → `_closure_term` (`* + ?`) → `_cat_term` (concatenation) → `_or_term`.
  - Optimizer: `_optimise` + `_pass`, `_find_leftmost_common`, `_rotate_ors`, `_exchange_nodes`.
  - Guard in `_nodes_equal`: refuses transformations when charset contains `TARGET_TRANS`.
- **Dependencies:** `parse_rx.h` definitions, `dmlib` pools/bitsets/logging; optional DEBUG printer.
- **Integration role:** Front-end compiler for matcher; output AST shape directly impacts DFA size and ordering of finals.
- **Risks:**
  - Recursive parser/optimizer can hit stack limits on very large/deep patterns.
  - Optimizer uses in-place structure rewrites (`memcpy` of nodes), which is efficient but easy to break if node invariants change.
  - Right-recursive concatenation/or parsing may create skewed trees before optimization.
- **Study notes:** Operator precedence is conventional (`closure > concat > or`). Dot excludes CR/LF and NUL, not a pure “any byte”.

### `sources/base-system/lvm2/libdm/regex/parse_rx.h`
- **Purpose:** Shared regex AST/type contract between parser and matcher.
- **Important symbols/config:**
  - Node types enum: `CAT, STAR, PLUS, OR, QUEST, CHARSET`.
  - Sentinel chars: `HAT_CHAR=0x2`, `DOLLAR_CHAR=0x3`, `TARGET_TRANS='\0'`.
  - `struct rx_node`: syntax fields plus DFA-construction fields (`charset_index`, `nullable`, `firstpos/lastpos/followpos`, `final`).
  - Public APIs: `rx_parse_str`, `rx_parse_tok`.
- **Dependencies:** `dmlib` for `dm_bitset_t` and pool types.
- **Integration role:** Defines the ABI-like internal interface parser→matcher relies on.
- **Risks:** Sentinel-byte assumptions are global; changing them requires coordinated parser+matcher updates.
- **Study notes:** Header mixes syntax-tree and automaton metadata in one struct, enabling single-pass compilation later.

### `sources/base-system/lvm2/libdm/regex/ttree.c`
- **Purpose:** Implements a fixed-length tuple-key tree (`ttree`) mapping `unsigned int[klen]` keys to `void*` values.
- **Important symbols/config:**
  - `struct ttree { klen, mem, root }`.
  - Node links: `l/r` for BST among same tuple position; `m` for next tuple component.
  - APIs: `ttree_create`, `ttree_lookup`, `ttree_insert`.
- **Dependencies:** `dmlib` pool allocator and return/log macros.
- **Integration role:** Used by regex matcher to intern/reuse DFA states keyed by bitset word vectors (`m->bs + 1`, width-based key length).
- **Risks:**
  - Unbalanced BST behavior per tuple slot can degrade lookup/insert performance on adversarial key distributions.
  - No deletion API; lifetime bound to pool.
- **Study notes:** Data structure is a practical trie/BST hybrid for vector keys, optimized for allocator locality rather than balancing.

### `sources/base-system/lvm2/libdm/regex/ttree.h`
- **Purpose:** Public interface for tuple-tree utility used by regex subsystem.
- **Important symbols/config:** Forward `struct ttree`; constructor and lookup/insert prototypes.
- **Dependencies:** `dmlib` types/macros.
- **Integration role:** Minimal abstraction boundary so matcher does not depend on `ttree` internals.
- **Risks:** API is intentionally small; callers must ensure key length consistency with `ttree_create(klen)`.
- **Study notes:** `void*` payload keeps it generic; all ownership/lifetime comes from external pool policy.

