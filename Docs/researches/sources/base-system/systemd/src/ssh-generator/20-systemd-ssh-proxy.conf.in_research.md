# Research: sources/base-system/systemd/src/ssh-generator/20-systemd-ssh-proxy.conf.in

Source group: `group-008833-cef2e26004ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `20-systemd-ssh-proxy.conf.in`
- **Purpose**: OpenSSH client drop-in template that routes special host syntaxes (`.host`, `unix/*`, `vsock/*`, `vsock-mux/*`, `machine/*`) through `systemd-ssh-proxy` instead of normal DNS/TCP resolution.
- **Important symbols/config**:
  - `ProxyCommand {{LIBEXECDIR}}/systemd-ssh-proxy ...`
  - `ProxyUseFdpass yes` (expects proxy to pass connected FD back to ssh)
  - `CheckHostIP no`, plus `StrictHostKeyChecking no` and `UserKnownHostsFile /dev/null` for ephemeral targets.
- **Dependencies**: OpenSSH `ssh_config` semantics; runtime presence of `systemd-ssh-proxy` in libexec dir.
- **Integration role**: Client-side bridge enabling local/VM/container/machined address spaces to be reachable via familiar `ssh` invocations.
- **Risks**: Host-key verification is intentionally disabled for these patterns, increasing MITM/trust-scope risk if patterns are used outside local trusted contexts.
- **Study notes**: `.host` is a convenience alias for local unix socket access; wildcard host patterns are the core UX entrypoint to proxy transports.

### `meson.build`
- **Purpose**: Builds three binaries (`systemd-ssh-generator`, `systemd-ssh-proxy`, `systemd-ssh-issue`) and conditionally installs ssh client config drop-in/symlink.
- **Important symbols/config**:
  - `ENABLE_SSH_PROXY_CONFIG` gates drop-in generation/install.
  - `LINK_SSH_PROXY_DROPIN` controls creating symlink into `sshconfdir`.
  - Meson version split: `install_symlink()` for `>=1.3.0`, fallback install script otherwise.
- **Dependencies**: Meson templates (`generator_template`, `libexec_template`), `jinja2_cmdline`, install path variables (`sshconfdir`, `libexecdir`, `sysconfdir`).
- **Integration role**: Connects source components into build/install graph and ensures ssh(1) auto-discovers proxy config.
- **Risks**: Path-policy complexity (`/usr` vs non-`/usr`, sysconf linking) can cause missing or duplicated drop-ins across distro packaging setups.
- **Study notes**: `systemd-ssh-issue` reuses objects from `systemd-ssh-generator`, indicating shared helper code linkage expectations.

### `ssh-generator.c`
- **Purpose**: systemd generator creating socket-activated sshd units for multiple transports:
  1. VM VSOCK `vsock::22`
  2. Container export unix socket `/run/host/unix-export/ssh`
  3. Local unix socket `/run/ssh-unix-local/socket`
  4. Extra sockets from kernel cmdline `systemd.ssh_listen=`
  5. Extra sockets from credential `ssh.listen`
- **Important symbols/config**:
  - Global args: `arg_auto` (default true), `arg_listen_extra`.
  - Cmdline keys: `systemd.ssh_auto`, `systemd.ssh_listen`.
  - Credential parser: `read_credential_with_decryption("ssh.listen")`.
  - Unit generation: `make_sshd_template_unit()`, `write_socket_unit()`.
  - Generator entry: `DEFINE_MAIN_GENERATOR_FUNCTION(run)`.
- **Dependencies**: systemd generator APIs, virtualization/container detection, socket parsing/printing, unit lookup (`sshd@.service`), credentials framework.
- **Integration role**: Produces generated unit files/symlinks under generator output so `sockets.target` pulls in SSH access points without network dependency.
- **Risks**:
  - Security posture relies on ephemeral authorized key credential import; misprovisioned credentials could block access.
  - Auto-generated sockets may broaden attack surface (especially extra listen addresses).
  - Behavior differs by environment detection (VM/container/host), which may be subtle in nested virtualization cases.
- **Study notes**: `RET_GATHER` means partial failures accumulate; generator can still create some sockets if others fail.

### `ssh-issue.c`
- **Purpose**: CLI utility to create/remove issue banner file (default `/run/issue.d/50-ssh-vsock.issue`) advertising VM VSOCK SSH command.
- **Important symbols/config**:
  - Verbs: `make-vsock`, `rm-vsock`.
  - Option: `--issue-path PATH` (or `-`/empty -> stdout mode).
  - Compat options `--make-vsock/--rm-vsock` still accepted with warning.
- **Dependencies**: virtualization/VSOCK helpers (`acquire_cid()`), tmpfile+atomic link helpers, option/verb parsing framework.
- **Integration role**: Hooked from generated VSOCK socket unit via `ExecStartPost`/`ExecStopPre` to keep operator-facing connection hints in issue.d.
- **Risks**: If issue path handling fails (permissions/fs state), informational file may be stale or absent; not transport-critical but affects discoverability.
- **Study notes**: Writes atomically with tmpfile+replace and chmods 0644, reducing torn writes.

### `ssh-proxy.c`
- **Purpose**: ProxyCommand backend that parses synthetic host specifiers and returns a connected socket FD to ssh via fd-passing.
- **Important symbols/config**:
  - Host routing prefixes: `vsock`, `unix`, `vsock-mux`, `machine` (`/` or `%` separator accepted).
  - Core handlers: `process_vsock_string`, `process_unix`, `process_vsock_mux`, `process_machine`.
  - `skip_ok_port_res()` handles optional VSOCK mux `OK <port>\n` response with timeout `HEADER_READ_TIMEOUT_USEC`.
  - Varlink lookup: `io.systemd.Machine.List` (user scope fallback to system scope).
- **Dependencies**: AF_UNIX/AF_VSOCK sockets, fd passing (`send_one_fd_iov`), varlink+JSON dispatch, runtime directory resolution for machined/nspawn paths.
- **Integration role**: Runtime transport resolver used by OpenSSH config drop-in; converts pseudo-hostnames into real connected endpoints.
- **Risks**:
  - Complex buffer/peek logic in `skip_ok_port_res()` is fragile and kernel-behavior-sensitive (code comments note known limitations/bugs).
  - Trust on machined metadata and local runtime sockets; wrong class/service assumptions reject unsupported machine types.
  - Strict argument expectation (`argc==3`) can fail hard for unexpected ProxyCommand invocation shape.
- **Study notes**: Supports both containers (unix-export socket path under `systemd/nspawn`) and VMs (CID-based vsock), making it the central multiprotocol bridge.

### `ssh-util.c`
- **Purpose**: Shared VSOCK capability helpers with graceful degradation.
- **Important symbols/config**:
  - `vsock_open_or_warn(int *ret)`: probes AF_VSOCK socket support.
  - `vsock_get_local_cid_or_warn(unsigned *ret)`: obtains local CID, treating device-absent conditions as non-fatal.
- **Dependencies**: socket syscall, systemd errno helpers/macros, `vsock_get_local_cid()` from socket utilities.
- **Integration role**: Common gatekeeping used by generator/issue/proxy paths to avoid hard-failing on systems without usable VSOCK.
- **Risks**: Returns success-state as tri-value style (`>0` supported, `0` unavailable, `<0` error); callers must handle correctly.
- **Study notes**: Distinguishes “feature unavailable” from “actual failure,” matching optional-feature behavior throughout this module.

### `ssh-util.h`
- **Purpose**: Public interface for shared VSOCK helper wrappers.
- **Important symbols/config**:
  - `int vsock_open_or_warn(int *ret);`
  - `int vsock_get_local_cid_or_warn(unsigned *ret);`
- **Dependencies**: Included by generator/proxy/issue components.
- **Integration role**: Minimal contract enforcing reuse of consistent VSOCK probing/error semantics across binaries.
- **Risks**: Tiny surface, but any signature/semantic change affects all three executables.
- **Study notes**: Keep semantics documented externally since header itself is intentionally minimal.

