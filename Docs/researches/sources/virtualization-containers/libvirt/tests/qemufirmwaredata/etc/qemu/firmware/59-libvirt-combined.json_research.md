# Research: sources/virtualization-containers/libvirt/tests/qemufirmwaredata/etc/qemu/firmware/59-libvirt-combined.json

Source group: `group-029779-ed11ea73e68a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `20-libvirt-bios.json` (SeaBIOS descriptor)

- **Purpose**
  - Declares a legacy BIOS firmware option (`SeaBIOS`) for QEMU firmware discovery in libvirt test data.

- **Important symbols/configuration**
  - `interface-types: ["bios"]`: marks this as non-UEFI boot firmware.
  - `mapping.device: "memory"` + `mapping.filename: "/usr/share/seabios/bios-256k.bin"`: firmware is loaded as a memory-mapped BIOS blob.
  - `targets`:
    - `architecture`: `i386`, `x86_64`
    - `machines`: `pc-i440fx-*`, `pc-q35-*`
  - `features`: `acpi-s3`, `acpi-s4` (sleep state support markers).
  - `tags`: empty.

- **Dependencies**
  - SeaBIOS binary at `/usr/share/seabios/bios-256k.bin`.
  - QEMU machine families matching listed globs.
  - Libvirt/QEMU firmware JSON parser behavior for `mapping` and `targets`.

- **Integration role**
  - Serves as one candidate in firmware selection logic; likely used by tests to validate BIOS-mode matching for x86 machine types.

- **Risks**
  - Hardcoded host path can mismatch distro layout.
  - Machine glob drift (new/renamed machine types) can cause selection misses.
  - Empty `tags` provides no extra selector metadata.

- **Study notes**
  - Compare against UEFI descriptors to understand libvirt’s BIOS-vs-UEFI resolution precedence.
  - Check how `features` influence guest capability filtering (if at all for BIOS).


### `59-libvirt-combined.json` (OVMF combined image descriptor)

- **Purpose**
  - Declares a UEFI firmware profile for x86_64 Q35 VMs using a **combined** OVMF flash image with secure boot/SMM-related capabilities.

- **Important symbols/configuration**
  - `interface-types: ["uefi"]`.
  - `mapping`:
    - `device: "flash"`
    - `mode: "combined"`
    - `executable.filename: "/usr/share/edk2/ovmf/OVMF.combined.fd"`
    - `executable.format: "raw"`
  - `targets`:
    - `architecture: "x86_64"`
    - `machines: ["pc-q35-*"]`
  - `features`:
    - power/runtime: `acpi-s3`
    - security/platform: `secure-boot`, `requires-smm`, `enrolled-keys`
    - confidential computing: `amd-sev`
    - extra marker: `verbose-dynamic`
  - `tags`: empty.

- **Dependencies**
  - OVMF combined firmware file at `/usr/share/edk2/ovmf/OVMF.combined.fd`.
  - Q35 machine type on x86_64.
  - Libvirt/QEMU support for SMM + Secure Boot + SEV capability matching.

- **Integration role**
  - Represents a high-capability UEFI option in test firmware catalogs; likely exercises feature-based firmware filtering/selection in libvirt.

- **Risks**
  - Feature set may overconstrain selection if host/QEMU lacks one capability (notably `requires-smm`, `amd-sev`).
  - Combined flash mode assumptions may differ from split-code/vars deployments.
  - Path and package naming can vary across distributions.

- **Study notes**
  - Contrast with non-combined OVMF descriptors to see how `mode` alters selection and variable-store handling.
  - Validate how `enrolled-keys` is interpreted in tests vs runtime host state.


### `92-libvirt-masked.json` (empty file)

- **Purpose**
  - File content is empty in provided data; no declared firmware descriptor is available.

- **Important symbols/configuration**
  - None present.

- **Dependencies**
  - None inferable from content alone.

- **Integration role**
  - Likely a negative/edge-case test artifact (e.g., masked/ignored/invalid descriptor), but exact behavior is not derivable from this snippet.

- **Risks**
  - Empty JSON file can trigger parse failures if not explicitly handled by loader/test harness.
  - Ambiguity without surrounding test code increases interpretation risk.

- **Study notes**
  - Inspect adjacent test cases or loader logic to confirm whether this file is expected to be skipped, masked, or to produce a controlled error.

