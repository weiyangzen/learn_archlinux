# Research: sources/base-system/bluez/unit/test-mesh-crypto.c

## Purpose
Standalone crypto-validation harness for BlueZ Mesh sample vectors. It directly includes `mesh/crypto.c` and verifies key derivation, packet encryption/decryption, beacon generation, and proxy identity beacon calculations against known test vectors.

## Important Symbols / Config
- `struct mesh_crypto_test`: very large vector container (keys, nonces, MICs, packets, flags, addressing, segmentation metadata).
- Verification helpers: `verify_data`, `verify_bool`, `verify_uint{8,16,24,32,64}`, `verify_bool_not_both`.
- Core check functions: `check_encrypt`, `check_decrypt`, `check_encrypt_segment`, `check_decrypt_segment`, `check_beacon`, `check_id_beacon`, `check_s1`, `check_k128`, `check_k1/k2/k3/k4`.
- Uses many baked vectors (`s8_1_*`, `s8_2_*`, `s8_3_*`, `s8_4_*`, `s8_6_2`) mirroring mesh spec sample sections.
- Hard-fail behavior via macros (`EXIT*`) and `exit(1)`; not using `tester_add` framework.

## Dependencies
- Internal: direct source inclusion of `mesh/crypto.c` (white-box style), `client/display.h` for logging/color macros.
- Libell helpers (`l_*`): hex conversions, byte-order utilities, logging, memory management.
- No socket/I/O runtime dependencies; purely algorithmic test vectors.

## Integration Role
- Serves as deep regression validation for mesh cryptographic primitives and packet formatting.
- Validates both transport/network layer packet construction and inverse decode paths, including segmented and control paths.
- Covers secure/private beacons and proxy identity hash construction.

## Risks
- Direct inclusion of `mesh/crypto.c` tightly couples test build to implementation internals; refactors can break test compile behavior.
- Exits process on first mismatch, reducing aggregated failure visibility in CI output.
- Large vector data and duplicated flows make maintenance error-prone when protocol constants evolve.
- Uses hardcoded assumptions around header bit layout and segment math; subtle spec updates could invalidate many expected artifacts.

## Study Notes
- Main execution order maps to Mesh spec sections 8.1/8.2/8.3/8.4/8.6.
- `network_only` vectors isolate network layer checks without app payload crypto.
- Good reference file for understanding how CTL/AKF/AID/SEQZERO/SEG fields are encoded and verified end-to-end.
