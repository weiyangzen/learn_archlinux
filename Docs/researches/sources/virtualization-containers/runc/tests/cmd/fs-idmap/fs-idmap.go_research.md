# Research: sources/virtualization-containers/runc/tests/cmd/fs-idmap/fs-idmap.go

Source group: `group-037055-ef96478c30d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/tests/cmd/fs-idmap/fs-idmap.go`

**Purpose**
- Small test helper CLI for `runc` integration tests.
- Detects whether the filesystem/mount referenced by an input path supports **id-mapped mounts** by attempting `mount_setattr(MOUNT_ATTR_IDMAP)`.

**Important symbols / configuration**
- `main()`:
  - Requires exactly one arg: `path_to_mount_set_attr`.
  - Calls `supportsIDMap(src)` and exits non-zero on error.
- `supportsIDMap(src string) error`:
  - `unix.OpenTree(..., OPEN_TREE_CLONE|OPEN_TREE_CLOEXEC|AT_EMPTY_PATH)` to get a cloned mount tree fd for `src`.
  - Starts helper process: `sleep 5` in new user namespace:
    - `Cloneflags: CLONE_NEWUSER`
    - UID/GID mappings: container `0..65535` -> host `65536..131071`.
  - Opens `/proc/<pid>/ns/user` for helper namespace fd.
  - Calls `unix.MountSetattr(treeFD, "", AT_EMPTY_PATH, &unix.MountAttr{Attr_set: MOUNT_ATTR_IDMAP, Userns_fd: ...})`.

**Dependencies**
- Go stdlib: `fmt`, `os`, `os/exec`, `syscall`.
- `golang.org/x/sys/unix` for Linux-specific mount/userns syscalls.
- Kernel features: user namespaces, `open_tree(2)`, `mount_setattr(2)`, idmapped mounts.

**Integration role**
- Lives under `tests/cmd/...`; intended as an external probe utility used by test suites, not production runtime logic.
- Success means “operation supported in this environment/filesystem”; failure bubbles syscall/context-rich error for test decisioning.

**Risks / edge cases**
- Environment-sensitive: can fail due to kernel version/config, disabled userns, or missing privileges.
- Hardcoded UID/GID map range assumes those host IDs are valid/allowed in test environment.
- Helper process lifetime is short (`sleep 5`); code mitigates with deferred kill/wait, but very slow environments could still be timing-sensitive.
- Argument/help text name (`path_to_mount_set_attr`) is slightly opaque vs actual meaning (mount/path to test).

**Study notes**
- Good minimal example of combining:
  1. cloned mount fd (`open_tree`),
  2. separate userns fd (`/proc/<pid>/ns/user`),
  3. idmap mount attribute (`mount_setattr` with `MOUNT_ATTR_IDMAP`).
- Useful reference for test-only capability probing without mutating core runtime code paths.

