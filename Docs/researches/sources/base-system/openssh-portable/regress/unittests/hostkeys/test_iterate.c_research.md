# Research: sources/base-system/openssh-portable/regress/unittests/hostkeys/test_iterate.c

Source group: `group-004300-bc135bc648b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/regress/unittests/hostkeys/Makefile`

**Purpose**
- Builds and runs `test_hostkeys` unit test binary for known_hosts/hostkey iteration behavior.

**Important symbols/configuration**
- `PROG=test_hostkeys`
- `SRCS=tests.c test_iterate.c` plus a large set of SSH core sources (buffer, key parsing, hostfile, crypto backends, etc.).
- `REGRESS_TARGETS=run-regress-${PROG}`
- `run-regress-${PROG}` executes binary with `-d ${.CURDIR}/testdata` and optional `${TEST_ENV}` / `${UNITTEST_ARGS}`.
- Uses `<bsd.regress.mk>` test harness integration.

**Dependencies**
- OpenBSD regress framework (`bsd.regress.mk`).
- Core OpenSSH source files linked directly into test binary (not a lightweight mock).
- Test data directory expected at `hostkeys/testdata`.

**Integration role**
- Connects hostkeys unit tests to the broader OpenSSH regress pipeline with realistic parsing/crypto behavior.

**Risks**
- Tight coupling to many OpenSSH internals increases build fragility when shared sources change.
- Backend-specific files (`*-openssl.c`, security key support) may create config-dependent failures.

**Study notes**
- This Makefile is a good map of which production modules are required for `hostkeys_foreach()` testing.
- `run-regress-*` target shows the contract: test binary must consume generated `testdata`.

---

## `sources/base-system/openssh-portable/regress/unittests/hostkeys/mktestdata.sh`

**Purpose**
- Deterministically generates host key fixtures and a complex `known_hosts` corpus for iterator tests.

**Important symbols/configuration**
- `gen_all(n)`: creates RSA/ECDSA/ED25519 keypairs (`rsa_n`, `ecdsa_n`, `ed25519_n`), keeps only `.pub`.
- ECDSA bit size varies by index (`384` for `1`, `521` for `2`, else `256`).
- `hentries(preamble, kspec)`: emits host preamble + key line for matching key set.
- Builds:
  - `known_hosts_hash_frag` then hashes hostnames via `ssh-keygen -Hf`.
  - Final `known_hosts` containing comments, plain entries, wildcard entries, hashed entries, revoked/CA markers, and intentionally invalid lines.
- Ends with `echo OK`.

**Dependencies**
- `ssh-keygen` CLI availability and behavior.
- Shell utilities (`ls`, `sort`, `cat`, `printf`, `rm`).

**Integration role**
- Produces canonical fixture data consumed by `test_iterate.c` expected line-number/status table.

**Risks**
- Tests are line-number-sensitive; any script output format drift breaks expectations.
- Reliance on external `ssh-keygen` output stability (key/comment formatting, hashing behavior).
- Uses backtick command substitution and unquoted globs/vars; acceptable here but brittle style.

**Study notes**
- Invalid-case coverage is strong: bad marker, missing key blob, truncated blob, invalid type, type/blob mismatch.
- Hashed-host section deliberately expands one multi-host entry into multiple lines after hashing; tests account for this.

---

## `sources/base-system/openssh-portable/regress/unittests/hostkeys/test_iterate.c`

**Purpose**
- Exhaustive unit/regression validation of `hostkeys_foreach()` parsing, matching, and key-deserialization behavior over realistic `known_hosts` input.

**Important symbols/configuration**
- `struct expected`: per-line oracle (status/keytype overrides, host/IP match expectations, full `hostkey_foreach_line` fields).
- `struct cbctx`: runtime callback state, active flags, and selected match mode (host/IP variants).
- `check(...)` callback:
  - Advances through expected entries, with conditional skipping when `HKF_WANT_MATCH` is active.
  - Computes expected status/keytype with and without parse mode.
  - Handles build-feature gates:
    - `#ifndef OPENSSL_HAS_ECC` -> skip ECDSA expectations.
    - `#ifndef WITH_OPENSSL` -> skip RSA/ECDSA expectations.
  - Asserts line metadata, marker, hosts/rawkey/comment, and parsed key equality (`sshkey_equal`).
- `prepare_expected(...)` loads expected pubkeys from `testdata`; `cleanup_expected(...)` frees them.
- `expected_full[]`: full known_hosts oracle across comments, plain/wildcard/hashed, revoked/CA, and invalid lines.
- `test_iterate()` runs many subtests combining:
  - parse vs no-parse (`HKF_WANT_PARSE_KEY`)
  - match vs no-match (`HKF_WANT_MATCH`)
  - host present/missing, IPv4/IPv6 present/missing, combined host+IP.

**Dependencies**
- OpenSSH APIs: `hostkeys_foreach`, `sshkey_load_public`, `sshkey_equal`, `sshkey_free`.
- Types/flags from `hostfile.h` (`HKF_STATUS_*`, `HKF_MATCH_*`, `MRK_*`, `HKF_WANT_*`).
- Regress helper macros (`TEST_START`, `ASSERT_*`, `TEST_DONE`, `test_data_file`).

**Integration role**
- Primary behavioral spec for hostfile iteration semantics, including edge cases and compile-time crypto feature variance.

**Risks**
- Highly coupled to exact fixture content and line numbers; small fixture edits require full oracle updates.
- Callback skip logic is subtle; mistakes can mask expectation alignment bugs.
- Partial TODOs (`XXX` around hashed hostname field checking/raw key synthesis) indicate some validation gaps.

**Study notes**
- The dual expectation model (`no_parse_*` overrides vs parsed expectations) is key to understanding parser-vs-lexer behavior.
- Invalid lines 40/42 intentionally model “would pass without key parse, fails with parse,” which is an important API contract nuance.

---

## `sources/base-system/openssh-portable/regress/unittests/hostkeys/tests.c`

**Purpose**
- Minimal test-suite entry point for hostkeys unit tests.

**Important symbols/configuration**
- `tests()` calls `test_iterate()`.
- `benchmarks()` stub prints `"no benchmarks"`.

**Dependencies**
- `test_helper` framework and linked `test_iterate.c`.

**Integration role**
- Provides standardized entry hooks expected by the unit test harness binary.

**Risks**
- Very low; only orchestration glue.
- No benchmark coverage despite benchmark hook existing.

**Study notes**
- Any new hostkeys unit modules should be wired into `tests()` here.

