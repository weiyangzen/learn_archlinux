## Chunk Notes: `sources/virtualization-containers/qemu/pc-bios/skiboot.lid` (bytes `1310720-1572864`)

### What this chunk appears to be
- This is a **string/symbol-heavy region** of a compiled `skiboot` firmware LID image, not readable C source.
- It contains:
  - Log/error format strings
  - Function/assert symbol names
  - Device-tree node/property names
  - Platform compatible strings
  - Embedded library identifiers (e.g., mbedTLS, TPM/TSS, libflash, libxz)

### Purpose inferred from visible content
- Provides runtime diagnostics and interfaces for:
  - **FSP services** (`hw/fsp/*`: console, RTC, NVRAM, sysparam, surveillance, code update, sensors, LEDs, dump, IPMI bridge, OCC)
  - **IPMI/BMC paths** (`hw/ipmi/*`, AST BMC logic)
  - **Flash/PNOR access** (`libflash/*`, MBOX/HIOMAP protocols, FFS parsing)
  - **Secure/trusted boot** (`libstb/*`, CVC verification, TPM drivers, secvar/EDK2 compatibility)
  - **Platform HDAT/VPD/device-tree construction** (`hdata/*`, `platforms/*`)

### Important symbols / configuration surfaces seen
- Device-tree related keys include:
  - `ibm,opal-*`, `ibm,secureboot-*`, `ibm,secvar-backend`, `linux,sml-base`, `linux,sml-size`, `ibm,cvc-*`
- Security mode controls/messages:
  - `secure-enabled`, `force-secure-mode`, `trusted-enabled`, `force-trusted-mode`
- Flash transport negotiation:
  - `MBOX-FLASH`, `HIOMAP`, protocol-version negotiation/recovery strings
- Crypto stack identifiers:
  - `mbed TLS 2.16.2`, many `MBEDTLS_*` feature flags, X509/PKCS7 parse/verify errors
- TPM/TSS layer:
  - Extensive TPM2 command, algorithm, RC decoding strings and `tss20` execution trace paths

### Dependencies indicated by this chunk
- Internal modules: `hw/*`, `hdata/*`, `platforms/*`, `core/*`
- External/embedded libs:
  - `libflash`, `libstb`, `ccan`, `mbedtls`, `ibmtpm20tss`, `libxz`
- Heavy reliance on:
  - Device-tree/FDT plumbing
  - FSP/IPMI/BMC transport layers
  - TPM + certificate parsing/verification logic

### Integration role inside firmware
- This chunk looks like a **cross-cutting diagnostics + metadata hub** for major boot/runtime subsystems:
  - Boot-time platform discovery (HDAT/SPIRA/VPD)
  - Host-service/FSP handshakes
  - Flash update and code-update flows
  - Security policy enforcement and measured/verified boot
- Presence of many `assert failed at ...` strings suggests asserts are compiled into this build for failure reporting.

### Risks / audit attention points
- **Large attack/error surface** in security-sensitive paths:
  - PKCS7/X509 parsing, TPM NV index handling, secure variable updates
- **Robustness risks** in many async message flows:
  - repeated “allocation failed”, “queue failed”, timeout/error strings across FSP/IPMI paths
- **State-machine fragility** suggested by many explicit invalid-state messages (RTC/TPO, LED, dump, codeupdate, surveillance)
- **Platform-specific branching complexity** (many compatible strings/board variants) raises regression risk across hardware targets.

### Study notes (next steps)
- Correlate key string families to source in:
  - `hw/fsp/*` (first), `libstb/secvar/*`, `libflash/*`, `hdata/*`
- Prioritize review of:
  - Secure boot + secvar update/verification paths
  - MBOX/HIOMAP error recovery and window/erase/write semantics
  - FSP code update commit/swap/marker LID handling
- For this chunk specifically, treat findings as **evidence of included subsystems**, not full behavioral proof without disassembly/source context.
