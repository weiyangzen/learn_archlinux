# Research: sources/virtualization-containers/qemu/tests/lcitool/targets/opensuse-leap-15.yml

Source group: `group-036863-be2e55bb8e95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/lcitool/targets/opensuse-leap-15.yml`

### Purpose
Defines target-specific interpreter/tool paths for the `opensuse-leap-15` lcitool test target, ensuring tooling resolves Python and pip binaries deterministically.

### Important Symbols / Configuration
- `paths.pip3: /usr/bin/pip3.11`
  - Pins pip invocation to Python 3.11’s pip executable.
- `paths.python: /usr/bin/python3.11`
  - Pins Python runtime to 3.11 explicitly.

### Dependencies
- Host/container image must actually provide:
  - `/usr/bin/python3.11`
  - `/usr/bin/pip3.11`
- Any upstream lcitool/QEMU test logic that reads `paths.*` keys.

### Integration Role
This YAML is part of target metadata used by lcitool-related test setup in QEMU’s CI/testing flow. It contributes environment normalization so package/setup steps use the expected Python version on this distro target.

### Risks
- Hardcoded minor-version paths can break when distro packages rename/remove binaries.
- Mismatch risk if OpenSUSE Leap 15 image defaults to another Python version.
- If only unversioned symlinks exist (`python3`, `pip3`), this config will fail unless compatibility links are installed.

### Study Notes
- Compare with neighboring target files to see whether versioned or generic paths are standard.
- Check where `paths` is consumed in lcitool to confirm fallback behavior (if any) when binaries are missing.
- Validate against actual OpenSUSE Leap 15 CI image contents before assuming portability.

