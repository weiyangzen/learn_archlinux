# Research: sources/gaming/wine/dlls/rsaenh/tests/Makefile.in

Source group: `group-019392-ea4b55a67ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rsaenh/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `rsaenh` and build inputs.
- **Important symbols/config**:
  - `TESTDLL = rsaenh.dll`
  - `IMPORTS = advapi32`
  - `SOURCES = rsaenh.c`
- **Dependencies**: Links tests against `advapi32` CryptoAPI surface.
- **Integration role**: Registers this test unit in Wine’s `dlls/rsaenh/tests` test build.
- **Risks**: Minimal; if imports or source list drift from actual API usage, build/link failures occur.
- **Study notes**: Good entry point for understanding which runtime DLL/API family the test is validating.

## `sources/gaming/wine/dlls/rsaenh/tests/rsaenh.c`
- **Purpose**: Large conformance/regression suite for legacy CryptoAPI provider behavior (`rsaenh`), including RSA full providers and RSA AES/SChannel variants.
- **Important symbols/config**:
  - Global provider matrix: `szProviders = {MS_ENHANCED_PROV_A, MS_DEF_PROV_A, MS_STRONG_PROV_A}`, `iProv`, macros `ENHANCED_PROV/BASE_PROV/STRONG_PROV`.
  - Environment setup/teardown: `init_base_environment()`, `clean_up_base_environment()`, `init_aes_environment()`, `clean_up_aes_environment()`.
  - Test data fixtures: `cTestData`, large hardcoded key/signature blobs (`abPlainPrivateKey`, `signBlob`, `PRIVATE_EXCH_blob`, `PUBLIC_EXCH_blob`, etc.), known-answer hashes/ciphertexts.
  - Provider/container identity helper: `uniquecontainer()` reads `HKLM\Software\Microsoft\Cryptography\MachineGuid`.
- **Dependencies**:
  - Win32 CryptoAPI (`wincrypt.h`): context/key/hash import/export/derive/encrypt/decrypt/sign/verify.
  - Registry APIs (`winreg.h`) for unique container naming checks.
  - Wine test framework (`wine/test.h`) with `ok`, `skip`, `win_skip`, `todo_wine`, `broken`, contextual tracing.
- **Integration role**:
  - `START_TEST(rsaenh)` orchestrates provider-by-provider execution, then dedicated AES/SHA2/SChannel/null-provider/round-trip paths.
  - Encodes expected cross-version/provider semantics and historical quirks as executable compatibility spec for Wine’s crypto provider implementation.
- **Key coverage areas**:
  - Provider params/random generation.
  - Hash families (MD2/MD4/MD5/SHA1/SHA2), hash lifecycle/duplication/state rules.
  - Symmetric crypto modes and algorithms (RC2/RC4/DES/3DES/AES), salt/effective-keylen behavior, bad-data recovery/state reset.
  - HMAC/MAC correctness and edge behavior.
  - RSA encrypt/decrypt/signature verification/import/export/key permissions/container behavior.
  - TLS/SChannel-specific derivation (`CALG_SCHANNEL_MASTER_HASH`, `CALG_TLS1PRF`, MAC/ENC key derivation).
- **Risks**:
  - High platform sensitivity: many assertions depend on provider flavor and Windows-version differences (`broken()`/`todo_wine` markers).
  - Hardcoded vectors and blob formats are brittle if CryptoAPI semantics evolve.
  - Some helper code (e.g., `uniquecontainer()`) does limited registry error handling, so unusual environments may produce noisy failures.
  - Stateful container/keyset creation/deletion can interact with environment permissions/profiles.
- **Study notes**:
  - Start with `START_TEST(rsaenh)` to map execution flow.
  - Track tests by API family (context, hash, symmetric, asymmetric, SChannel) rather than by file order.
  - Pay close attention to provider-conditional expectations (`BASE_PROV`, `ENHANCED_PROV`, `STRONG_PROV`) and compatibility markers; they explain many non-obvious assertions.

