# Research: sources/gaming/wine/dlls/wintrust/wintrust_main.c

Source group: `group-019803-5b982b29bea5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wintrust/wintrust_main.c`

- **Purpose:** Core Wine `wintrust` implementation layer for trust verification flows. It dispatches `WinVerifyTrust*` actions, builds provider state (`CRYPT_PROVIDER_DATA`), runs provider step pipelines, exposes helper APIs (`WTHelper*`), and manages trust policy registry flags.
- **Important symbols/configuration:**
  - Verification entrypoints: `WinVerifyTrust`, `WinVerifyTrustEx`.
  - Action-specific paths: `WINTRUST_PublishedSoftware`, `WINTRUST_CertActionVerify`, default verify/close paths.
  - Step execution infra: `struct wintrust_step`, `WINTRUST_AddTrustStepsFromFunctions`, `WINTRUST_ExecuteSteps`.
  - Provider-state lifecycle: `WINTRUST_AllocateProviderData`, `WINTRUST_DefaultClose`.
  - Cert self-signed check: `TrustIsCertificateSelfSigned` using Authority Key Identifier v1/v2 and subject/issuer fallback.
  - Policy flags from registry: `HKCU\Software\Microsoft\Windows\CurrentVersion\Wintrust\Trust Providers\Software Publishing\State`, with defaults set if missing.
- **Dependencies:**
  - Crypto/cert APIs (`CryptDecodeObjectEx`, `CertFindExtension`, `CertCompare*`, `CryptEnumOIDInfo`, `CryptSIPRetrieveSubjectGuid`).
  - Trust-provider function table loading (`WintrustLoadFunctionPointers`) and provider callbacks (`pfnInitialize`, `pfnObjectTrust`, etc.).
  - Win32 registry/UI (`Reg*`, `CryptUIDlgCertMgr`).
  - Wine debug/logging macros and private helper declarations (`wintrust_priv.h`).
- **Integration role:** This file is the orchestration hub between caller-facing WinTrust APIs and pluggable trust providers (Softpub/custom action GUID providers). It normalizes state-action semantics (`IGNORE/VERIFY/CLOSE`) and exposes chain-navigation helpers consumed by provider logic/policies.
- **Risks / gaps observed:**
  - Multiple `FIXME`/stubs: counter-signer handling not implemented, `WTHelperCertCheckValidSignature` stubbed, `FindCertsByIssuer` stubbed.
  - Potential correctness issue in `WINTRUST_AddSgnr`: insertion `memmove` appears to copy from `idxSigner + 1` to `idxSigner` (likely wrong direction for right-shift).
  - `WINTRUST_AddPrivData` appears to return `ret` initialized to `FALSE` and never set `TRUE` on success.
  - Trust behavior may diverge from native due to partial action support and TODOs around unknown actions/policy nuances.
- **Study notes:**
  - Trace provider callback contracts in `softpub`/related provider modules to understand expected `padwTrustStepErrors` semantics.
  - Verify memory ownership/lifetime expectations for signer/cert/private-data arrays against native behavior/tests.
  - Compare cert-action path differences (`pfnCertCheckPolicy = NULL`) with upstream Wine tests/native traces.

## `sources/gaming/wine/dlls/wintrust/wintrust_priv.h`

- **Purpose:** Private internal header declaring utility mutation helpers for `CRYPT_PROVIDER_DATA`.
- **Important symbols/configuration:**
  - `WINTRUST_AddStore`, `WINTRUST_AddSgnr`, `WINTRUST_AddCert`, `WINTRUST_AddPrivData`.
  - Include guard: `__WINTRUST_PRIV_H__`.
- **Dependencies:** Relies on WinTrust/Crypto types (`CRYPT_PROVIDER_DATA`, `HCERTSTORE`, `CRYPT_PROVIDER_SGNR`, `PCCERT_CONTEXT`, `CRYPT_PROVIDER_PRIVDATA`) defined in public WinTrust/Crypto headers.
- **Integration role:** Shared contract between `wintrust_main.c` and other `wintrust` internals/providers for building signer/cert/store/private-data structures during trust evaluation.
- **Risks / gaps observed:**
  - Header is declaration-only; safety depends on implementation correctness in `wintrust_main.c` (notably add-signer/add-privdata issues above).
  - No explicit annotations/docs for ownership semantics in function prototypes, which can cause misuse.
- **Study notes:**
  - Cross-check all callers of these helpers to confirm expected insertion behavior and memory ownership transfer assumptions.
  - Add/inspect tests around signer insertion order, private-data deduplication, and error propagation.

