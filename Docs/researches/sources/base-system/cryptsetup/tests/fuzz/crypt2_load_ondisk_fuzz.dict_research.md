# Research: sources/base-system/cryptsetup/tests/fuzz/crypt2_load_ondisk_fuzz.dict

Source group: `group-001300-3f0cac4dccaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [FuzzerInterface.h](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/FuzzerInterface.h)
- Purpose: C ABI contract between libFuzzer runtime and fuzz targets.
- Important symbols/configuration: `LLVMFuzzerTestOneInput` (mandatory), optional `LLVMFuzzerInitialize`, `LLVMFuzzerCustomMutator`, `LLVMFuzzerCustomCrossOver`, and `LLVMFuzzerMutate`; `FUZZER_INTERFACE_VISIBILITY` handles symbol export on Windows vs ELF.
- Dependencies: only `<stddef.h>` and `<stdint.h>`.
- Integration role: included by target `.cc` files so their entry points match libFuzzer expectations.
- Risks: ABI must stay C (`extern "C"`); signature drift or C++ mangling breaks fuzz target loading.
- Study notes: this file is intentionally thin; most harness logic should stay in target source, not here.

## FILE: [Makefile.am](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/Makefile.am)
- Purpose: Automake build wiring for fuzz targets and environment checks.
- Important symbols/configuration: guarded by `ENABLE_FUZZ_TARGETS`; builds `crypt2_load_fuzz` and `crypt2_load_ondisk_fuzz`; default `LIB_FUZZING_ENGINE` to `-fsanitize=fuzzer`; default `SANITIZER` to address sanitizer if unset; uses `DEPS_PATH` static deps tree.
- Dependencies: links against `libcryptsetup.la`, `libcrypto_backend.la` (only `crypt2_load_fuzz` explicitly), plus libs under `$(DEPS_PATH)/lib`.
- Integration role: standalone/local build path outside OSS-Fuzz CI; enforces static-deps prerequisite via `test-environment`.
- Risks: sanitizer flags are composed via shell-like variable expansion; mis-set env vars can silently change instrumentation/linking.
- Study notes: this is the Autotools counterpart to `meson.build`; useful for understanding dual build-system parity.

## FILE: [README.md](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/README.md)
- Purpose: operator guide for building/running cryptsetup fuzzers in OSS-Fuzz and standalone modes.
- Important symbols/configuration: requires `clang/clang++`; assumes ASan/static deps; fuzzer names (`crypt2_load_fuzz`, `crypt2_load_ondisk_fuzz`); optional `-fork` mode and coverage workflow commands.
- Dependencies: OSS-Fuzz `infra/helper.py`, Docker image flow, optional SELinux relabel step.
- Integration role: documents the expected workflow around scripts/build outputs in this directory.
- Risks: command examples assume specific directory layout/privileges (`sudo`), and can diverge if OSS-Fuzz helper interface changes.
- Study notes: good map of runtime artifacts (`build/out/cryptsetup/fuzz-*`, corpus dir naming).

## FILE: [crypt2_load_fuzz.cc](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/crypt2_load_fuzz.cc)
- Purpose: libFuzzer harness for LUKS2 header loading path.
- Important symbols/configuration: `FILESIZE` 16 MiB temp file; checksum helpers `fix_checksum_hdr`/`calculate_checksum`; target entry `LLVMFuzzerTestOneInput`.
- Dependencies: internal cryptsetup headers (`src/cryptsetup.h`, `luks2/luks2.h`, `crypto_backend/crypto_backend.h`) and hash API (`crypt_hash_*`), plus file helpers (`mkostemp`, `ftruncate`, `write_buffer`).
- Integration role: normalizes header checksum before `crypt_load(..., CRYPT_LUKS2, NULL)` to push execution deeper past early checksum rejection.
- Risks: second `write_buffer` check compares bytes written to `(ssize_t)size` even though it writes `size - modified_data_size`; this can cause false failure path when header was rewritten. Also returns nonzero on some setup failures, which is atypical for fuzz harnesses.
- Study notes: checksum-repair strategy is a deliberate coverage tactic; inspect whether it biases away from checksum-validation bug discovery.

## FILE: [crypt2_load_fuzz.dict](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/crypt2_load_fuzz.dict)
- Purpose: mutation dictionary for LUKS2/JSON-heavy inputs.
- Important symbols/configuration: JSON structural tokens, escape sequences, numeric forms, and many LUKS2 metadata keywords (`keyslots`, `segments`, `argon2id`, `LUKS\xBA\xBE`, etc.).
- Dependencies: consumed by libFuzzer when passed as dictionary input.
- Integration role: improves structured mutations toward valid-ish LUKS2 JSON/header fields.
- Risks: stale or noisy tokens can reduce mutation efficiency if format evolves.
- Study notes: includes both generic JSON and domain-specific crypto/container vocabulary; useful for seed/corpus design.

## FILE: [crypt2_load_ondisk_fuzz.cc](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/crypt2_load_ondisk_fuzz.cc)
- Purpose: on-disk format loader fuzz target for LUKS1, FileVault2, and BitLocker parsers.
- Important symbols/configuration: `empty_log` callback suppresses logs; attempts `crypt_load` in sequence (`CRYPT_LUKS1` → `CRYPT_FVAULT2` → `CRYPT_BITLK`) against the same temp file.
- Dependencies: cryptsetup core headers, crypto backend, file IO helpers.
- Integration role: broad parser-surface target for legacy/non-LUKS2 formats in one harness.
- Risks: `mkostemp` failure calls `err(EXIT_FAILURE, ...)`, terminating process (not ideal for long fuzz runs). Global log callback is set and not restored in-target.
- Study notes: sequential loader probing is efficient for shared input corpus across multiple format detectors.

## FILE: [crypt2_load_ondisk_fuzz.dict](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/crypt2_load_ondisk_fuzz.dict)
- Purpose: small dictionary for on-disk loader target.
- Important symbols/configuration: cipher/hash strings (`aes-xts-plain64`, `aes-lrv-plain64`, `twofish-xts-plain64`, `sha1`, `sha256`, etc.).
- Dependencies: libFuzzer dictionary support.
- Integration role: nudges mutations toward known algorithm identifiers likely parsed from headers/metadata.
- Risks: very small token set; may underrepresent FileVault/BitLocker-specific magic/fields.
- Study notes: likely intended as lightweight assist rather than full grammar dictionary.

## FILE: [meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/meson.build)
- Purpose: Meson build definitions for fuzz executables.
- Important symbols/configuration: gated by `get_option('fuzz-targets')`; defines both fuzzers as `executable(...)`; links `libcryptsetup`, `libcrypto_backend`, `libutils_io`; depends on `fuzzing_engine`.
- Dependencies: Meson options and dependency objects from parent build (`devmapper`, `includes_tools`, `link_args`).
- Integration role: modern build-system equivalent of Autotools fuzz target wiring.
- Risks: parity drift with `Makefile.am` (flags/deps/default sanitizer behavior differ by system).
- Study notes: both targets share nearly identical wiring, making cross-target build issues easier to compare.

## FILE: [oss-fuzz-build.sh](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/fuzz/oss-fuzz-build.sh)
- Purpose: end-to-end OSS-Fuzz/standalone build orchestrator for static dependency stack and cryptsetup fuzzers.
- Important symbols/configuration: environment contract (`SRC`, `OUT`, `DEPS_PATH`, `LIB_FUZZING_ENGINE`, sanitizer flags); clones/builds OpenSSL, util-linux, zlib, xz, json-c, lvm2, popt, and `cryptsetup_fuzzing`; installs fuzzers + seed corpora + optional `.dict`.
- Dependencies: git, autotools/cmake toolchain, clang, and distro packages (when running inside OSS-Fuzz).
- Integration role: reproducible dependency bootstrap to avoid host-dev package interference; feeds `make fuzz-targets`.
- Risks: tracks tip-of-branch repos (`--depth 1`), so reproducibility can drift; script patches upstream popt CMakeLists via `sed`; assumes network/package availability.
- Study notes: key artifact path convention is `tests/fuzz/build/static_lib_deps` symlink for OSS-Fuzz mode; this explains `Makefile.am` dependency checks.

