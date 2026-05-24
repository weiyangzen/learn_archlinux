# Research: sources/base-system/openssh-portable/regress/unittests/kex/test_proposal.c

Source group: `group-004302-5c8d7936e05f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/openssh-portable/regress/unittests/kex/Makefile](/home/sansha/Github/learn_archlinux/sources/base-system/openssh-portable/regress/unittests/kex/Makefile)
- **Purpose**: Builds and runs `test_kex`, the KEX unit/regression binary for OpenSSH’s portable tree.
- **Important symbols/configuration**:
  - `PROG=test_kex`
  - `SRCS=tests.c test_kex.c test_proposal.c` plus a large in-tree dependency closure from `usr.bin/ssh` and KEX implementations (`kex*`, `dh*`, `sntrup761`, `mlkem`, etc.).
  - `REGRESS_TARGETS=run-regress-${PROG}` with `env ${TEST_ENV} ./${PROG} ${UNITTEST_ARGS}`.
  - `.include <bsd.regress.mk>` wires this into OpenBSD-style regress infrastructure.
  - `LDADD+=-lz` adds zlib linkage.
- **Dependencies**: Pulls crypto/KEX primitives, packet/ssh state machinery, key handling, algorithm implementations, and compat logic into one test binary.
- **Integration role**: Serves as the compilation boundary ensuring unit tests are linked against near-production SSH internals rather than stubs.
- **Risks**:
  - High coupling: source list drift can silently desync tests from production behavior.
  - Feature-macro sensitivity (`WITH_OPENSSL`, `OPENSSL_HAS_ECC`, PQC macros) may vary coverage by build environment.
- **Study notes**: Compare this SRCS list against main SSH build inputs to spot missing/new KEX algorithms that tests may not yet exercise.

## [sources/base-system/openssh-portable/regress/unittests/kex/test_kex.c](/home/sansha/Github/learn_archlinux/sources/base-system/openssh-portable/regress/unittests/kex/test_kex.c)
- **Purpose**: End-to-end in-memory handshake/rekey/state-restore tests across multiple KEX and host key types.
- **Important symbols/configuration**:
  - `do_send_and_receive(from, to)`: pumps packet/output buffer from one `ssh` instance into another.
  - `run_kex(client, server)`: drives both sides until `kex->done` on both peers.
  - `do_kex_with_key(...)`: core scenario runner; sets proposals, initializes peers, adds host keys, runs initial KEX, client+server rekey, serializes state, restores to `server2`, and rekeys again.
  - Manual callback wiring after `ssh_packet_set_state(server2, state)`:
    - `server2->kex->kex[...] = kex_gen_server/kexgex_server`
    - copies `load_host_public_key`, `load_host_private_key`, `sign` from original server.
  - `do_kex(kex)`: benchmark vs normal mode; benchmark forces lightweight cipher/MAC to reduce DH-GEX runtime.
  - `kex_tests()`: algorithm matrix gated by compile-time macros.
- **Dependencies**: `ssh_api`, packet/kex internals, key generation/signing, proposal constants (`myproposal.h`), unit test harness macros.
- **Integration role**: Validates that negotiated KEX paths, rekey behavior, and packet state snapshot/restore are operational with real algorithm implementations.
- **Risks**:
  - Manual callback rehydration for `server2` is fragile; new KEX IDs or callback fields can be missed.
  - Build-flag conditional paths can leave some algorithms untested in common CI environments.
  - Rekey loop progress relies on packet pump semantics; failures may manifest as stalls rather than explicit assertion context.
- **Study notes**: Track `kex` enum additions and ensure this test updates callback table and `kex_tests()` coverage accordingly.

## [sources/base-system/openssh-portable/regress/unittests/kex/test_proposal.c](/home/sansha/Github/learn_archlinux/sources/base-system/openssh-portable/regress/unittests/kex/test_proposal.c)
- **Purpose**: Tests compatibility filtering and proposal population/freeing logic for KEX algorithm negotiation strings.
- **Important symbols/configuration**:
  - `kex_proposal_tests()`:
    - Uses `compat_kex_proposal()` with compat flags such as `SSH_BUG_CURVE25519PAD`, `SSH_OLD_DHGEX`.
    - Exercises matching when target algorithms are entire string, at start/end, and middle.
    - Includes commented TODO for fatal-path case when all entries are filtered.
  - `kex_proposal_populate_tests()`:
    - Builds algorithm lists via `kex_alg_list`, `cipher_alg_list`, `mac_alg_list`, `compression_alg_list`.
    - Iterates `kex.server` in `{0,1}` and sweeps compat bits (`0`, then powers of two up to `<0x40000000`).
    - Calls `kex_proposal_populate_entries()` / `kex_proposal_free_entries()` with default and explicit lists.
- **Dependencies**: Compat subsystem, KEX naming helpers, cipher/MAC registries, proposal alloc/free helpers, xmalloc helpers.
- **Integration role**: Guards negotiation-string rewriting behavior and memory lifecycle of proposal entry generation under varied compat flags.
- **Risks**:
  - Does not currently assert expected content from `kex_proposal_populate_entries`; mostly checks non-crash/free-path behavior.
  - Fatal-path TODO indicates known untested edge case.
- **Study notes**: Add targeted assertions for populated fields to catch regressions in algorithm ordering/presence, not just survivability.

## [sources/base-system/openssh-portable/regress/unittests/kex/tests.c](/home/sansha/Github/learn_archlinux/sources/base-system/openssh-portable/regress/unittests/kex/tests.c)
- **Purpose**: Unit-test entrypoint wiring for this directory.
- **Important symbols/configuration**:
  - `tests()` runs `kex_tests()`, `kex_proposal_tests()`, `kex_proposal_populate_tests()`.
  - `benchmarks()` prints a newline and runs only `kex_tests()`.
- **Dependencies**: `test_helper` harness contract (expects `tests()` / `benchmarks()` symbols).
- **Integration role**: Defines execution order and which suites participate in benchmark mode.
- **Risks**:
  - Proposal tests are excluded from `benchmarks()`, so perf runs do not cover proposal code paths.
- **Study notes**: If benchmark scope expands beyond handshake cost, proposal-related microbenchmarks would need explicit inclusion.

