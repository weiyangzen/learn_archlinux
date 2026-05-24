# Research: sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/data/subuid

Source group: `group-007089-4bad0d1bc61c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/data/subgid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/data/subgid)

- **Purpose:** Golden expected `/etc/subgid` state after this test’s `usermod` removal operation.
- **Important symbols/configuration:**  
  `foo:100000:10000` keeps the first GID block untouched.  
  `foo:200001:9999` encodes partial-begin trim of the second block (original `200000:10000`).
- **Dependencies:** Compared by `../../common/compare_file.pl` in `usermod.test`; depends on initial fixture `config/etc/subgid` and `usermod -W 200000-200000`.
- **Integration role:** Validates subordinate **group** ID range splitting/truncation logic for lower-boundary overlap (remove first element of a block).
- **Risks:** Off-by-one regressions are easy here; expected count/start must remain consistent (`start+count-1` continuity). Also sensitive to output ordering if implementation reorders ranges.
- **Study notes:** This fixture proves only GID range `200000-200000` is removed; unlike UID path, no extra `-W` removal is applied to the first block.

### FILE 2: [sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/data/subuid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/data/subuid)

- **Purpose:** Golden expected `/etc/subuid` state after `usermod -V` removals in this scenario.
- **Important symbols/configuration:**  
  `foo:106000:4000` is remainder of original `100000:10000` after removing `100000-105999`.  
  `foo:209999:1` is remainder of original `200000:10000` after removing `200000-209998`.
- **Dependencies:** Verified via `../../common/compare_file.pl` from `usermod.test`; derived from initial `config/etc/subuid` plus `usermod -V 100000-105999 -V 200000-209998`.
- **Integration role:** Validates subordinate **user** ID partial-range removal when deletion starts exactly at existing lower boundary and may leave tiny tail segments.
- **Risks:** High sensitivity to inclusive boundary math; a single misinterpretation of end bounds would produce `3999/4001` or drop the one-ID tail.
- **Study notes:** This file demonstrates two independent partial-begin trims in one command sequence, including edge behavior where a 10k block collapses to a single-ID remainder.

