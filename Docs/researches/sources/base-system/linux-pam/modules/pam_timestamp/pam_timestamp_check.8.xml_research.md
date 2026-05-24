# Research: sources/base-system/linux-pam/modules/pam_timestamp/pam_timestamp_check.8.xml

Source group: `group-003754-189dc7cb64ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/README.xml`
- **Purpose**: DocBook wrapper that builds module README from selected sections of `pam_timestamp.8.xml`.
- **Important symbols/config**: Uses XInclude + `xpointer(id("..."))` to pull `name`, `description`, `options`, `notes`, `examples`, `author`.
- **Dependencies**: DocBook toolchain (`xmllint`, `xsltproc`) and presence of IDs in `pam_timestamp.8.xml`.
- **Integration role**: Feeds Meson `README.html`/`pam_timestamp.txt` generation.
- **Risks**: Tight coupling to XML IDs; renaming section IDs silently breaks README composition.
- **Study notes**: This file is composition-only; authoritative content is in the manpage XML.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/hmac_openssl_wrapper.c`
- **Purpose**: OpenSSL-backed HMAC/key-management path for `pam_timestamp` when `WITH_OPENSSL` is enabled.
- **Important symbols/config**:
  - `LOGIN_DEFS`, `CRYPTO_KEY` (`HMAC_CRYPTO_ALGO`), `DEFAULT_ALGORITHM` (`SHA512`)
  - `generate_key()`, `key_management()`, `hmac_management()`, exported `hmac_size()`, `hmac_generate()`
  - entropy fallback chain: `RAND_priv_bytes` -> `getrandom` -> `/dev/urandom`
- **Dependencies**: OpenSSL EVP_MAC API, PAM helpers (`pam_modutil_*`, `pam_syslog`, `pam_overwrite_n`), `/etc/login.defs`.
- **Integration role**: Supplies MAC size and MAC generation used by `pam_timestamp.c` for timestamp integrity.
- **Risks**:
  - `hmac_size()` sets `key_length = EVP_MAX_KEY_LENGTH` but key buffer is much smaller (`"ThisIsJustAKey"`), implying potential OOB read.
  - `hmac_generate()` uses fixed `key_length = MAX_KEY_LENGTH`; existing keyfiles with smaller size could cause OOB read in HMAC init path.
  - `read_file()` rejects zero-size keyfile (good), but file mode validation is minimal (ownership handled on write, not strict on read).
- **Study notes**: This is the modern crypto path; review alongside legacy `hmacsha1.c` for migration compatibility assumptions.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/hmac_openssl_wrapper.h`
- **Purpose**: Public interface for OpenSSL HMAC wrapper.
- **Important symbols/config**: `#ifdef WITH_OPENSSL`; exports `hmac_size()` and `hmac_generate()`.
- **Dependencies**: `config.h`, PAM types, OpenSSL headers.
- **Integration role**: Included by `pam_timestamp.c` to abstract MAC backend.
- **Risks**: API assumes caller manages output buffer lifecycle and trusts return codes.
- **Study notes**: Thin header; behavior details are entirely in `.c`.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/hmacfile.c`
- **Purpose**: Standalone test/utility binary for legacy SHA1 HMAC code.
- **Important symbols/config**:
  - `testvectors()` validates RFC2104-style vectors.
  - `main()` computes HMAC for argv strings using a key file.
  - `HMAC_ALLOW_SHORT_KEYS` changes test coverage.
- **Dependencies**: `hmacsha1.h`, libc I/O.
- **Integration role**: Built/tested only in non-OpenSSL builds (see Meson).
- **Risks**: No robust CLI validation (assumes `argv[1]` exists); utility-grade error handling.
- **Study notes**: Useful for verifying legacy path determinism and compatibility.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/hmacsha1.c`
- **Purpose**: Legacy in-tree HMAC-SHA1 implementation + keyfile create/read helpers.
- **Important symbols/config**:
  - `MINIMUM_KEY_SIZE`=`SHA1_OUTPUT_SIZE`, `MAXIMUM_KEY_SIZE`=`SHA1_BLOCK_SIZE`
  - `hmac_key_create()`, `hmac_key_read()`
  - `hmac_sha1_generate()`, `hmac_sha1_generate_file()`, `hmac_sha1_size()`
