# Research: sources/base-system/systemd/src/ukify/ukify.py

Source group: `group-008880-043d9ab67391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/ukify/ukify.py`

### Purpose
`ukify.py` is the main CLI implementation of `ukify`, which builds, signs, inspects, and key-generates Unified Kernel Images (UKIs) for systemd boot flows. It handles section assembly, PE mutation, Secure Boot signing, PCR measurement/signing integration, and config-file-driven argument resolution.

### Important Symbols / Configuration
- `UkifyConfig`: central typed options object created from argparse namespace.
- `ConfigItem` + `CONFIG_ITEMS`: declarative CLI/config schema; maps flags to config keys and parsing behavior.
- `finalize_options()`: main normalization/validation stage (verb mode, defaults, path resolution, signing constraints, profile/pcrsig constraints).
- `Section`, `UKI`, `pe_add_sections()`: core UKI section model and PE section injection logic.
- `SignTool` subclasses: `PeSign`, `SbSign`, `SystemdSbSign` strategy-style signing backend selection.
- `call_systemd_measure()`: invokes `systemd-measure` for PCR measurement, policy digest generation, and signatures.
- `make_uki()`: orchestration entrypoint for build verb.
- Constants with integration impact:
  - `EFI_ARCH_MAP` / `guess_efi_arch()`
  - `DEFAULT_CONFIG_DIRS`, `DEFAULT_CONFIG_FILE`
  - `KNOWN_PHASES`
  - `STUB_SBAT`, `ADDON_SBAT`
  - device/fw binary layout constants (`DEVICE_STRUCT_SIZE`, `FWHEADERMAGIC`, etc.)

### Dependencies
- Python stdlib: argparse, configparser, subprocess, tempfile, pathlib, struct, json, etc.
- Python packages:
  - required-ish: `pefile`
  - optional runtime paths: `Pillow` (splash check), `cryptography` (genkey), `lz4`, `zstandard`/`compression.zstd`
- External tools called via subprocess:
  - `readelf`, `systemd-measure`, `systemd-keyutil`
  - signing: `sbsign`/`sbverify`, `pesign`, `systemd-sbsign`
- System files/paths:
  - EFI platform size probe: `/sys/firmware/efi/fw_platform_size`
  - default stubs: `/usr/lib/systemd/boot/efi/...`
  - default config search in `/etc`, `/run`, `/usr/{local,}/lib/systemd`

### Integration Role
- Acts as the glue between user/build config, systemd tooling, PE binary manipulation, and Secure Boot/PCR ecosystems.
- Supports:
  - normal UKI build,
  - profile aggregation (`--join-profile`),
  - offline/online PCR signature workflows (`--policy-digest`, `--pcrsig`, `--join-pcrsig`),
  - inspection output for built UKIs.
- Encodes compatibility behavior for compressed kernels and legacy/old stubs (header alignment and symbol table stripping).

### Risks / Fragility Areas
- PE mutation is low-level and complex; malformed headers/size calculations can break bootability.
- Signing verification method names are semantically confusing (`verify()` returns true when signatures are absent); easy maintenance trap.
- Toolchain/runtime dependency drift can fail late (e.g., missing `systemd-measure`, missing decompression modules).
- `parse_efifw_dir()` uses `struct.pack('<p', magic)` for a 4-byte magic; this looks suspicious and should be validated against expected header wire format.
- `ConfigItem.parse_boolean()` error text appears to have a formatting typo (`'f"Invalid ...'`), reducing diagnostics quality.
- Broad file access/open checks in `check_inputs()` may surface permission issues late depending on config composition.

### Study Notes
- Read in this order for understanding:
  1. `parse_args()` → `apply_config()` → `finalize_options()`
  2. `make_uki()` orchestration
  3. `pe_add_sections()` PE internals
  4. `call_systemd_measure()` PCR flows
- Pay close attention to mutually exclusive flags and implicit defaults; much behavior is inferred, not explicit.
- For audits/tests, prioritize:
  - profile + pcrsig combinations,
  - compressed kernel formats,
  - signing backend permutations,
  - large initrd/firmware payload edge cases.

