# Research: sources/security/openssl/providers/implementations/build.info

Source group: `group-027040-a7327971c27f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/implementations/build.info`

### Purpose
Defines which implementation subdirectories are included when building OpenSSL provider implementations.

### Important symbols / configuration
- `SUBDIRS=...` is the only setting in this snippet.
- Listed submodules:
  - `digests`, `ciphers`, `rands`, `macs`, `kdfs`
  - `exchange`, `keymgmt`, `signature`, `asymciphers`
  - `encode_decode`, `storemgmt`, `kem`, `skeymgmt`

### Dependencies
- Build-system dependency: each named subdirectory must exist and provide its own compatible `build.info` content.
- Logical dependency: provider feature coverage depends on these modules being present and correctly wired.

### Integration role
- Acts as a top-level aggregation point for provider implementation components.
- Controls which cryptographic primitive families and key/storage/encoding services are compiled into the provider layer.

### Risks
- Missing/renamed subdirectory can break builds or silently drop functionality.
- Feature drift risk if `SUBDIRS` is not updated when adding/removing implementation categories.
- Security/compliance risk if expected primitives (e.g., KDF/KEM/signature) are omitted unintentionally.

### Study notes
- Useful next step is to inspect each listed subdirectory’s own `build.info` to map exact source files, conditional flags, and algorithm registrations.
- Pay special attention to newer categories like `kem` and `skeymgmt`, which may indicate post-quantum or newer key lifecycle support paths.

