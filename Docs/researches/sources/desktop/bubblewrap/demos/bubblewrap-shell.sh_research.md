# Research: sources/desktop/bubblewrap/demos/bubblewrap-shell.sh

Source group: `group-009642-217e1c5f0f4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/bubblewrap/demos/bubblewrap-shell.sh`

- **Purpose**
  - Minimal Bubblewrap demo that launches `/bin/sh` in an isolated mount/user/process namespace while reusing host `/usr`.
  - Demonstrates partial host sharing: keeps network, but isolates writable state (`/tmp`, `/var`, runtime dir, passwd/group stubs).

- **Important symbols/configuration**
  - `set -euo pipefail`: strict bash error handling.
  - `bwrap` flags:
    - `--ro-bind /usr /usr` plus `/bin`, `/sbin`, `/lib*` symlinks to make host binaries runnable.
    - `--unshare-all` with `--share-net`: isolate almost everything except networking.
    - `--die-with-parent`: child sandbox exits with parent.
    - `--file 11 /etc/passwd` and `--file 12 /etc/group`: inject synthetic identity DB files from process substitution.
  - Identity inputs:
    - `getent passwd $UID 65534`
    - `getent group $(id -g) 65534`

- **Dependencies**
  - Runtime tools: `bwrap`, `getent`, `id`, `/bin/sh`.
  - Host files: `/usr`, `/etc/resolv.conf`.

- **Integration role**
  - Standalone educational script showing a baseline sandbox pattern that other wrappers can extend (e.g., disable net by removing `--share-net`).

- **Risks**
  - `--share-net` intentionally keeps full host network access.
  - Rebinding host `/usr` means kernel attack surface still includes host binaries/libraries.
  - Minimal `/etc/passwd`/`group` may break software expecting richer NSS/user metadata.

- **Study notes**
  - Good reference for Bubblewrap FD-based file injection and namespace composition.
  - Compare with `flatpak-run.sh` for a more app-like runtime contract.

---

## `sources/desktop/bubblewrap/demos/flatpak-run.sh`

- **Purpose**
  - Demonstrates manually launching a Flatpak-style app sandbox (GNOME Weather) with Bubblewrap, runtime/app binds, metadata, env, and seccomp.

- **Important symbols/configuration**
  - Pre-creates app state dirs under `~/.var/app/org.gnome.Weather/{cache,config,data}`.
  - Core binds:
    - Runtime to `/usr`, app to `/app`.
    - Many `/sys/*` read-only binds and `/dev/dri` device bind for graphics.
    - X11 socket remap `X0 -> X99` and `DISPLAY=:99`.
  - Flatpak-like metadata:
    - `--file 10 /run/user/<uid>/flatpak-info` with here-doc `[Application]` block.
  - User/group injection:
    - `--bind-data 11 /usr/etc/passwd`, `--bind-data 12 /usr/etc/group`.
  - Security:
    - `--unshare-pid`
    - `--seccomp 13` loading `flatpak.bpf`.
  - Environment emulates Flatpak expectations (`XDG_*`, `GI_TYPELIB_PATH`, `GST_PLUGIN_PATH`, `LD_LIBRARY_PATH`, etc.).

- **Dependencies**
  - `bwrap`, `getent`, `id`, Flatpak-installed runtime/app content in `~/.local/share/flatpak/...`.
  - Host display and dconf sockets/files.
  - `flatpak.bpf` seccomp program.

- **Integration role**
  - Higher-fidelity demo of how Flatpak runtime semantics can be reproduced directly with Bubblewrap.

- **Risks**
  - Hardcoded architecture/channel paths (`x86_64/master/active`) are brittle across installs/updates.
  - Broad host exposure via `/sys/*`, `--dev-bind /dev/dri`, and X11 socket binding.
  - No strict shell options (`set -euo pipefail` absent), so silent partial failures are easier.
  - Assumes display `X0` and rewrites to `:99`; not portable across sessions/Wayland setups.

- **Study notes**
  - Useful for learning required env/contracts for desktop app sandboxes.
  - Cross-check with actual `flatpak run` traces to see what can be reduced safely.

---

## `sources/desktop/bubblewrap/demos/flatpak.bpf`

- **Purpose**
  - Binary seccomp filter blob consumed by `bwrap --seccomp 13` in `flatpak-run.sh`.

- **Important symbols/configuration**
  - Opaque compiled BPF bytecode (not human-readable source in this file).
  - Passed as FD-backed data stream (descriptor `13`).

- **Dependencies**
  - Loaded by Bubblewrap at launch time.
  - Semantics depend on kernel seccomp support and BPF verifier behavior.

- **Integration role**
  - Enforces syscall-level restrictions in the Flatpak demo sandbox.

- **Risks**
  - Not auditable in current form without disassembly/source mapping.
  - Policy drift risk: if runtime/app needs new syscalls, failures may appear as hard-to-diagnose crashes.

- **Study notes**
  - For review, extract/disassemble with seccomp/BPF tooling (e.g., seccomp-tools/bpftool) and map allow/deny decisions.
  - Keep a textual policy source alongside compiled blob to improve maintainability.

---

## `sources/desktop/bubblewrap/demos/userns-block-fd.py`

- **Purpose**
  - Demonstrates coordinating user namespace setup with Bubblewrap’s `--userns-block-fd` and `--info-fd`, then applying UID/GID mappings from parent.

- **Important symbols/configuration**
  - Pipes:
    - `pipe_info`: child writes JSON info (`--info-fd`), parent reads child pid.
    - `userns_block`: child blocks until parent finishes `newuidmap/newgidmap`.
  - Parent flow:
    - wait on `select`, parse JSON, call:
      - `newuidmap <child> 0 <host_uid> 1`
      - `newgidmap <child> 0 <host_gid> 1`
    - unblocks child with one byte write.
  - Child `bwrap` args:
    - `--unshare-all --unshare-user`
    - `--userns-block-fd <fd>`
    - `--bind / /`
    - command prints `/proc/self/uid_map`.
  - Subtle exec detail:
    - `os.execlp(*args)` requires `file, arg0, ...`; the duplicated `"bwrap"` is intentional (`file` + `argv[0]`).

- **Dependencies**
  - Python 3 stdlib: `os`, `select`, `subprocess`, `json`.
  - External tools: `bwrap`, `newuidmap`, `newgidmap`, `cat`.
  - Requires suitable userns/subuid/subgid configuration on host.

- **Integration role**
  - Educational helper showing parent/child handshake required for delegated user namespace mapping.

- **Risks**
  - No return-code checks on `newuidmap/newgidmap`; child may unblock even after mapping failure.
  - Potential indefinite block if JSON/info path fails before parent write.
  - Privilege/config sensitive; behavior varies by distro kernel/userns policy.

- **Study notes**
  - Good pattern for sandbox launchers that need explicit ID map control.
  - Strengthen by validating subprocess exit codes and adding timeouts/error paths.

