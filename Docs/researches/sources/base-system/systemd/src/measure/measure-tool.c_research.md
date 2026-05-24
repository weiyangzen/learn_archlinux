# Research: sources/base-system/systemd/src/measure/measure-tool.c

Source group: `group-008730-7d8c70edfee7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/measure/measure-tool.c`

**Purpose**
- Implements `systemd-measure`, a CLI to pre-calculate TPM PCR11 values for UKI boot measurements, and optionally derive/sign TPM2 PolicyPCR digests.
- Models how `sd-stub` extends PCRs from UKI sections and boot phases, so expected values can be generated offline or compared to live state.

**Important symbols and configuration**
- Global args/state:
  - `arg_sections[_UNIFIED_SECTION_MAX]` for UKI PE section inputs (`--linux`, `--initrd`, etc.).
  - `arg_banks` for digest banks (`SHA1/SHA256/SHA384/SHA512`), defaults to all.
  - Key/cert options: `arg_private_key`, `arg_public_key`, `arg_certificate`, plus `*_source_type`.
  - Output/options: `arg_json_format_flags`, `arg_phase`, `arg_current`, `arg_append`.
- Core verbs:
  - `status`: reads current PCR11 values from sysfs.
  - `calculate`: computes expected PCR11 values for configured phases.
  - `policy-digest`: computes TPM PolicyPCR digests (JSON only).
  - `sign`: same as policy-digest plus signature generation.
- PCR modeling primitives:
  - `PcrState` struct holds per-bank digest implementation and current/saved PCR value.
  - `pcr_state_extend()`: performs TPM-like extend (`H(old_pcr || new_digest)`).
  - `measure_kernel()`: hashes configured UKI sections (section-name hash + section-content hash extension behavior).
  - `measure_phase()`: hashes colon-delimited phase tokens and extends per token.
  - `pcr_states_save()/restore()`: reuse same kernel baseline for multiple phase scenarios.

**Dependencies**
- Internal systemd modules: JSON (`sd-json`), option parsing, TPM2 helpers, EFI variables/stub feature probing, UKI section definitions, logging/table/pager utilities.
- OpenSSL via dynamic loader (`dlopen_libcrypto`, EVP APIs, PEM/X509 handling, signing/fingerprinting).
- Linux runtime interfaces:
  - `/sys/class/tpm/tpm0/pcr-<bank>/...` for live PCR reads.
  - EFI variables (`efi_get_variable_string`, `efi_stub_get_features`) for validation/warnings.

**Integration role**
- User-space bridge between UKI content and TPM policy material:
  - Produces PCR expectations for provisioning/attestation workflows.
  - Produces JSON policy/signature payloads consumable by tooling expecting bank-indexed PCR policy objects (`pcrs`, `pol`, optional `sig`, `pkfp`).

**Risks / edge cases**
- Correctness depends on parity with stub measurement semantics; code warns if kernel/stub features suggest mismatch.
- `--current` bypasses virtual recomputation; useful but can hide content/phase modeling issues.
- Bank availability is runtime-dependent; selected banks may not exist on host TPM sysfs.
- Policy signatures are always SHA256-based even when PCR bank hash differs; intentional but easy to misinterpret.
- Input constraints are strict (`--public-key` and `--certificate` mutually exclusive, key-source requires cert, `--append` only for signing flow).

**Study notes**
- Good file to trace systemd-style CLI architecture (`parse_argv` + `dispatch_verb`) and static destructor cleanup patterns.
- Key logic to focus on for trust modeling:
  - `measure_kernel()` section measurement ordering/content behavior.
  - `measure_phase()` tokenization/normalization via `normalize_phase()`.
  - `build_policy_digest()` JSON schema and signing path.


## `sources/base-system/systemd/src/measure/meson.build`

**Purpose**
- Declares build target for `systemd-measure`.

**Important configuration**
- Adds one executable entry:
  - `name: 'systemd-measure'`
  - `sources: measure-tool.c`
  - `dependencies: libopenssl_cflags`
  - build `conditions`: `HAVE_BLKID`, `HAVE_OPENSSL`, `HAVE_TPM2`

**Dependencies**
- Build-time feature gates ensure tool is compiled only when required TPM2/OpenSSL/blkid support is enabled.

**Integration role**
- Connects `measure-tool.c` into systemd’s executable set under libexec template conventions.

**Risks / study notes**
- Tool silently absent in builds missing any gate; downstream packaging/tests must account for conditional availability.
- Worth checking broader meson options to see where `HAVE_*` are set and how this affects distro-specific builds.

