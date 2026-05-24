# Research: sources/base-system/openssh-portable/regress/misc/fuzz-harness/sntrup761_dec_fuzz.cc

Source group: `group-004291-8c998adf6b11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/Makefile`
- **Purpose:** Builds all fuzz harness binaries in this directory with libFuzzer + ASan, plus a corpus generator.
- **Important symbols/config:** `CC/CXX=clang-19`, `FUZZ_FLAGS=-fsanitize=address,fuzzer`, `FUZZ_LIBS=-lFuzzer`, `TARGETS` list, `COMMON_DEPS` on `libssh.a` and `ssh-pkcs11-client.o`.
- **Dependencies:** OpenSSH core static libs (`-lssh`, `-lopenbsd-compat`), crypto stack (`-lcrypto`, `-lmd`), FIDO/CBOR (`-lfido2 -lcbor`), zlib for `kex_fuzz`/`agent_fuzz`.
- **Integration role:** Ties harnesses to real OpenSSH objects (e.g., `auth-options.o`, `auth2-pubkeyfile.o`, `sshsig.o`, `ssh-sk.o`) so fuzzing hits production codepaths.
- **Risks:** Toolchain/version coupling (`clang-19`, LLVM lib path), sanitizer mismatch warning (comment says `libssh` and `libopenbsd-compat` must use same sanitizer opts), and broad external link requirements can break reproducibility.
- **Study notes:** `agent_fuzz_helper.o` compiles against `ssh-agent.c` directly; `sk-dummy.o` uses `SK_DUMMY_INTEGRATE=1`; SNTRUP fuzzers are more standalone (`-lcrypto`, local `sntrup761.c` include).

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/README`
- **Purpose:** Minimal directory-level statement that this folder contains libFuzzer harnesses.
- **Important symbols/config:** None.
- **Dependencies:** Implicitly clang/libFuzzer.
- **Integration role:** Documentation pointer only.
- **Risks:** Too sparse for onboarding (no build/run guidance).
- **Study notes:** Real operational details live in `Makefile` and `watch-sntrup761.sh`.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/agent_fuzz.cc`
- **Purpose:** libFuzzer entrypoint for ssh-agent fuzzing.
- **Important symbols/config:** `LLVMFuzzerTestOneInput` forwards bytes to `test_one`.
- **Dependencies:** `test_one` from `agent_fuzz_helper.c`.
- **Integration role:** Thin C++ shim to satisfy libFuzzer ABI while keeping heavy logic in C helper.
- **Risks:** None in wrapper; correctness depends entirely on helper implementation.
- **Study notes:** Common pattern used to bridge C harness logic into C++-built fuzzer target.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/agent_fuzz_helper.c`
- **Purpose:** Stateful ssh-agent fuzz harness using real `ssh-agent.c` internals.
- **Important symbols/config:** `#define main ...` include of `ssh-agent.c`; `test_one`; table reset helpers (`reset_idtab`, `reset_sockettab`); `MAX_MESSAGES=256`; environment hardening (`DISPLAY=""`, `allowed_providers=""`, `websafe_allowlist="*"`).
- **Dependencies:** `fixed-keys.h`, agent internals (`Identity`, `idtab`, socket table, `process_message`), OpenSSH key parsing/cert APIs.
- **Integration role:** Seeds agent with multiple private keys/certs (including security-key types) and feeds fuzz input into a synthetic auth connection input buffer.
- **Risks:** Deep coupling to private globals in `ssh-agent.c`; if internals change, harness can silently desync. Repeated full table reset per input may hide long-session state bugs.
- **Study notes:** Harness explicitly adds both raw keys and certified variants, maximizing coverage of agent key lookup and cert handling logic.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/authkeys_fuzz.cc`
- **Purpose:** Fuzzes authorized_keys line parsing and auth options handling.
- **Important symbols/config:** Static known-good `pubkey` and `certtext`; stubs `auth_debug_add`/`auth_log_authopts`; appends matching key material to fuzzed prefix.
- **Dependencies:** `auth_check_authkey_line`, `sshauthopt`, passwd lookup (`getpwuid/getuid`), key parser (`sshkey_read`).
- **Integration role:** Exercises parser behavior under arbitrary option/garbage prefixes while ensuring at least one matching key/cert path is reachable.
- **Risks:** Uses real local passwd entry; environment-dependent behavior possible. Inputs are biased toward success-capable lines, so pure rejection paths may be less explored.
- **Study notes:** Trims trailing whitespace before concatenation to avoid trivial malformed EOL artifacts dominating corpus.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/authopt_fuzz.cc`
- **Purpose:** Fuzzes parsing and merge logic for SSH auth options.
- **Important symbols/config:** `sshauthopt_parse`, `sshauthopt_merge`, baseline empty `add = sshauthopt_new()`.
- **Dependencies:** `auth-options.h` implementation.
- **Integration role:** Targets option grammar + merge semantics in a tight loop with minimal side effects.
- **Risks:** Only merges with a default-empty options object, so conflict-resolution branches between nontrivial option sets are underrepresented.
- **Study notes:** Good crash surface harness; limited semantic breadth.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/fixed-keys.h`
- **Purpose:** Embedded deterministic test keys/certs for multiple algorithms.
- **Important symbols/config:** `PRIV_*`, `PUB_*`, `CERT_*` for RSA, ECDSA, ED25519, and SK variants.
- **Dependencies:** Consumers in several harnesses (`agent_fuzz_helper.c`, `kex_fuzz.cc`).
- **Integration role:** Removes runtime keygen variability and enables reproducible fuzz paths including cert transforms.
- **Risks:** Large literal blobs are brittle to manual edits; any mismatch between paired pub/priv/cert strings can cause harness abort at init.
- **Study notes:** Includes SK cert/key fixtures, which is useful for exercising FIDO-related branches without hardware.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/kex_fuzz.cc`
- **Purpose:** High-complexity fuzz harness for SSH key exchange state machines.
- **Important symbols/config:** `run_kex`, `do_send_and_receive`, `do_kex_with_key`, `kex_tests`; fuzz input injected as clobbered server or client stream; tests multiple KEX algs and host key types.
- **Dependencies:** OpenSSH API-level session objects (`ssh_init`, packet/input/output APIs), proposal machinery (`myproposal.h`), embedded fixed keys.
- **Integration role:** Simulates client/server handshake loops, optionally replacing one direction’s wire input with fuzz data, while driving authentic transport/KEX code.
- **Risks:** Heavy stateful logic can be sensitive to API changes; intentional clobbering may bypass some realistic sequencing but is effective for parser/protocol robustness.
- **Study notes:** Adds newline padding + zero buffer to ensure banner/prologue progress; has `STANDALONE` mode to generate traces/corpora for debugging.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/mkcorpus_sntrup761.c`
- **Purpose:** Generates seed corpora for SNTRUP761 encapsulation/decapsulation fuzzers.
- **Important symbols/config:** `NSEEDS=1000`; writes to `sntrup761_pubkey_corpus` and `sntrup761_ciphertext_corpus`; `real_random` toggles deterministic seed 0 vs random others.
- **Dependencies:** In-tree `sntrup761.c`, `hash.c`, KEM API constants from `crypto_api.h`.
- **Integration role:** Produces structured valid-ish starting inputs to improve fuzzer efficiency on SNTRUP targets.
- **Risks:** Includes C sources directly (`hash.c`, `sntrup761.c`), so compile/link assumptions are tight; corpus quality depends on local RNG behavior (`arc4random_buf`).
- **Study notes:** Seed `0` gives all-zero randomness path, useful for deterministic baseline regression.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/privkey_fuzz.cc`
- **Purpose:** Fuzzes private key binary deserialization.
- **Important symbols/config:** `sshkey_private_deserialize` on raw `sshbuf_from(data,size)`.
- **Dependencies:** `sshkey`, `sshbuf`.
- **Integration role:** Direct parser hardening for private key decoding paths.
- **Risks:** Narrow scope: only deserialize API, no decrypt/PEM/file wrapper paths.
- **Study notes:** Minimal harness with proper success-path cleanup.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/pubkey_fuzz.cc`
- **Purpose:** Fuzzes public key blob parsing.
- **Important symbols/config:** `sshkey_from_blob`.
- **Dependencies:** `sshkey`.
- **Integration role:** Covers low-level key blob decoder and type dispatch.
- **Risks:** No surrounding authorized_keys or cert-option context; parser-only coverage.
- **Study notes:** Very fast target, suitable for broad mutation throughput.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/sig_fuzz.cc`
- **Purpose:** Fuzzes signature verification across key algorithms.
- **Important symbols/config:** `generate_or_die`; verifies against static message; OpenSSL-gated RSA/ECDSA plus always ED25519.
- **Dependencies:** `sshkey_verify`, crypto backend availability (`WITH_OPENSSL`).
- **Integration role:** Exercises signature format parsing and verifier error handling per algorithm family.
- **Risks:** Generates keys once at startup; if keygen fails harness aborts immediately. Input is treated only as signature bytes, not signed payload.
- **Study notes:** Frees `sshkey_sig_details` after each verify call, so also checks detail allocation/free paths.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/sntrup761_dec_fuzz.cc`
- **Purpose:** Fuzzes SNTRUP761 decapsulation (`dec`) with malformed ciphertext.
- **Important symbols/config:** Static one-time keypair generation for `zero_sk` and `rnd_sk`; truncates/zero-pads input to ciphertext size.
- **Dependencies:** In-tree `sntrup761.c`, `hash.c`, KEM constants/APIs.
- **Integration role:** Tests decapsulation robustness against arbitrary ciphertext under two secret-key distributions.
- **Risks:** Direct source inclusion and macro tricks (`SNTRUP761_NO_ASM`, `#undef __GNUC__`) are portability-sensitive.
- **Study notes:** Deterministic + random key variants increase path diversity in decapsulation logic.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/sntrup761_enc_fuzz.cc`
- **Purpose:** Fuzzes SNTRUP761 encapsulation (`enc`) with arbitrary public keys.
- **Important symbols/config:** Input copied into fixed-size `pk`; executes with deterministic randomness then real randomness.
- **Dependencies:** Same SNTRUP in-tree sources and API as dec harness.
- **Integration role:** Targets encapsulation validation/error paths for malformed pubkeys.
- **Risks:** Same macro/source-inclusion fragility as dec harness.
- **Study notes:** Dual randomness mode can expose both deterministic corner cases and stochastic behavior differences.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/ssh-sk-null.cc`
- **Purpose:** Null implementation for security-key provider hooks.
- **Important symbols/config:** `sshsk_enroll`, `sshsk_sign`, `sshsk_load_resident` all return `SSH_ERR_FEATURE_UNSUPPORTED`.
- **Dependencies:** `ssh-sk.h`, `ssherr.h`.
- **Integration role:** Lets fuzz targets link and run SK-related code paths without real FIDO middleware/hardware.
- **Risks:** Behavior differs from real provider implementations; may mask integration bugs specific to provider I/O.
- **Study notes:** Intentional stub for deterministic, dependency-light fuzzing.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/sshsig_fuzz.cc`
- **Purpose:** Fuzzes `sshsig` verification/parsing pipeline.
- **Important symbols/config:** `sshsig_verifyb(signature, message, "castle", &k, &details)` with static message and namespace.
- **Dependencies:** `sshsig`, `sshbuf`, `sshkey`, logging init.
- **Integration role:** Hits armored/binary sshsig parsing + key extraction + signature detail handling.
- **Risks:** Reinitializes logging each call; likely harmless but noisy/perf-costly in some setups.
- **Study notes:** Namespace fixed to `"castle"`; mismatched namespace failures are part of expected reject paths.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/sshsigopt_fuzz.cc`
- **Purpose:** Fuzzes SSH signature option parsing.
- **Important symbols/config:** `sshsigopt_parse(cp, "libfuzzer", 0, NULL)`.
- **Dependencies:** `sshsig.h`.
- **Integration role:** Isolates parser for sshsig option grammar independent of full signature verify.
- **Risks:** Single parser entry only; no downstream semantic use of parsed options.
- **Study notes:** Straightforward allocation/cleanup pattern with null-safe exit path.

## FILE: `sources/base-system/openssh-portable/regress/misc/fuzz-harness/watch-sntrup761.sh`
- **Purpose:** Convenience monitor/launcher for long-running SNTRUP fuzz jobs.
- **Important symbols/config:** Starts `sntrup761_enc_fuzz` and `sntrup761_dec_fuzz` with `-jobs=48`; periodic dashboard loop.
- **Dependencies:** Built fuzz binaries, prebuilt corpus dirs, basic shell tools (`uptime`, `ls`, `wc`, `grep`).
- **Integration role:** Operational wrapper for parallel fuzzing and simple corpus growth visibility.
- **Risks:** Hardcoded job count may overload smaller systems; no timeout or crash artifact triage logic beyond listing files.
- **Study notes:** Useful for manual local campaigns; not a CI-grade orchestration script.