- **Dependencies**: In-tree `sha1.c`, PAM logging/utilities, `/dev/urandom`.
- **Integration role**: Fallback MAC backend when OpenSSL is disabled.
- **Risks**:
  - Uses SHA-1 (legacy crypto strength).
  - Keyfile read path lacks explicit ownership/permission checks before trust.
  - `hmac_key_create()` short-write handling logs little detail.
- **Study notes**: Security model relies more on filesystem protections around timestamp dir/key than modern crypto assurances.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/hmacsha1.h`
- **Purpose**: Header for legacy HMAC-SHA1 API.
- **Important symbols/config**: `hmac_sha1_size`, `hmac_sha1_generate`, `hmac_sha1_generate_file`.
- **Dependencies**: PAM handle types, `sys/types.h`.
- **Integration role**: Consumed by `pam_timestamp.c` and `hmacfile.c` when OpenSSL path is off.
- **Risks**: No explicit error code API; failure is signaled through NULL/length=0 conventions.
- **Study notes**: Interface parity with OpenSSL wrapper is partial (different return style).

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/meson.build`
- **Purpose**: Unified module build script; for this module it controls crypto backend, helper binary, docs, tests.
- **Important symbols/config**:
  - `if module == 'pam_timestamp'`: OpenSSL path adds `hmac_openssl_wrapper.c`, else `hmacsha1.c` + `sha1.c`
  - always adds `pam_timestamp_check` executable
  - conditional `hmacfile` test only when OpenSSL disabled
  - README/man generation via DocBook toolchain
- **Dependencies**: `libpam`, `libpam_internal`, `libcrypto`, `logind_dep`, doc tools.
- **Integration role**: Build-time switch point for runtime MAC behavior and shipped artifacts.
- **Risks**:
  - `pam_timestamp` depends on `libcrypto` even non-OpenSSL branch (possible unnecessary hard dependency unless guaranteed present).
  - Large shared script increases chance of module-specific regressions from global edits.
- **Study notes**: Important to inspect top-level `cdata` definitions (`WITH_OPENSSL`, `USE_LOGIND`) to fully map behavior.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/module.map`
- **Purpose**: Symbol version script controlling exported symbols of `pam_timestamp.so`.
- **Important symbols/config**: Exports only PAM entry points: `pam_sm_authenticate`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_setcred`.
- **Dependencies**: Linker `--version-script`.
- **Integration role**: Keeps helper/internal symbols private.
- **Risks**: Missing an expected exported PAM hook would break module loading/behavior.
- **Study notes**: Confirms module supports `auth` + `session` hooks, consistent with docs.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/pam_timestamp.8.xml`
- **Purpose**: Canonical man page for PAM module behavior and options.
- **Important symbols/config**:
  - Options: `timestampdir=`, `timestamp_timeout=`, `verbose`, `debug`
  - Mentions `HMAC_CRYPTO_ALGO` in `/etc/login.defs` under OpenSSL condition.
  - Default timeout documented as 300s.
- **Dependencies**: DocBook build; profile condition `openssl_hmac`.
- **Integration role**: User/admin-facing contract for module semantics.
- **Risks**: Any code/doc drift can misconfigure security-sensitive auth caching.
- **Study notes**: Describes sudo-like behavior and module stack example (`auth sufficient`, `session optional`).

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/pam_timestamp.c`
- **Purpose**: Core implementation of PAM auth/session timestamp caching and validation; also contains helper `main` when compiled with `PAM_TIMESTAMP_MAIN`.
- **Important symbols/config**:
  - Defaults/constants: `DEFAULT_TIMESTAMP_TIMEOUT`, `TIMESTAMPDIR`, `TIMESTAMPKEY`
  - Path safety: `check_dir_perms()`, `check_tty()`, `format_timestamp_name()`
  - Validity checks: `timestamp_good()`, `check_login_time()`
  - PAM hooks: `pam_sm_authenticate()`, `pam_sm_open_session()`, stubs for setcred/close
