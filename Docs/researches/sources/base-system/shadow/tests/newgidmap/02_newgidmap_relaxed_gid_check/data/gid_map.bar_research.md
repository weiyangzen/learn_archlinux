# Research: sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/data/gid_map.bar

Source group: `group-006591-f87960b73d3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/data/gid_map`

### Purpose
Test fixture for `newgidmap` in the `relaxed_gid_check` scenario. It defines a valid-looking two-segment GID translation map used as expected/allowed input in this test variant.

### Important symbols / configuration
- Line 1: `0 1000 1`
  - Maps namespace GID `0` to host GID `1000` for length `1`.
- Line 2: `1 1000000 1000`
  - Maps namespace GID range starting at `1` to host GID `1000000` for length `1000`.
- Combined shape:
  - Contiguous namespace coverage from `0` through `1000` (`1 + 1000` entries).
  - No overlap in namespace-side ranges.

### Dependencies
- Consumed by the test harness under `shadow/tests/newgidmap/...`.
- Semantics depend on Linux user namespace `gid_map` format and `newgidmap` parser/validation behavior.

### Integration role
- Likely serves as the “passes relaxed check” or baseline case in the test.
- Paired with `gid_map.bar` to isolate behavior differences caused by changing only one host GID value (`1000` vs `1001`).

### Risks / edge observations
- High host GID base (`1000000`) assumes system/test environment accepts large subordinate GID ranges.
- If test environment lacks matching subordinate GID delegation, results may vary (environment-sensitive failures).

### Study notes
- Useful for understanding that the test is probing specific host-GID acceptance logic while keeping mapping structure constant.
- Compare directly against `gid_map.bar` to identify the exact condition under test.

---

## FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/data/gid_map.bar`

### Purpose
Companion test fixture to `gid_map`, differing by one critical value to trigger alternative `newgidmap` behavior in the relaxed GID check test.

### Important symbols / configuration
- Line 1: `0 1001 1`
  - Namespace GID `0` maps to host GID `1001` (instead of `1000` in `gid_map`).
- Line 2: `1 1000000 1000`
  - Same second range as `gid_map`.
- Structural properties remain identical to `gid_map`; only first host GID differs by `+1`.

### Dependencies
- Same parsing/validation path dependencies as `gid_map` (`newgidmap`, kernel mapping semantics, test harness logic).

### Integration role
- Acts as the contrast case for the relaxed GID check:
  - Keeps topology constant.
  - Changes only the sensitive identity-mapping value to validate rule boundaries.

### Risks / edge observations
- Because difference is minimal, failures are highly diagnostic but also sensitive to implementation changes in relaxed-check policy.
- Naming (`.bar`) implies auxiliary/alternate fixture; mis-selection by harness could invert expected assertions.

### Study notes
- This pair (`gid_map` vs `gid_map.bar`) is a classic A/B fixture design to prove that acceptance/rejection hinges on first mapping’s host GID choice, not on range shape.

