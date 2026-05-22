# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/systemd-networkd-wait-online.service.d/wait-for-only-one-interface.conf

## Purpose
This file is a `systemd` drop-in override for `systemd-networkd-wait-online.service` in the Archiso `releng` profile. It changes wait-online behavior so boot does not block on all network interfaces becoming "online".

## Important Symbols / Config
- Section: `[Service]`
- `ExecStart=` (empty assignment): clears the upstream service command line.
- `ExecStart=/usr/lib/systemd/systemd-networkd-wait-online --any`: replaces upstream behavior so the unit succeeds when any single interface is online.

## Dependencies
- Runtime binary: `/usr/lib/systemd/systemd-networkd-wait-online`
- Unit being overridden: `systemd-networkd-wait-online.service`
- Boot target impact: `network-online.target`
- Effective only when `systemd-networkd` stack is used in the image.

## Integration Role
- Lives in `.../systemd-networkd-wait-online.service.d/`, so systemd treats it as a drop-in merged with vendor unit config.
- In Archiso releng, this reduces startup latency for environments with multiple interfaces (e.g., wired + wireless + virtual NICs), where waiting for every interface is unnecessary.

## Risks / Caveats
- `--any` can report "online" before the preferred interface is ready, which may expose timing issues for services that implicitly expect a specific link.
- If no interface gets carrier/connectivity, wait behavior can still delay/fail according to service timeout rules.
- Assumes binary path compatibility with systemd packaging inside the image.

## Study Notes
- This is a minimal, targeted reliability/boot-speed tweak implemented using canonical systemd drop-in semantics (`ExecStart=` reset + replacement).
- Comments in-file document rationale and tie the choice to Arch Wiki guidance, improving maintainability for packagers.
