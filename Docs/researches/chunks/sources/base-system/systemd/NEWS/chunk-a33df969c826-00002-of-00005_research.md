## Chunk Notes: `sources/base-system/systemd/NEWS` (chunk-a33df969c826-00002-of-00005)

### Purpose
This chunk is a release-history slice covering late v256 context and major changes in v255→v249. It documents migration-impacting behavior changes, new unit/tool options, API additions, security/TPM evolution, and deprecation/removal timelines.

### Important symbols and configuration surfaced
- Service-manager/runtime changes: `systemd-executor`, PIDFD-based tracking, `SurviveFinalKillSignal=`, `CoredumpReceive=`, `SetLoginEnvironment=`, `PollLimitBurst=`/`PollLimitInterval=`, `DelegateSubgroup=`, `ImportCredentials=`, `RestartSteps=`, `RestartMode=`, `RootEphemeral=`, `MemoryKSM=`, `MemoryPressureWatch=`.
- Boot/UKI/TPM path: `ukify`, `systemd-stub`, `systemd-pcrextend` (rename from `systemd-pcrphase`), `systemd-pcrlock`, `systemd-measure`, kernel-install verbs (`inspect`, `list`, `add-all`) and options (`--entry-token=`, `--image-policy=`, `--json=`).
- Credential plumbing: `LoadCredentialEncrypted=`, `SetCredentialEncrypted=`, `systemd.set_credential_binary=`, `/run/credentials/@initrd/`, `systemd-creds --allow-null`.
- Network/udev controls: `ID_NET_MANAGED_BY`, `ID_NET_AUTO_LINK_LOCAL_ONLY`, new naming schemes (`v253`, `v254`, `v255`), many `.network` additions (e.g. `NFTSet=`, `IPv4ReversePathFilter=`, `HopLimit=`, `MulticastIGMPVersion=`).
- New/expanded tools/interfaces: `varlinkctl`, `systemd-vmspawn`, `systemd-storagetm` (experimental), `systemd-bsod` (experimental), JSON outputs across tools (`-j/--json=`), `systemctl soft-reboot`, `systemctl sleep`, `systemctl whoami`, `systemctl list-paths`.

### Dependencies and external coupling
- Libraries moved to optional `dlopen()` loading in places (`liblz4`, `libzstd`, `liblzma`, `libkmod`, `libgcrypt`, `libiptc`, `libp11kit`), plus ELF metadata note for optional deps (`ELF_DLOPEN_METADATA.md`).
- Build/runtime requirements changed over time, including `Meson >= 0.60` in this range.
- Explicit packaging/runtime caveat: missing `libkmod` can break boot paths; note mentions dracut compatibility risk (`<=101`).

### Integration role in the systemd stack
- This chunk is a compatibility contract between systemd releases and distro/system integrations.
- It ties together manager semantics, boot-chain trust (Secure Boot + PCR policy), disk-image workflows (DDI/repart/dissect), and user/session/network behavior.
- For Arch-style rolling upgrades, these notes directly inform required rebuild/reexec/reconfiguration steps and policy migrations.

### Risks and migration hazards
- Hard compatibility/removal trajectory: split-/usr and unmerged-/usr removed; SysV scripts deprecated for removal; cgroup v1 removal announced repeatedly.
- Security/boot policy pitfalls: `systemd-pcrlock` policy format changes invalidate old NV indices; must remove/recreate policies.
- Runtime update hazard: with `systemd-executor` architecture, managers should be reexec’d after relevant binary/library updates.
- Network behavior shifts can cause surprises: naming scheme changes, `prefixstable` behavior changes (SSID impact), mDNS/defaults and generator precedence changes.
- Experimental components (`vmspawn`, `pcrlock` in this period, `storagetm`, `bsod`, some varlink surfaces) may change interface stability.

### Study notes
- Treat this file as upgrade playbook input, not just changelog prose.
- Build a per-release checklist from this chunk for: boot/TPM policy, network naming/config defaults, credential transport, and service-unit semantic shifts.
- Cross-reference referenced docs in-text (`systemd.io/*`, advisory links) before applying older guidance verbatim.
