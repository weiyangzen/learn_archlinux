# Research: sources/base-system/bash/examples/functions/array-stuff
- Purpose: Demonstrates Bash array manipulation utilities (`reverse`, `ashift`, `array_sort`) with inline test invocations.
- Important symbols/config: `reverse arrayname` swaps elements in place via `eval`; `ashift array [count]` emulates `shift` for arrays; `array_sort [-u] array` sorts array contents.
- Dependencies: Bash arrays, arithmetic for-loops, `eval`, external `sort`, `printf`.
- Integration role: Example/teaching script for function patterns that mutate arrays by variable name.
- Risks: Heavy `eval` use can mis-handle unsafe names/content; `array_sort` mistakenly prints/sorts `${A[@]}` instead of `${R[@]}` (hard-coded variable bug).
- Study notes: Good reference for indirect array assignment idioms, but not production-safe without sanitizing names and fixing the `array_sort` variable mix-up.
