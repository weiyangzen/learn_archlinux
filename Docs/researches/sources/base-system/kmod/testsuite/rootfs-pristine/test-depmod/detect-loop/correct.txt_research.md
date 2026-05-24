# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/detect-loop/correct.txt

Source group: `group-003494-40676bd93dfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/detect-loop/correct.txt`

### Purpose
Golden/expected output fixture for a `depmod` loop-detection test. It defines the exact error lines that should be emitted when cyclic module dependencies are present.

### Important symbols / configuration
- Error prefix format: `depmod: ERROR: ...`
- Explicit cycle traces:
  - `mod_loop_d -> mod_loop_e -> mod_loop_d`
  - `mod_loop_i -> mod_loop_j -> mod_loop_k -> mod_loop_h -> mod_loop_i`
  - `mod_loop_i -> mod_loop_j -> mod_loop_h -> mod_loop_i`
  - `mod_loop_c -> mod_loop_a -> mod_loop_b -> mod_loop_c`
- Summary line: `Found 9 modules in dependency cycles!`

### Dependencies
- Depends on `depmod` producing deterministic cycle-report text (module names, arrow formatting, wording, and count).
- Implies a prepared test module graph containing looped dependencies among `mod_loop_*` modules.

### Integration role
- Used by testsuite comparison logic (typically stdout/stderr diff) to validate loop detection behavior and reporting quality in `depmod`.

### Risks
- Brittle to upstream message-text changes (punctuation, capitalization, wording).
- Order sensitivity: if cycle discovery order changes, test may fail even if behavior is functionally correct.
- Count mismatch risk if fixture graph changes but expected total (`9`) is not updated.

### Study notes
- The file validates both detailed diagnostics (specific cycles) and aggregate accounting (total modules in cycles).
- Overlapping cycles around `mod_loop_i/j/h(/k)` indicate the test checks multi-cycle reporting, not just single-loop detection.

