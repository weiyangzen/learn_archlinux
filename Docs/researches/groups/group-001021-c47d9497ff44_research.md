# Group Research Trace: group-001021-c47d9497ff44

## Scope Summary
This group covers 25 fuzz-test artifacts under `sources/base-system/btrfs-progs/tests/fuzz-tests/images`:
- 12 text provenance/crash reports (`*.txt` / `*.raw.txt`) with reproducer steps, stack traces, and root-cause hints.
- 13 binary crafted images (`*.raw.xz`) treated as metadata/provenance artifacts (size, type, xz stream/block layout, integrity).

Primary technical themes across reports:
- Mount/check-time memory safety faults (`use-after-free`, OOB read/write, uninitialized-memory use).
- Arithmetic faults from unvalidated metadata (`csum_size`, `stripe_len`, `sub_stripes` equal zero).
- Assertion-driven failure paths (`BUG_ON`) in chunk/relocation handling.
- Consistent need for graceful corruption handling instead of hard assertions.

## Per-File Research Docs
1. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-172861.raw.xz_research.md`
2. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-199833-reloc-recovery-crash.raw.xz_research.md`
3. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-199833-reloc-recovery-crash.txt_research.md`
4. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-199839.raw.txt_research.md`
5. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-199839.raw.xz_research.md`
6. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-200403.raw.txt_research.md`
7. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-200403.raw.xz_research.md`
8. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-200409.raw.txt_research.md`
9. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-200409.raw.xz_research.md`
10. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-96971-btrfs-image.raw.xz_research.md`
11. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-96971-btrfs-image.txt_research.md`
12. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97021-invalid-chunk-sectorsize.raw.txt_research.md`
13. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97021-invalid-chunk-sectorsize.raw.xz_research.md`
14. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97031-invalid-stripe-len-sys-array.raw.txt_research.md`
15. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97031-invalid-stripe-len-sys-array.raw.xz_research.md`
16. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97041-invalid-sub-stripes-zero-FPE.raw.txt_research.md`
17. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97041-invalid-sub-stripes-zero-FPE.raw.xz_research.md`
18. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97171-btrfs-image.raw.txt_research.md`
19. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97171-btrfs-image.raw.xz_research.md`
20. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97191-btrfs-image.raw.txt_research.md`
21. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97191-btrfs-image.raw.xz_research.md`
22. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97271-btrfs-image.raw.txt_research.md`
23. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97271-btrfs-image.raw.xz_research.md`
24. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-stripsize-bogus.raw.txt_research.md`
25. `Docs/researches/sources/base-system/btrfs-progs/tests/fuzz-tests/images/superblock-stripsize-bogus.raw.xz_research.md`

## Notes
All manifest files were read from local workspace only, with no web browsing. Binary artifacts were reported via local metadata/provenance (size, type, xz integrity) and contextualized by neighboring crash-report text files.
