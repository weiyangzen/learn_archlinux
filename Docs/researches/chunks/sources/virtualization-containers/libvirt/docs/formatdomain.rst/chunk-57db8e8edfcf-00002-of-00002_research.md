## `sources/virtualization-containers/libvirt/docs/formatdomain.rst` (chunk `57db8e8edfcf-00002-of-00002`)

**Purpose**
- Documents libvirt domain XML for a large set of runtime devices and security features, mainly network interfaces and then input/graphics/video/chardev/audio/watchdog/memory/TPM/IOMMU/vsock/crypto/pstore/security/launch security.
- Serves as the behavioral contract between management tools and hypervisors (mostly QEMU/KVM, plus Xen/bhyve/VirtualBox/VMWare-specific parts), with heavy version-gating via `:since:` markers.

**Important symbols/configuration**
- Network interface modes/types: `network`, `bridge`, `user` (SLIRP/passt backend), `ethernet`, `direct` (macvtap), `hostdev`, `vdpa`, `vhostuser`, `mcast`, `server/client`, `udp`, `null`, `vds`.
- Network tuning/primitives: `<virtualport>`, `<backend>`, `<driver>`, `<vlan>`, `<port isolated='yes'>`, `<link state>`, `<mtu>`, `<coalesce>`, `<ip>`, `<route>`, `<filterref>`, `<teaming>`, `<portForward>`.
- Device classes covered: `<input>`, `<hub>`, `<graphics>`, `<video>`, `<serial>/<console>/<parallel>/<channel>`, `<sound>`, `<audio>`, `<watchdog>`, `<memballoon>`, `<rng>`, `<tpm>`, `<nvram>`, `<panic>`, `<shmem>`, `<memory>`, `<iommu>`, `<vsock>`, `<crypto>`, `<pstore>`.
- Security/attestation controls: `<seclabel>`, `<keywrap>`, `<launchSecurity type='sev'|'sev-snp'|'tdx'|'s390-pv'>`.

**Dependencies and external coupling**
- Strong coupling to hypervisor/kernel capabilities: QEMU version, KVM, VFIO, vhost-net, macvtap/SR-IOV, Open vSwitch, Midonet, vDPA, virtio failover, SELinux/AppArmor/DAC.
- Depends on host services/tools: `passt`, `swtpm`/`swtpm_setup`, D-Bus, audio stacks (ALSA/PulseAudio/PipeWire/JACK/OSS/CoreAudio), TPM devices (`/dev/tpm0`, `/dev/tpmrm0`), render nodes (`/dev/dri/*`).
- Uses cross-references to other XML docs (`formatnetwork`, `formatnwfilter`, virtio options, device addresses).

**Integration role in repo**
- Core reference spec for domain XML generation/validation in tooling and tests.
- Encodes migration-sensitive semantics (hostdev pools, teaming failover, shmem role, virtio-mem behavior) that orchestration layers must honor.
- `:since:` annotations are crucial for compatibility matrices and feature negotiation logic.

**Risks / gotchas**
- Many options are hypervisor/type-specific; mixing unsupported attributes silently fails or hard-fails at startup/hotplug.
- Defaults can change across versions (`vhostuser` defaults, model defaults, driver behavior), causing drift between expected and live XML.
- Security pitfalls: cleartext credentials in graphics/chardev XML, weak/no confinement (`seclabel type='none'`), passt log path/SELinux concerns, unsafe chardev listeners.
- Networking pitfalls: SLIRP `<ip>` semantics are subnet-based (not exact host IP), passt semantics differ; VLAN support is limited to specific interface types.
- Migration pitfalls: SR-IOV/VF addressing mismatch across hosts, failover pairing requirements, non-migratable `shmem` peer role, vhost-user compatibility with `virtio-mem dynamicMemslots`.

**Study notes**
- Build a feature matrix by `interface/device type × hypervisor × minimum version`.
- Treat this chunk as the “advanced devices and security” half of `formatdomain.rst`; pair with earlier chunks for full schema context.
- For implementation work, validate assumptions against `virsh domcapabilities` and live XML behavior, not just static examples.
