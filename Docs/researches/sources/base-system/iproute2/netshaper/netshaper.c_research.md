# Research: sources/base-system/iproute2/netshaper/netshaper.c

Source group: `group-003352-a7050ec00ab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/netshaper/.gitignore`
### Purpose
Ignores the built `netshaper` executable so local builds do not dirty git status.

### Important symbols/configuration
- Single entry: `netshaper` (binary artifact in this directory).

### Dependencies
- Implicitly tied to the `Makefile` target name (`TARGETS += netshaper`).

### Integration role
- Keeps repo hygiene clean for this subtool’s build output.

### Risks
- If output name changes and `.gitignore` is not updated, build artifacts may start appearing as untracked files.

### Study notes
- Verify whether any additional generated files (e.g., coverage/profiling outputs) should also be ignored in this subtree.

---

## `sources/base-system/iproute2/netshaper/Makefile`
### Purpose
Build/install/clean rules for the standalone `netshaper` utility within iproute2.

### Important symbols/configuration
- `include ../config.mk`: inherits shared compiler/link/install settings from parent build system.
- `NSOBJ = netshaper.o`
- `TARGETS += netshaper`
- `LDLIBS += -lm`
- Targets:
  - `all`: builds `$(TARGETS)` and `$(LIBS)`
  - `netshaper`: links `netshaper.o`
  - `install`: installs targets to `$(DESTDIR)$(SBINDIR)` with mode `0755`
  - `clean`: removes object and target

### Dependencies
- Parent iproute2 make infrastructure (`config.mk`, common vars/macros like `QUIET_LINK`, `SBINDIR`, `LIBS`).
- C toolchain and math library (`-lm`).

### Integration role
- Hooks `netshaper` into the broader iproute2 build/install pipeline while keeping its object list local.

### Risks
- `all` depends on `$(LIBS)` even though this directory defines only one binary; behavior depends on parent make conventions.
- `install` iterates over `$(TARGETS)`; accidental additions to `TARGETS` in included context could install unexpected binaries here.

### Study notes
- Confirm where `NET_SHAPER_*` family support is enabled/guarded in top-level build logic (feature gating, kernel headers availability).

---

## `sources/base-system/iproute2/netshaper/netshaper.c`
### Purpose
Implements CLI client for kernel generic-netlink `net_shaper` family to `set`, `delete`, and `show` hardware shaping parameters on device/netdev/queue/node handles.

### Important symbols/configuration
- Global netlink state:
  - `static struct rtnl_handle gen_rth`
  - `static int genl_family`
- Usage/help text and scope names:
  - `usage()`
  - `net_shaper_scope_names[NET_SHAPER_SCOPE_MAX + 1]`
- Core logic:
  - `do_cmd(...)`: argument parsing, netlink request construction, kernel call (`rtnl_talk`), optional response printing.
  - `print_netshaper_attrs(...)`: decodes returned attributes (`IFINDEX`, nested `HANDLE`, `BW_MAX`).
- Command mapping in `main`:
  - `set` -> `NET_SHAPER_CMD_SET`
  - `delete` -> `NET_SHAPER_CMD_DELETE`
  - `show` -> `NET_SHAPER_CMD_GET`

### Dependencies
- Kernel/userspace headers:
  - `<linux/genetlink.h>`, `<linux/netlink.h>`, `<linux/rtnetlink.h>`, `<linux/net_shaper.h>`
- iproute2 internal libs/helpers:
  - `utils.h` (`NEXT_ARG`, `missarg`, parsing helpers)
  - `libgenl.h`, `libnetlink.h` (genl/rtnl transport)
  - `ll_map.h` (ifindex/name mapping)
  - `color.h`, `json_print.h` (output formatting)
  - `version.h` (version string)

### Integration role
- Acts as a dedicated iproute2-side control-plane utility for the kernel `NET_SHAPER_FAMILY_NAME` generic netlink API.
- Converts user-friendly input (`dev`, `handle scope`, `id`, rate units) into canonical netlink attributes.

### Risks
- Help/command mismatch: usage says `get`, implementation accepts `show`; this can confuse users/scripts.
- Potential out-of-bounds read: `net_shaper_scope_names[scope]` assumes kernel-provided `scope` is in range.
- Parsing fragility around `NEXT_ARG()`/manual `argc` decrement: malformed argument sequences can be error-prone.
- `set` requires `bw-max` nonzero; cannot explicitly configure zero (if kernel semantics would allow disable/reset via zero).
- Error path prints generic `Kernel command failed: %d` without decoding errno context.

### Study notes
- Compare CLI contract with kernel net_shaper UAPI docs to verify required/optional semantics for `handle id` by scope.
- Check whether JSON output mode is expected/used (code uses `json_print` helpers but emits mostly plain formatted lines).
- Inspect kernel-side validation for `HANDLE_SCOPE`/`HANDLE_ID` to understand how much userspace should pre-validate.

