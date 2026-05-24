# Research: sources/virtualization-containers/libvirt/tests/chxml2xmlout/basic.xml

Source group: `group-029689-24cadef51f0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/chxml2xmlout/basic.xml`

### Purpose
Canonical libvirt domain XML test fixture for a minimal **Cloud Hypervisor** VM definition (`type='kvm'`).  
Given its path (`tests/chxml2xmlout`), it appears to represent expected/normalized XML output used by conversion/round-trip tests.

### Important symbols and configuration
- Root domain:
  - `<domain type='kvm'>`
  - `<name>cloudhypervisor</name>`
  - fixed `<uuid>`
- Compute/memory:
  - `<memory unit='KiB'>2097152</memory>` and matching `<currentMemory>` (2 GiB)
  - `<vcpu placement='static'>2</vcpu>`
- Boot/firmware:
  - `<os><type arch='x86_64'>hvm</type>`
  - `<kernel>/path/to/hypervisor-fw</kernel>` (firmware/kernel path placeholder)
  - `<boot dev='hd'/>`
- Lifecycle policy:
  - `on_poweroff=destroy`, `on_reboot=restart`, `on_crash=destroy`
- Devices:
  - emulator binary: `/usr/local/bin/cloud-hypervisor`
  - virtio block disk from file `/path/to/disk.raw` as `vda`
  - ethernet interface with fixed MAC and virtio model
  - PTY-backed serial console (`serial` port `0`)
- Time:
  - `<clock offset='utc'/>`

### Dependencies
- Libvirt domain XML schema and parser/formatter behavior.
- Host binaries/paths implied by placeholders:
  - Cloud Hypervisor executable
  - firmware/kernel image
  - raw disk image
- KVM-capable x86_64 virtualization environment (implied by `type='kvm'`, `arch='x86_64'`).

### Integration role
- Serves as a baseline “basic” VM spec for test coverage of Cloud Hypervisor XML handling.
- Validates that key fields (CPU/memory, boot, lifecycle actions, virtio devices, console) survive translation in expected form.

### Risks / edge considerations
- Hardcoded absolute paths are placeholders; invalid at runtime unless substituted.
- Fixed UUID/MAC can collide if reused outside isolated tests.
- Minimal network interface (`type='ethernet'`) omits source/backend details; acceptable for parser tests, insufficient for real deployment.
- No explicit security, NUMA, CPU model, or advanced device options; test scope is intentionally narrow.

### Study notes
- This fixture is a good “minimum viable” Cloud Hypervisor domain template.
- If comparing with other fixtures, track which fields are mandatory vs optional in `chxml2xmlout` normalization.
- Useful anchor for understanding how libvirt represents Cloud Hypervisor-specific launcher path while keeping generic domain/device schema.