- **Dependencies**: PAM API, optional OpenSSL wrapper or legacy HMAC-SHA1, logind/elogind or utmp.
- **Integration role**:
  - `pam_sm_open_session` writes signed timestamp blob (`path\0time_t||mac`)
  - `pam_sm_authenticate` verifies file owner/type/size, MAC, login-time freshness, timeout.
- **Risks**:
  - `check_dir_perms()` may use `st` after `lstat(...)=ENOENT` (undefined behavior risk).
  - `pam_sm_open_session()` uses single `write()` without retry loop (short-write edge case).
  - In `USE_LOGIND` branch of `pam_sm_authenticate`, `pwd==NULL` returns without `close(fd)` (fd leak).
  - Security model strongly tied to root-owned, non-writable directory invariants.
- **Study notes**: File doubles as module + utility backend; read together with `pam_timestamp_check.c` for control-flow reuse.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/pam_timestamp_check.8.xml`
- **Purpose**: Man page for `pam_timestamp_check` utility (`-k` invalidate, `-d` monitor loop).
- **Important symbols/config**: Exit status contract (0/2/3/4/5/6/7), optional `target_user`.
- **Dependencies**: DocBook toolchain.
- **Integration role**: Operational tooling for inspecting/removing cached auth timestamps.
- **Risks**:
  - `FILES` section references `/var/run/sudo/...`, which appears inconsistent with module’s `TIMESTAMPDIR` (`/var/run/pam_timestamp/...`).
  - Minor self-reference oddity in SEE ALSO (`pam_timestamp_check` cites itself).
- **Study notes**: Useful for scripting auth-cache checks due to explicit exit codes.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/pam_timestamp_check.c`
- **Purpose**: Builds utility by reusing `pam_timestamp.c` with `#define PAM_TIMESTAMP_MAIN 1`.
- **Important symbols/config**: Single-include composition pattern.
- **Dependencies**: Entire `pam_timestamp.c` dependency set.
- **Integration role**: Avoids code duplication; CLI behavior lives in `pam_timestamp.c` `#else` branch.
- **Risks**: Compile-time branch coupling can hide utility-specific regressions until runtime tests.
- **Study notes**: Entry point is not standalone logic; debugging should target shared source.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/sha1.c`
- **Purpose**: In-tree SHA-1 digest implementation used by legacy HMAC path.
- **Important symbols/config**:
  - Core primitives `F/G/H`, rotate `RL`, block process `sha1_process`
  - Public API: `sha1_init`, `sha1_update`, `sha1_output`
  - `SHA1_BLOCK_SIZE` framing and padding logic
- **Dependencies**: `sha1.h`, endian/network conversion (`htonl`), PAM memory wipe macros.
- **Integration role**: Cryptographic primitive under `hmacsha1.c` fallback.
- **Risks**:
  - Custom crypto implementation increases maintenance/audit burden.
  - Potential subtle portability issues from manual endian/length handling.
- **Study notes**: Includes explicit buffer wiping for intermediate state.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/sha1.h`
- **Purpose**: Defines SHA-1 context struct, constants, and API.
- **Important symbols/config**: `SHA1_BLOCK_SIZE=64`, `SHA1_OUTPUT_SIZE=20`, `struct sha1_context`.
- **Dependencies**: `stdint.h`, `pam_cc_compat.h`.
- **Integration role**: Internal contract for SHA-1 fallback implementation.
- **Risks**: Public struct layout couples callers to implementation details.
- **Study notes**: Context tracks both byte count and pending block; important for incremental hashing correctness.

## FILE: `sources/base-system/linux-pam/modules/pam_timestamp/tst-pam_timestamp`
- **Purpose**: Minimal shell test wrapper to `dlopen` built module.
- **Important symbols/config**: Calls shared test helper `../../tests/tst-dlopen .libs/pam_timestamp.so`.
- **Dependencies**: Build tree layout and `tst-dlopen` helper.
- **Integration role**: Sanity check that module loads as shared object.
- **Risks**: Only validates loadability, not auth/session functional behavior.
- **Study notes**: Complements Meson `test('dlopen ' + module, ...)` pattern for all modules.

