# Research: sources/virtualization-containers/qemu/contrib/systemd/qemu-guest-agent.service

Source group: `group-036145-ba4c7483370d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/contrib/systemd/qemu-guest-agent.service`
- **Purpose**: Runs QEMU Guest Agent inside a guest, tied to the virtio-serial guest-agent device.
- **Important symbols/configuration**:
  - `BindTo=dev-virtio\x2dports-org.qemu.guest_agent.0.device`
  - `After=...device`
  - `ExecStart=-/usr/bin/qemu-ga` (`-` means non-zero exit at start is tolerated by systemd)
  - `Restart=always`, `RestartSec=0`
- **Dependencies**: Explicitly depends on the `org.qemu.guest_agent.0` virtio port device unit.
- **Integration role**: Couples service lifecycle to device presence; when the device appears, agent can run; if device goes away, bind relationship affects service lifecycle.
- **Risks**:
  - `RestartSec=0` can cause rapid restart loops.
  - Empty `[Install]` means no explicit enable target from this file alone.
- **Study notes**: Check how this is enabled/started in packaging; verify expected behavior when virtio port is missing/unplugged.

### `sources/virtualization-containers/qemu/contrib/systemd/qemu-pr-helper.service`
- **Purpose**: Starts QEMU persistent reservation helper daemon.
- **Important symbols/configuration**:
  - `WorkingDirectory=/tmp`
  - `Type=simple`
  - `ExecStart=/usr/bin/qemu-pr-helper`
  - Hardening: `PrivateTmp=yes`, `ProtectSystem=strict`, `ReadWritePaths=/var/run`, `RestrictAddressFamilies=AF_UNIX`
  - `Restart=always`, `RestartSec=0`
- **Dependencies**: No explicit `Requires/After`; designed as standalone service definition.
- **Integration role**: Provides local helper daemon with UNIX-socket-only communication and restricted filesystem write scope.
- **Risks**:
  - Tight `ProtectSystem=strict` + limited `ReadWritePaths` can break runtime if daemon needs additional writable paths.
  - `RestartSec=0` can spin aggressively on persistent failure.
  - Empty `[Install]` means direct enabling path is unspecified.
- **Study notes**: Cross-check with matching `.socket` unit for intended activation path and ownership/permissions expectations on `/run`.

### `sources/virtualization-containers/qemu/contrib/systemd/qemu-pr-helper.socket`
- **Purpose**: Exposes socket endpoint for QEMU persistent reservation helper.
- **Important symbols/configuration**:
  - `ListenStream=/run/qemu-pr-helper.sock`
  - `SocketMode=0600`
  - `[Install] WantedBy=multi-user.target`
- **Dependencies**: Socket unit can be enabled at multi-user boot.
- **Integration role**: Likely socket-activation entrypoint for `qemu-pr-helper.service` (name-matched service convention).
- **Risks**:
  - `0600` restricts access to owner only; misaligned ownership can block clients.
- **Study notes**: Confirm runtime owner/group of the socket and whether consumers run under matching identity.

### `sources/virtualization-containers/qemu/contrib/systemd/qemu-vmsr-helper.service`
- **Purpose**: Runs QEMU virtual RAPL MSR helper daemon.
- **Important symbols/configuration**:
  - `WorkingDirectory=/tmp`
  - `Type=simple`
  - `ExecStart=/usr/bin/qemu-vmsr-helper`
  - Hardening: `PrivateTmp=yes`, `ProtectSystem=strict`, `ReadWritePaths=/var/run`, `RestrictAddressFamilies=AF_UNIX`
  - `Restart=always`, `RestartSec=0`
- **Dependencies**: No explicit ordering/requirement directives in file.
- **Integration role**: Background helper process with local-only IPC and constrained system access.
- **Risks**:
  - Restart storm risk due to `RestartSec=0`.
  - Hardening constraints may be too strict if helper needs broader FS/network resources.
  - Empty `[Install]` suggests not directly enabled by target.
- **Study notes**: Validate whether this service is intended to be socket-activated via the paired `.socket` unit.

### `sources/virtualization-containers/qemu/contrib/systemd/qemu-vmsr-helper.socket`
- **Purpose**: Defines UNIX socket endpoint for QEMU virtual RAPL MSR helper.
- **Important symbols/configuration**:
  - `ListenStream=/run/qemu-vmsr-helper.sock`
  - `SocketMode=0600`
  - `[Install] WantedBy=multi-user.target`
- **Dependencies**: Boot-time enablement through `multi-user.target`.
- **Integration role**: Provides activation/access point for helper service via local socket.
- **Risks**:
  - Permission model (`0600`) can deny legitimate clients if ownership is not aligned.
- **Study notes**: Inspect whether service/socket user context is explicitly set elsewhere; defaults may matter for interoperability.

