# Research: sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-bootloader.ldargs

Source group: `group-029683-5a0a3729d5a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-base.args`
- Purpose: Golden expected `bhyve` CLI output for the aarch64 “base” XML-to-argv conversion test.
- Important symbols/configuration: `-c 1`, `-m 214`, `-s 0:0,hostbridge`, default `-o bootrom=fakeubootpath/u-boot.bin`, virtio-net at slot `3:0` with fixed MAC, virtio-blk at `2:0` from `/tmp/freebsd.img`.
- Dependencies: `bhyve` command format, test harness substitutions (`fakeubootpath`, `faketapdev`), and stable PCI slot ordering.
- Integration role: Asserts exact argument rendering from `bhyvexml2argv-base.xml`; acts as regression guard for ARM64 defaults.
- Risks: Highly string-fragile; changes in default bootrom path logic or device ordering will fail test even if behavior is acceptable.
- Study notes: Memory conversion is notable (`219136` KiB XML -> `-m 214` MB in argv).

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-base.ldargs`
- Purpose: Loader/daemon-side args fixture companion for base case.
- Important symbols/configuration: Contains only `dummy`.
- Dependencies: Test harness likely requires `.ldargs` file presence even when no extra loader args apply.
- Integration role: Placeholder to satisfy fixture contract.
- Risks: Semantics are implicit; unclear to newcomers why `dummy` is acceptable.
- Study notes: Indicates this scenario validates main `bhyve` argv, not a separate loader commandline.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-base.xml`
- Purpose: Input domain definition for baseline aarch64 bhyve argv generation.
- Important symbols/configuration: `<domain type='bhyve'>`, `<memory>219136</memory>`, `<vcpu>1</vcpu>`, raw file-backed virtio disk (`vda`), bridged virtio NIC with fixed PCI address.
- Dependencies: Libvirt bhyve driver XML parser, implicit ARM64 bootloader defaulting logic (no explicit `<loader>` present).
- Integration role: Source fixture paired with `...-base.args` to verify deterministic translation.
- Risks: Uses host-specific `/tmp/freebsd.img`; portability handled only if harness mocks/normalizes paths.
- Study notes: Disk address metadata (`controller/bus/target/unit`) maps into `-s 2:0,...`; NIC PCI address maps to `-s 3:0,...`.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-bootloader.args`
- Purpose: Expected argv for case with explicit bootloader path in XML.
- Important symbols/configuration: Same as base, except `-o bootrom=/usr/local/share/u-boot/u-boot-bhyve-arm64/u-boot.bin`.
- Dependencies: Correct handling of `<os><loader>` override.
- Integration role: Regression check that explicit loader supersedes default/fake bootrom path.
- Risks: Hardcoded FreeBSD-style path may need fixture adaptation across environments if not fully mocked.
- Study notes: Useful contrast against base fixture to isolate only bootrom derivation behavior.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-bootloader.ldargs`
- Purpose: Loader args companion fixture for explicit-bootloader case.
- Important symbols/configuration: `dummy`.
- Dependencies: Same fixture-contract dependency as other `.ldargs`.
- Integration role: Placeholder to keep test matrix uniform.
- Risks: Minimal, but can mask whether `.ldargs` is ever meaningfully validated in this path.
- Study notes: No additional loader-stage CLI expected despite explicit XML `<loader>`.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-bootloader.xml`
- Purpose: XML input testing explicit ARM64 U-Boot loader handling.
- Important symbols/configuration: `<loader readonly='yes'>/usr/local/share/u-boot/u-boot-bhyve-arm64/u-boot.bin</loader>` plus same disk/NIC config as base.
- Dependencies: Libvirt XML loader parsing and bhyve bootrom argument emission.
- Integration role: Input side of explicit bootrom override regression pair.
- Risks: Readonly attribute is present but this fixture only checks argv string generation, not runtime loader-file semantics.
- Study notes: Good canonical example for mapping `<loader>` to `-o bootrom=...`.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-console.args`
- Purpose: Expected argv when an nmdm console is defined.
- Important symbols/configuration: Base args plus `-o console=/dev/nmdm0A`.
- Dependencies: Console device translation logic; source master endpoint selection from XML.
- Integration role: Verifies console mapping is appended and correctly formatted.
- Risks: Device-node naming is host-specific; test depends on abstracted fixture comparison rather than real device existence.
- Study notes: Only master path appears in argv; slave path remains XML-side metadata.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-console.ldargs`
- Purpose: Loader args companion for console scenario.
- Important symbols/configuration: `dummy`.
- Dependencies: Fixture shape expectations in test harness.
- Integration role: Placeholder with no functional loader args.
- Risks: Same discoverability issue as other dummy `.ldargs`.
- Study notes: Confirms console affects primary bhyve argv, not loader args.

### `sources/virtualization-containers/libvirt/tests/bhyvexml2argvdata/aarch64/bhyvexml2argv-console.xml`
- Purpose: XML input validating nmdm console conversion for ARM64 bhyve guests.
- Important symbols/configuration: `<type arch='aarch64'>hvm</type>`, `<console type='nmdm'>` with `master='/dev/nmdm0A'` and `slave='/dev/nmdm0B'`, plus baseline disk/NIC.
- Dependencies: Arch-aware bhyve XML handling and console source parsing.
- Integration role: Source fixture for `...-console.args`, proving console option synthesis.
- Risks: If parser behavior changes for `arch` defaults, this fixture may overlap/duplicate base behavior and create maintenance churn.
- Study notes: Demonstrates explicit `arch='aarch64'` form, whereas base/bootloader omit `arch` and rely on test context defaults.

