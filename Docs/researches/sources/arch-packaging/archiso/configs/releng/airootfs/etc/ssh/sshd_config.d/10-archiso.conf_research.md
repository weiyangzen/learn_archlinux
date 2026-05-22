# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/ssh/sshd_config.d/10-archiso.conf

## Purpose
This drop-in OpenSSH server configuration for ArchISO `releng` images explicitly enables password-based SSH authentication and allows direct root login.

## Important Symbols / Config
- `PasswordAuthentication yes`: enables password login in `sshd`.
- `PermitRootLogin yes`: allows root account SSH login.
- Comment indicates intent: "Allow root login using password authentication".

## Dependencies
- OpenSSH server (`sshd`) honoring `sshd_config.d/*.conf` include semantics.
- ArchISO build process that copies `airootfs/etc/ssh/sshd_config.d/` into the live environment.
- Effective behavior also depends on root account password state and any later/override SSH config files.

## Integration Role
- Located in ArchISO releng airootfs tree, so it affects runtime SSH policy of the generated live ISO environment.
- Functions as a targeted policy override in a drop-in file rather than editing base `sshd_config`.

## Risks
- High security exposure if reused outside ephemeral/live-install contexts: root + password SSH is broadly discouraged.
- Brute-force risk increases when network-accessible SSH is enabled with root login.
- If root password is weak/default/known, compromise risk is immediate.
- Potential policy conflict if other drop-ins or base config assume hardened defaults.

## Study Notes
- Validate ordering/precedence among files in `sshd_config.d` and base config for final effective values.
- Check companion ArchISO docs/scripts for rationale (installation convenience vs. security tradeoff).
- Confirm whether releng runtime also constrains SSH access via network/firewall/service defaults.
