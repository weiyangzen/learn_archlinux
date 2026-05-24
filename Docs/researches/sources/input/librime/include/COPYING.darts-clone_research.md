# Research: sources/input/librime/include/COPYING.darts-clone

Source group: `group-022695-68b3e717ddb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/librime/include/COPYING.darts-clone`

- **Purpose:** BSD-3-Clause-style license text for bundled `darts-clone` code (Susumu Yata, 2008–2013).
- **Important symbols/configuration:** No code symbols; legal conditions include source/binary notice retention and non-endorsement clause (`<ORGANIZATION>` placeholder appears in text).
- **Dependencies:** Applies to redistributed `darts` sources/binaries and related documentation.
- **Integration role:** Governs how downstream projects can ship `darts-clone` components included under `librime/include`.
- **Risks:** Missing or incorrect attribution in packaging/docs can create compliance issues; placeholder wording should remain legally consistent with upstream license provenance.
- **Study notes:** Treat as third-party licensing artifact; verify build/distribution pipelines preserve this notice.

## FILE: `sources/input/librime/include/darts.h`

- **Purpose:** Full header-only implementation and public API for Darts-clone double-array trie/DAWG dictionary build + lookup.
- **Important symbols/configuration:**
  - `DARTS_VERSION "0.32"`.
  - Error macro `DARTS_THROW(...)` throws `Darts::Details::Exception` with file/line.
  - Core public type: `DoubleArrayImpl<...>` and alias `DoubleArray`.
  - Public operations: `build`, `open`, `save`, `exactMatchSearch`, `commonPrefixSearch`, `traverse`, `set_array`, `clear`.
  - Internal assumptions: 32-bit `int`/`unsigned int`; values must be non-negative (MSB used as flags).
  - Internal builders/utilities: `AutoArray`, `AutoPool`, `AutoStack`, `BitVector`, `Keyset`, `DawgBuilder`, `DoubleArrayBuilder`.
- **Dependencies:** Standard C/C++ headers only (`<cstdio>`, `<exception>`, `<new>`); no external runtime dependency in this header.
- **Integration role:** Supplies compact dictionary structure likely used by higher-level input method code for fast exact/prefix matching and automaton traversal; supports loading/saving serialized arrays and optional memory-mapped usage via `set_array`.
- **Risks:**
  - Strong data constraints: sorted keys required; duplicate handling is first-win; negative values rejected.
  - Type/ABI sensitivity: relies on 32-bit layout and bit packing.
  - Pointer/ownership edge: `set_array` uses external memory and will not free it.
  - Safety/perf tradeoff: raw indexing (`array_[node_pos]`) assumes valid structure; malformed input arrays can cause undefined behavior.
  - Exception message lifetime: `Exception` stores `const char*` only.
- **Study notes:**
  - Understand unit bit layout first (`has_leaf`, `label`, `offset`, `value`).
  - Follow build paths separately: keyset-only trie vs DAWG path when values are supplied.
  - Trace `arrange_*` and `find_valid_offset` for collision/placement logic.
  - Review return conventions: `traverse` uses `-2` (transition fail), `-1` (non-accept), `>=0` (value).

## FILE: `sources/input/librime/include/utf8.h`

- **Purpose:** Thin umbrella header for `utf8cpp`; exposes checked and unchecked UTF-8 utilities.
- **Important symbols/configuration:** Include guard `UTF8_FOR_CPP_...`; includes `"utf8/checked.h"` and `"utf8/unchecked.h"`.
- **Dependencies:** Requires bundled `utf8` subheaders in include path.
- **Integration role:** Single entry include for UTF-8 handling APIs used elsewhere in the project.
- **Risks:** Mixing checked/unchecked APIs can introduce validation gaps if callers choose unchecked paths on untrusted text.
- **Study notes:** Start from this file, then inspect `utf8/checked.h` for safe boundary/error behavior and `utf8/unchecked.h` for performance-oriented paths.

