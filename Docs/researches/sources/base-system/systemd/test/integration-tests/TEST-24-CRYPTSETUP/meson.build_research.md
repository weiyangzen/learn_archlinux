# Research: sources/base-system/systemd/test/integration-tests/TEST-24-CRYPTSETUP/meson.build

Source group: `group-008970-7633d3c69dac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-24-CRYPTSETUP/meson.build`

### Purpose
Defines one systemd integration test entry (added to `integration_tests`) for `TEST-24-CRYPTSETUP`, focused on boot-time LUKS handling and mounting encrypted `/var` from initrd-driven setup.

### Important symbols / configuration
- `integration_tests += [ integration_test_template + { ... } ]`  
  Extends a shared template with test-specific overrides.
- `'name' : fs.name(meson.current_source_dir())`  
  Test name is derived from the directory name (keeps naming in sync with filesystem layout).
- `'credentials'` adds:
  - `fstab.extra="/dev/mapper/test24_varcrypt /var ext4 defaults 0 1"`  
    Injects an extra fstab entry to mount decrypted mapper device as `/var`.
- `'cmdline'` kernel/initrd args:
  - `rd.systemd.wants=encrypted-var.service` forces a specific unit during initrd phase.
  - `rd.luks=1` enables initrd LUKS processing.
  - `luks.name=<UUID>=test24_varcrypt` maps LUKS UUID to mapper name.
  - `luks.key=<UUID>=/keyfile:LABEL=varcrypt_keydev` points key retrieval to `/keyfile` on labeled key device.
  - `luks.options=<UUID>=x-initrd.attach` indicates initrd attachment behavior for that LUKS device.
- `'qemu-args'`:
  - Adds extra raw drive `mkosi.output/keydev.raw` as virtio block with serial `keydev`.
- `'mkosi-args'`:
  - `--runtime-size=11G` increases runtime image size for this scenario.
- `'vm' : true`, `'firmware' : 'linux'`  
  Runs as VM test with Linux firmware mode.

### Dependencies
- Meson objects/vars: `integration_test_template`, `integration_tests`, `fs`, `meson`.
- Build artifact dependency: `mkosi.output/keydev.raw` must exist and be correctly prepared.
- Runtime stack dependency: initrd/systemd LUKS parsing, device discovery, and mapper creation.
- Filesystem assumption: decrypted device formatted as `ext4` to match fstab injection.

### Integration role
This file wires cryptsetup-specific runtime conditions into the generic systemd integration harness:
- mkosi produces/hosts artifacts,
- QEMU exposes key device,
- kernel cmdline directs initrd behavior,
- credentials augment fstab for mount verification.

It serves as a glue layer between test infrastructure and encrypted-volume boot flow.

### Risks / fragility
- Hardcoded UUID must match actual LUKS metadata in test assets.
- Label `varcrypt_keydev` must be present on the key device image.
- Path `mkosi.output/keydev.raw` and serial/device assumptions can break if artifact naming or QEMU device setup changes.
- `cache=unsafe` may trade correctness for speed in some host environments.
- Tight coupling to initrd cmdline semantics may fail if option parsing/behavior changes upstream.

### Study notes
- Compare with other `TEST-24-CRYPTSETUP` files to trace where UUID/keyfile image is created.
- Verify how `integration_test_template['credentials']` is consumed (likely injected into test image/unit environment).
- Cross-check interpretation of `x-initrd.attach` in systemd-cryptsetup generator/docs to understand expected unit ordering and lifetime.

