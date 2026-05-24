# Research: sources/virtualization-containers/libvirt/tools/ssh-proxy/30-libvirt-ssh-proxy.conf.in

Source group: `group-032293-3b779b0db9a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tools/ssh-proxy/30-libvirt-ssh-proxy.conf.in`
- **Purpose**: OpenSSH client snippet that routes `qemu`-style hostnames through `libvirt-ssh-proxy`.
- **Important config**
  - `Host qemu/* qemu:system/* qemu:session/*`: matches the hostname formats parsed by the C tool.
  - `ProxyCommand @libexecdir@/libvirt-ssh-proxy %h %p`: passes SSH host/port to proxy binary.
  - `ProxyUseFdpass yes`: expects proxy to pass a connected FD over stdout.
  - `CheckHostIP no`: disables host-IP consistency checking for these targets.
- **Integration role**: This is the SSH-side entrypoint; it wires OpenSSH behavior to the libvirt/vsock proxy executable.
- **Risks**
  - Behavior depends on OpenSSH FD-passing support and correct install path substitution (`@libexecdir@`).
  - Broad host pattern can intercept any matching `qemu/...` host aliases in user workflows.
- **Study notes**: Validate this file’s install destination (`sshconfdir`) and load order against other SSH config fragments.

---

### `sources/virtualization-containers/libvirt/tools/ssh-proxy/meson.build`
- **Purpose**: Build/install logic for the ssh proxy feature.
- **Important symbols/config**
  - Guard: `if conf.has('WITH_SSH_PROXY')`.
  - Builds `libvirt-ssh-proxy` from `ssh-proxy.c`.
  - Links with `libvirt_lib`; uses `src_dep`.
  - Installs binary to `libexecdir` with `install_rpath: libvirt_rpath`.
  - Generates config from `30-libvirt-ssh-proxy.conf.in` via `configure_file(...)` and installs to `sshconfdir`.
- **Dependencies**: Meson config state (`conf`, `tools_conf`) plus libvirt build artifacts.
- **Integration role**: Couples runtime binary + SSH config deployment so feature is usable immediately after install.
- **Risks**
  - Feature can disappear silently if `WITH_SSH_PROXY` is unset.
  - Wrong `sshconfdir`/`libexecdir` values break runtime discovery.
- **Study notes**: Track where `WITH_SSH_PROXY`, `tools_conf`, and `sshconfdir` are defined in top-level build config.

---

### `sources/virtualization-containers/libvirt/tools/ssh-proxy/ssh-proxy.c`
- **Purpose**: Resolve a QEMU domain to VSOCK CID, connect to `cid:port`, and pass the connected socket FD to SSH.
- **Key flow**
  - `parseArgs`: accepts `qemu/$dom`, `qemu:system/$dom`, `qemu:session/$dom`; parses port.
  - `lookupDomainAndFetchCID`: opens libvirt read-only connection, finds domain by name/UUID/ID, requires active domain.
  - `extractCID`: parses domain XML and reads `/domain/devices/vsock/cid/@address`.
  - `findDomain`: fallback search order `qemu:///system` then `qemu:///session` (session skipped for EUID 0).
  - `processVsock`: creates `AF_VSOCK` socket, connects, then `virSocketSendFD(STDOUT_FILENO, fd)`.
- **Important symbols/config**
  - `HOSTNAME_PREFIX`, `QEMU_SYSTEM_URI`, `QEMU_SESSION_URI`.
  - `VSOCK_CID_XPATH`.
  - `ProxyUseFdpass` contract is implemented by `virSocketSendFD`.
- **Dependencies**
  - Linux VSOCK API (`<linux/vm_sockets.h>`, `AF_VSOCK`).
  - libvirt client APIs and internal utility layers (`virConnect*`, `virDomain*`, `virXML*`, `virStrToLong_*`, gettext/init).
  - GLib-style cleanup helpers (`g_autoptr`, `g_autofree`, `g_strerror`).
- **Integration role**: Runtime bridge between SSH’s proxy protocol and guest VSOCK endpoints discovered through libvirt metadata.
- **Risks**
  - Linux-specific; unavailable where `AF_VSOCK`/kernel support is missing.
  - Requires active domain with configured `<vsock><cid address=...>`.
  - `qemu/$dom` implicit search order may pick unexpected domain when names overlap.
  - `processVsock` ignores lookup return codes and relies on `cid == -1` sentinel (`unsigned long long` max value), which works but is subtle/readability-risky.
  - Error handler suppresses default libvirt error reporting (`dummyErrorHandler`), reducing diagnostics.
- **Study notes**
  - End-to-end contract is: SSH config host pattern → proxy argv `%h %p` → libvirt domain lookup → VSOCK connect → FD pass.
  - For troubleshooting, focus on domain activity state, domain XML vsock CID, and OpenSSH FD-passing path.

