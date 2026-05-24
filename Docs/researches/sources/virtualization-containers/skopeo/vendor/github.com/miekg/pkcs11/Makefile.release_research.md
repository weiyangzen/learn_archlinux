# Research: sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/Makefile.release

Source group: `group-037334-3bd4b906c4ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/.gitignore`
- Purpose: Excludes local dev/test artifacts for this vendored library.
- Important config: `tags`, `test_db/*/generation`, `test_db/*/*.lock`.
- Dependencies/integration: Supports local SoftHSM test workflows; no runtime impact.
- Risks: Vendored test DB files may still appear (`hsm.db` exists), so repository hygiene is imperfect.
- Study notes: Indicates upstream test setup generates DB/lock artifacts.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/LICENSE`
- Purpose: BSD-3-Clause style license for `miekg/pkcs11`.
- Important terms: Redistribution allowed with notice retention; no endorsement using author/contributor names; warranty disclaimer.
- Dependencies/integration: Governs legal reuse in Skopeo vendor tree.
- Risks: Downstream redistribution must preserve license text in source/binary documentation.
- Study notes: Standard permissive license; low integration friction.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/Makefile.release`
- Purpose: Release automation for upstream library version/tag workflow.
- Important symbols/config: Generates temporary `version_release.go`, reads `pkcs11.Release.String()`, tags as `v$(VERSION)`, commits `Release $(VERSION)`.
- Dependencies: `go`, `git`, `release` build tag, `version.go`/`release.go` version data.
- Integration role: Upstream maintenance only; irrelevant to Skopeo runtime.
- Risks: Automates commit/tag/push directly; unsafe if run in vendored subtree or dirty tree.
- Study notes: Release process is code-driven via version struct, not artifact publishing.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/README.md`
- Purpose: Usage guide and minimal PKCS#11 example flow.
- Important symbols/config: `SOFTHSM_CONF`, sample module path (`libsofthsm2.so`), lifecycle (`Initialize`/`Finalize`/`Destroy`), session/login/digest pattern.
- Dependencies: SoftHSM/SoftHSM2 runtime, PKCS#11 module shared library.
- Integration role: Onboarding docs for consumers of this wrapper.
- Risks: Example uses `panic` and hardcoded PINs; suitable for demo only.
- Study notes: Confirms API is intentionally verbose and close to PKCS#11 semantics.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/error.go`
- Purpose: Maps numeric `CK_RV` values to symbolic names for error reporting.
- Important symbols/config: `strerror map[uint]string`, generated hint comment using `awk`.
- Dependencies: Used by `Error.Error()` in `types.go`.
- Integration role: Human-readable diagnostics across the wrapper.
- Risks: Map may lag newer PKCS#11 return codes, causing empty string descriptions.
- Study notes: Contains core/common codes plus vendor-defined sentinel.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/hsm.db`
- Purpose: Binary SQLite database used by test token backend (SoftHSM-era fixture).
- Important observed schema artifacts: Tables `Token`, `Objects`, `Attributes`; indexes/triggers for object-attribute cleanup.
- Dependencies: Referenced by `softhsm.conf` (`0:hsm.db`).
- Integration role: Test fixture/state, not library code.
- Risks: Binary fixture in vendor tree can go stale, be non-reproducible, or leak test material.
- Study notes: Treat as opaque test asset; inspect via `sqlite3` when needed rather than raw bytes.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/params.go`
- Purpose: Builds mechanism parameter blobs for complex PKCS#11 operations (GCM, PSS, OAEP, ECDH1).
- Important symbols/config: `GCMParams` (manual `Free()` lifecycle), `NewPSSParams`, `OAEPParams`, `ECDH1DeriveParams`, C helpers `put*Params` for alignment-sensitive field writes.
- Dependencies: cgo + `pkcs11go.h`; `arena` allocator from `types.go`.
- Integration role: Safe(ish) bridge for pointer-bearing PKCS#11 structs passed via `NewMechanism`.
- Risks: Caller must free `GCMParams`; lifetime mistakes can leak memory or invalidate pointers.
- Study notes: Explicitly handles HSMs that overwrite IV (e.g., CloudHSM), which drives atypical memory ownership.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/pkcs11.go`
- Purpose: Main cgo wrapper implementing `Ctx` and nearly full PKCS#11 API surface.
- Important symbols/config: C `struct ctx` with dynamic loading (`dlopen`/`LoadLibrary`), Go `Ctx` methods (`Initialize`, sessions, object ops, crypto ops, key mgmt, RNG, slot events), `#cgo` platform link flags.
- Dependencies: `pkcs11go.h`, system dynamic loader, module-provided `C_GetFunctionList`.
- Integration role: Core runtime bridge enabling Skopeo (indirectly) to use HSM-backed cryptographic operations.
- Risks: Heavy manual memory management; pointer/length handling is error-prone.
- Risks: `VerifyRecover` Go method calls `C.DecryptVerifyUpdate` instead of `C.VerifyRecover` (appears suspicious and worth targeted verification).
- Risks: Assumes Go `uint` matches `CK_ULONG` size.
- Study notes: Two-call allocation pattern is repeated for variable-length outputs (`*_Final`, `Encrypt`, `Digest`, etc.).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/pkcs11.h`
- Purpose: Upstream PKCS#11 umbrella header defining function declarations, function pointer typedefs, and `CK_FUNCTION_LIST`.
- Important symbols/config: Macro contract (`CK_PTR`, `CK_DECLARE_FUNCTION`, etc.), includes `pkcs11t.h` and `pkcs11f.h`.
- Dependencies: Requires platform macro definitions before include; consumed through `pkcs11go.h`.
- Integration role: Canonical API declarations for C side of wrapper.
- Risks: Packing/macro mismatches across platforms can silently break ABI.
- Study notes: File is spec-derived; order and macro wiring are intentional.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/pkcs11f.h`
- Purpose: Ordered PKCS#11 function prototype list using macro indirection.
- Important symbols/config: `CK_PKCS11_FUNCTION_INFO(...)` entries for all Cryptoki operations.
- Dependencies: Included multiple times under different macro definitions by `pkcs11.h`.
- Integration role: Single source of truth for declaring API functions and function-pointer members.
- Risks: Order sensitivity is documented; edits can break generated declarations/ABI expectations.
- Study notes: Pure declaration metadata; no behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/pkcs11go.h`
- Purpose: Local adapter header configuring macro defaults and structure packing for cgo compatibility.
- Important symbols/config: `CK_*` macro definitions, optional `PACKED_STRUCTURES`, custom aligned `ckInfo` copy type.
- Dependencies: Includes upstream `pkcs11.h`.
- Integration role: Critical ABI shim, especially for Windows unaligned-field behavior.
- Risks: Incorrect packing settings can corrupt data reads/writes.
- Study notes: `ckInfo` workaround is key to Go access on packed structs.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/pkcs11t.h`
- Purpose: PKCS#11 base type/constants/mechanism definitions (v2.40).
- Important symbols/config: Massive constant space (`CKR_*`, `CKM_*`, `CKA_*`, struct layouts like `CK_GCM_PARAMS`, `CK_RSA_PKCS_OAEP_PARAMS`).
- Dependencies: Used by wrapper C and by constant generation into Go.
- Integration role: ABI and numeric constant authority.
- Risks: Version drift vs newer PKCS#11 revisions can miss newer mechanisms/return codes.
- Study notes: This header drives `zconst.go` generation and parameter struct compatibility.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/release.go`
- Purpose: Library version metadata gated by `release` build tag.
- Important symbols/config: `Release = R{1,1,1}`, `R.String()`.
- Dependencies: Used by `Makefile.release` temporary program.
- Integration role: Upstream release tooling, not runtime semantics.
- Risks: Tag/version mismatch if not synchronized with actual vendored commit.
- Study notes: Build-tagged to isolate release metadata path.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/softhsm.conf`
- Purpose: SoftHSM v1-style slot mapping for local testing.
- Important config: `0:hsm.db`.
- Dependencies: SoftHSM runtime reads this via `SOFTHSM_CONF`.
- Integration role: Legacy test configuration.
- Risks: Hardcoded relative path; brittle outside expected working directory.
- Study notes: Pairs with bundled `hsm.db`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/softhsm2.conf`
- Purpose: SoftHSM2 test configuration.
- Important config: `objectstore.backend=file`, `directories.tokendir=test_data`, `slots.removable=false`, log level `INFO`.
- Dependencies: SoftHSM2 runtime.
- Integration role: Alternate modern test backend config.
- Risks: Relative `test_data` path can create nondeterministic state if cwd differs.
- Study notes: Indicates migration/testing across both SoftHSM generations.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/types.go`
- Purpose: Core Go-side types, conversion helpers, memory arena, and mechanism/attribute marshaling.
- Important symbols/config: `arena` allocator, `toError`, `NewAttribute`, `cAttributeList`, `Mechanism` + `cMechanism`, `cMessage` empty-slice guard.
- Dependencies: cgo helpers (`putAttributePval`, `putMechanismParam`), `error.go` map, `params.go` generators.
- Integration role: Shared plumbing used by nearly all high-level API methods.
- Risks: Panics on unsupported attribute/mechanism parameter types; implicit type encoding (`uintToBytes`) depends on platform size assumptions.
- Study notes: `generator` field defers serialization for pointer-rich parameters (GCM/OAEP/ECDH).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/vendor.go`
- Purpose: Defines vendor-specific PKCS#11 constants (nCipher and Mozilla NSS ranges/extensions).
- Important symbols/config: `NFCK_VENDOR_NCIPHER`, `NSSCK_VENDOR_NSS`, many `CKM_NSS_*`, `CKA_TRUST_*`, etc.
- Dependencies: Extends generated base constants (`CKM_VENDOR_DEFINED`, etc.).
- Integration role: Enables consumers to reference non-standard mechanisms/attributes without hardcoding numbers.
- Risks: Vendor constant sets may age as upstream vendor APIs evolve.
- Study notes: Pure constant extension; no runtime logic.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/miekg/pkcs11/zconst.go`
- Purpose: Auto-generated Go constants mirror from PKCS#11 headers.
- Important symbols/config: Large constant corpus (`CK*`) marked generated by `const_generate.go`.
- Dependencies: Generated from header definitions (`pkcs11t.h`); referenced throughout wrapper and consumers.
- Integration role: Compile-time numeric API surface for all PKCS#11 operations.
- Risks: Manual edits will be lost; regeneration must stay aligned with header version to avoid subtle mismatch.
- Study notes: Central source for constants used by Skopeo-side callers.

