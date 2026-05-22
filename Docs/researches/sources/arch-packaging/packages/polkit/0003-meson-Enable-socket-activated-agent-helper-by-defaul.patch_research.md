# Research: sources/arch-packaging/packages/polkit/0003-meson-Enable-socket-activated-agent-helper-by-defaul.patch

## Purpose
Makes socket activation for `polkit-agent-helper` enabled by default and removes post-install setuid ownership logic.

## Important symbols/config
- `data/meson.build`: installs symlink in `sockets.target.wants` pointing to `polkit-agent-helper.socket`.
- `data/polkit-agent-helper.socket`: removes `[Install] WantedBy=sockets.target` section; enablement now handled by installed symlink.
- `meson_post_install.py`: deletes code that attempted to `chown root` and `chmod 04755` on `polkit-agent-helper-1`.

## Dependencies
Depends on systemd unit installation paths and Arch package lifecycle behavior (`polkit.install` includes transition handling).

## Integration role
Aligns helper activation with packaged unit deployment and reduces mutable post-install permission handling.

## Risks
- Service activation semantics change could impact edge cases in non-systemd or custom unit setups.
- Removing setuid adjustment relies on other mechanisms/package state to preserve required auth behavior.

## Study notes
Upgrade transition is partially handled in `polkit.install` (disabling socket for specific prior releases).
