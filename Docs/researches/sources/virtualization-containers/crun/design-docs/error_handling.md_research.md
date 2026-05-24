# Research: sources/virtualization-containers/crun/design-docs/error_handling.md

Source group: `group-029451-883f3dabc85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/design-docs/error_handling.md`

### Purpose
Defines the core C error-handling contract in `src/`: how functions report success/failure via return values plus `libcrun_error_t *err`.

### Important symbols / conventions
- `libcrun_error_t *err`: out-parameter for rich error details.
- `struct libcrun_error_s` fields:
  - `status`: errno-style code.
  - `msg`: allocated error string.
- Function shape:
  - Returns `int` or pointer.
  - On success: `0` (for int) or non-`NULL` pointer; `err` unchanged.
  - On failure: negative int (or pointer-based failure per contract text); `err` populated with allocated error object.
- Special case: function may return positive value on failure with `err` unchanged, intended to suppress duplicate error printing.

### Dependencies
- Relies on errno-style status semantics.
- Requires memory allocation and ownership discipline for both error struct and message string.
- Implies caller-side cleanup expectations for allocated error state (not described here, but required in practice).

### Integration role
This is a repository-wide behavioral contract for fallible functions in `src/`, enabling:
- Uniform propagation of detailed errors upward.
- Separation between machine-readable status (`status`) and human-readable diagnostics (`msg`).
- Optional “already reported” signaling path (positive return without touching `err`).

### Risks / ambiguities
- Pointer failure rule appears inconsistent in the text (`non-NULL` listed for both success and failure); likely a documentation typo or missing distinction.
- Positive-on-failure path can be misused and hide failures if callers only check `< 0`.
- `err` “not modified” requires strict discipline; stale caller state is possible if callers don’t initialize/reset properly.
- Allocation ownership is not spelled out here, creating leak/double-free risk if conventions differ across call sites.

### Study notes
- When reading code, verify each function consistently follows:
  1. return-value class (`int` vs pointer),
  2. `err` mutation only on real failure,
  3. ownership/lifetime of allocated `status/msg`.
- Pay extra attention to callers handling the positive failure sentinel and avoiding duplicate logging while still propagating failure correctly.

