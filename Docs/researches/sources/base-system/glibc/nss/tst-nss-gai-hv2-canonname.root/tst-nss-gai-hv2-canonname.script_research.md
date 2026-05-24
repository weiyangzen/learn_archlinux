# Research: sources/base-system/glibc/nss/tst-nss-gai-hv2-canonname.root/tst-nss-gai-hv2-canonname.script

Source group: `group-002504-6fd8afe6ecee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nss/tst-nss-gai-hv2-canonname.root/postclean.req`

- **Purpose**: Empty post-cleanup request file for this root-test fixture.
- **Important symbols/config**: None (0-byte file, no directives).
- **Dependencies**: Implicit dependency on the glibc root-test harness convention that reads `postclean.req` if present.
- **Integration role**: Signals that this test case does not declare extra cleanup steps beyond default harness behavior.
- **Risks**: If future setup steps start creating persistent artifacts, this empty file can hide missing cleanup requirements.
- **Study notes**: Similar emptiness appears in neighboring root fixture cleanup files (for example [`tst-reload1.root/postclean.req`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/nss/tst-reload1.root/postclean.req)).

## FILE: `sources/base-system/glibc/nss/tst-nss-gai-hv2-canonname.root/tst-nss-gai-hv2-canonname.script`

- **Purpose**: Prepare the test runtime with the custom NSS module and issue a harness control command.
- **Important symbols/config**:
  - `cp $B/nss/libnss_test_gai_hv2_canonname.so $L/libnss_test_gai_hv2_canonname.so.2`
  - `su`
  - Uses harness-provided paths `$B` (build tree) and `$L` (runtime library location).
- **Dependencies**:
  - Module build/link rules: [`nss/Makefile#L491`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/nss/Makefile#L491) and SONAME link at [`#L503`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/nss/Makefile#L503).
  - Test logic consuming this NSS backend via `__nss_configure_lookup("hosts", "test_gai_hv2_canonname")` in [`tst-nss-gai-hv2-canonname.c`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/nss/tst-nss-gai-hv2-canonname.c).
- **Integration role**: Bridges build artifacts into the root-test runtime so `getaddrinfo`/NSS resolution in this testcase can load `libnss_test_gai_hv2_canonname.so.2`.
- **Risks**:
  - Breaks if `$B`/`$L` contract changes in harness.
  - Hardcoded `.so.2` suffix couples to NSS module version expectations.
  - `su` semantics are harness-defined; misuse/ordering issues could cause privilege-context test flakiness.
- **Study notes**: Pattern matches other NSS root scripts that copy `libnss_test*.so` into `$L` before execution; this one is minimal (single module + `su`).

