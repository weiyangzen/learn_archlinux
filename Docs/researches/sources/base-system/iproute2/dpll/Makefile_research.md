# Research: sources/base-system/iproute2/dpll/Makefile

Source group: `group-003314-491b11994d22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/dpll/.gitignore`
- **Purpose**: Ignores the built `dpll` executable in this subdirectory.
- **Important symbols/config**: Single entry `dpll`.
- **Dependencies**: None (Git ignore rule only).
- **Integration role**: Keeps local build artifacts out of version control for this tool.
- **Risks**: Minimal; if output binary name changes, ignore rule may become stale.
- **Study notes**: Confirm actual output name in `Makefile` (`TARGETS += dpll`).

## `sources/base-system/iproute2/dpll/Makefile`
- **Purpose**: Builds/installs the `dpll` userspace tool within iproute2.
- **Important symbols/configuration**:
  - `include ../config.mk` imports project-wide build config.
  - `LIBNETLINK=../lib/libutil.a ../lib/libnetlink.a` links iproute2 helper libs.
  - Build is **conditional** on `HAVE_MNL=y`; otherwise emits warning and skips target.
  - `CFLAGS += -I../include -I../include/uapi` for internal and uapi headers.
  - `install` copies built targets to `$(DESTDIR)$(SBINDIR)`.
- **Dependencies**:
  - Internal: `../lib/libutil.a`, `../lib/libnetlink.a`, shared config.
  - External capability gate: libmnl availability (`HAVE_MNL`).
- **Integration role**: Hook point connecting this tool into iproute2’s build/install flow.
- **Risks**:
  - Silent feature drop when `libmnl` missing (warning only).
  - Include paths/CFLAGS duplicated (per-object and global), which is harmless but easy to drift.
- **Study notes**:
  - Verify where `HAVE_MNL` is set in top-level configure/config.
  - Check packaging expectations for `SBINDIR` install location.

## `sources/base-system/iproute2/dpll/dpll.c`
- **Purpose**: Implements `dpll` CLI for Linux DPLL generic-netlink subsystem: query/set DPLL devices/pins and monitor async events.
- **Important symbols/configuration**:
  - Core context: `struct dpll { struct mnlu_gen_socket nlg; int argc; char **argv; }`.
  - Entry routing: `dpll_cmd()` dispatches `device`, `pin`, `monitor`.
  - Netlink init: `dpll_init()` opens family `"dpll"` with `DPLL_FAMILY_VERSION`.
  - Global output mode: `json` + `pretty` (from shared json printer infra).
  - Enum maps: `dpll_mode_map`, `pin_state_map`, `pin_type_map`, `pin_direction_map`.
  - Command families:
    - Device: `show`, `set`, `id-get`.
    - Pin: `show`, `set`, `id-get`.
    - Monitor: subscribe group `"monitor"` and stream notifications.
  - Formatting helpers:
    - Attribute print macros (`DPLL_PR_*`) unify JSON/human output.
    - Multi-attribute collectors (`multi_attr_ctx`) handle repeated netlink attrs (parent devices, freq ranges, ref-sync).
  - Filtering model:
    - Client-side dump filters (`dpll_device_filter`, `dpll_pin_filter`) with bitmask `present` flags and AND semantics.
- **Dependencies**:
  - Kernel UAPI: `<linux/dpll.h>`, `<linux/genetlink.h>`.
  - Netlink/userland libs: `libmnl`, `mnlg` wrappers, iproute2 `mnl_utils`, `utils`, `json_print`, `version`.
  - POSIX runtime APIs: `poll`, `signalfd`, `fcntl`, signal mask handling.
- **Integration role**:
  - User-facing control plane for DPLL kernel subsystem.
  - Uses iproute2 conventions for argument parsing, netlink request/response, and dual-format output.
  - `monitor` mode is event-stream oriented (one JSON object per event), unlike other commands using a wrapper JSON object.
- **Risks**:
  - Tight coupling to kernel attribute/command definitions; UAPI drift can break decoding/printing.
  - Extensive manual argv state machine is error-prone for future option additions.
  - Multi-attr two-pass allocation/collection is correct but complex; regressions likely if new repeated attrs are added without updating count/collect logic.
  - Client-side filtering of dumps may hide server-side query inefficiency on large datasets.
- **Study notes**:
  - Trace lifecycle: `main()` -> option parse -> optional netlink init -> command -> cleanup.
  - For behavior validation, focus on:
    - `device show` with and without `id`.
    - `pin show` filters involving nested parent attributes.
    - `monitor` signal shutdown path (`SIGINT`/`SIGTERM`) and nonblocking recv loop.
  - Map each CLI keyword to emitted netlink attrs/commands for quick debugging (especially nested `parent-device`, `parent-pin`, `reference-sync`).

