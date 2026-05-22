# Research: sources/arch-packaging/packages/gnupg/0015-gpg-emit-RSA-pubkey-algorithm-when-in-compatibility-.patch

## Purpose
Ensure legacy compatibility modes generate interoperable key algorithms (defaults to RSA3072) and expose compliance labels for reporting/errors.

## Important Symbols/Config
- Adds `gnupg_compliance_label()` in `common/compliance.{c,h}`.
- `set_compliance_option` sets `opt.def_new_key_algo = "rsa3072/cert,sign+rsa3072/encr"` for RFC4880/RFC2440 modes.
- `g10/keygen.c:parse_key_parameter_part` rejects unsupported pubkey algos in legacy modes.
- Documentation revised around compliance semantics and `default-new-key-algo` caveats.

## Dependencies
- Compliance mode infra and keygen parameter parser.

## Integration Role
Prevents compliance mode from silently producing keys legacy peers cannot handle.

## Risks
- User workflows expecting ECC defaults under compatibility mode will now fail or switch behavior.

## Study Notes
- Interop-focused fix for bug `7511`; tightly coupled with compliance cleanup and mode split patches.
