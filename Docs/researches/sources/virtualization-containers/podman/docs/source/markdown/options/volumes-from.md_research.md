# Research: sources/virtualization-containers/podman/docs/source/markdown/options/volumes-from.md

Source group: `group-034627-41a3154ae2c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/docs/source/markdown/options/volume.md`

- **Purpose**
  - Canonical docs fragment for `--volume` / `-v` (and Quadlet `Volume=`) covering bind mounts, named volumes, anonymous volumes, and mount options across container/pod creation and unit-generation contexts.
- **Important symbols/configuration**
  - Syntax: `[[SOURCE-VOLUME|HOST-DIR:]CONTAINER-DIR[:OPTIONS]]` (Quadlet and CLI forms differ via templating).
  - Option set is broad: `rw/ro`, `z/Z`, `O`, `U`, `copy/nocopy`, `dev/nodev`, `exec/noexec`, `suid/nosuid`, `bind/rbind`, propagation flags (`shared/slave/private/unbindable` with optional `r`), `idmap[=...]`, `nocreate`.
  - Key behavioral rules:
    - Relative host paths resolve from Podman invocation directory.
    - Non `.`/`/` sources are treated as named volumes (auto-created unless `nocreate`).
    - `CONTAINER-DIR` must be absolute.
  - Quadlet special case: `*.volume` source maps to `systemd-$name` volume with dependency on `$name-volume.service`.
- **Dependencies**
  - SELinux labeling behavior (`z/Z`, `label=disable`, `chcon` guidance).
  - Overlay filesystem semantics for `:O`.
  - Mount propagation and Linux mount tooling (`findmnt`, `/proc/self/mountinfo`, `mount`).
  - User namespace/idmapped mount behavior.
- **Integration role**
  - Shared option fragment reused by multiple docs targets (`create`, `run`, `pod create/clone`, unit manpages); edits must stay valid for both containers and pods and for Quadlet templating branches.
- **Risks / gotchas**
  - Expensive recursive relabel/chown (`:z/:Z/:U`) on large inode trees.
  - Host mutation risk (`:U` changes ownership on host; SELinux relabeling can break host services).
  - `:O` conflicts with other options and can fail if source is modified concurrently.
  - Propagation flags only apply to bind mounts and require compatible source mount propagation.
  - Remote client note: mounts occur on remote server, not necessarily local machine.
- **Study notes**
  - This file encodes most storage/security/runtime tradeoffs for Podman volume usage.
  - Templating tokens (`<<...>>`) indicate this text is rendered into multiple command/manpage variants and must remain wording-compatible across them.

---

### `sources/virtualization-containers/podman/docs/source/markdown/options/volumes-from.md`

- **Purpose**
  - Documents `--volumes-from=CONTAINER[:OPTIONS]` for reusing mounts from existing containers.
- **Important symbols/configuration**
  - Options are intentionally narrow: `rw|ro` and `z`.
  - Source container can be name or ID and does not need to be running.
  - Default mode mirrors source mount mode unless overridden.
- **Dependencies**
  - Depends on source container’s existing volume definitions and SELinux shared labeling behavior (`z`).
- **Integration role**
  - Reusable doc fragment for `create`, `run`, and pod-related clone/create flows; enables cross-container (and templated pod-context) volume sharing semantics.
- **Risks / gotchas**
  - Mount overlap hides target container data at same paths.
  - SELinux labeling mismatch can block access if `z` is not used when needed.
- **Study notes**
  - Compared to `--volume`, this is a convenience/indirection feature: it imports prior mount topology rather than defining new mounts.

---

### `sources/virtualization-containers/podman/docs/source/markdown/options/workdir.md`

- **Purpose**
  - Documents working-directory override inside container (`--workdir/-w` or Quadlet `WorkingDir=`).
- **Important symbols/configuration**
  - Default runtime working dir is `/`.
  - Image `WORKDIR` can set default; operator flag overrides it.
  - Templated wording switches between Quadlet and CLI.
- **Dependencies**
  - Depends on container image metadata (`WORKDIR`) and command execution context (`create/exec/run` docs consumers).
- **Integration role**
  - Small shared option fragment reused in both runtime CLI docs and unit-style docs; keeps behavior wording consistent across invocation surfaces.
- **Risks / gotchas**
  - Minimal explicit constraints in this fragment; main practical risk is mismatch between expected app paths and overridden workdir.
- **Study notes**
  - Serves as a concise precedence rule: runtime flag > image default > `/`.

