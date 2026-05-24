# Research: sources/base-system/iproute2/genl/static-syms.c

Source group: `group-003321-b33710727e2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iproute2/genl/.gitignore`
- **Purpose:** Ignores generated `genl` executable in this subdirectory.
- **Important symbols/config:** Single entry `genl`.
- **Dependencies:** Tied to local build output name from Makefile target `genl`.
- **Integration role:** Keeps built binary out of source control during local/package builds.
- **Risks:** If output name changes, ignore rule can become stale and allow binary artifacts into git status.
- **Study notes:** Minimal but confirms this directory builds a standalone tool binary.

### FILE: `sources/base-system/iproute2/genl/Makefile`
- **Purpose:** Builds and installs the `genl` userspace tool and its module objects.
- **Important symbols/config:**
- `GENLOBJ=genl.o`, plus `GENLMODULES += ctrl.o`.
- Includes shared config via `../config.mk`.
- `SHARED_LIBS ?= y` controls dynamic-loading-friendly build mode.
- Adds `-fno-strict-aliasing`.
- Shared-libs path adds `-Wl,-export-dynamic -lm -ldl`.
- Non-shared path generates `static-syms.h` from source scanning and links `static-syms.o`.
- **Dependencies:** `$(LIBNETLINK)` from parent build system; libc/libm/libdl when shared; shell tools (`grep`, `sed`) for static symbol generation.
- **Integration role:** Connects `genl` frontend with controller module and netlink support, handling both dynamic and static environments.
- **Risks:**
- Auto-generation of `static-syms.h` depends on fragile text patterns in source (`dlsym`/`snprintf`/assignment format).
- Platform/toolchain differences in `sed/grep` behavior can break static build path.
- **Study notes:** The static fallback is a key portability mechanism and worth tracing alongside `genl.c:get_genl_kind()` and `static-syms.c`.

### FILE: `sources/base-system/iproute2/genl/ctrl.c`
- **Purpose:** Implements `genl ctrl` subcommand family: list/show/get/monitor/policy for Generic Netlink controller state.
- **Important symbols/config:**
- Limits: `GENL_MAX_FAM_OPS`, `GENL_MAX_FAM_GRPS`.
- Entry parser: `parse_ctrl()`.
- Command handlers: `ctrl_list()`, `ctrl_listen()`.
- Message printers: `print_ctrl()`, `print_ctrl2()`, plus helpers for ops/policy/mcast formatting.
- Exported module symbol: `struct genl_util ctrl_genl_util`.
- Supports JSON/pretty output via shared print helpers and `json` global.
- **Dependencies:**
- Netlink/genetlink constants and headers.
- iproute2 utility layer: `utils.h` APIs (`rtnl_open_byproto`, `rtnl_talk`, `rtnl_dump_filter`, `parse_rtattr_*`, print helpers, `matches`, `NEXT_ARG`).
- `genl_utils.h` interface contract.
- **Integration role:** Main built-in object module (`ctrl.o`) registered through symbol discovery (`ctrl_genl_util`) and dispatched from `genl` frontend.
- **Risks:**
- Fixed-size parsing arrays and hardcoded maxima could miss future-expanded attribute spaces if kernel APIs grow.
- Printing logic trusts attribute structure; malformed messages may still produce partial/odd output.
- `ctrl_list()` argument expectations are strict; UX errors are returned as generic “Wrong params/number”.
- **Study notes:**
- `CTRL_CMD_GETPOLICY` path is split between direct query and dump behavior.
- `print_ctrl()` validates message type/command before decoding, which is a key safety gate.
- The JSON and text output paths are interleaved; changes should preserve both modes.

### FILE: `sources/base-system/iproute2/genl/genl.c`
- **Purpose:** CLI frontend/dispatcher for `genl` utility objects (currently including `ctrl`, extensible via modules).
- **Important symbols/config:**
- Global flags: `show_stats`, `show_details`, `show_raw`, `json` (and external `pretty`).
- Registry: `static struct genl_util *genl_list`.
- Resolver: `get_genl_kind()` tries existing registry, then `dlopen("<obj>.so")`, then main binary handle, then `dlsym("<obj>_genl_util")`.
- Fallback unknown-object handlers: `parse_nofopt()`, `print_nofopt()`.
- **Dependencies:**
- Dynamic loading via `dlopen`/`dlsym` (`libdl`) when shared-libs mode is used.
- iproute2 common utilities (`matches`, version string, printing globals).
- `genl_utils.h` module ABI.
- **Integration role:** Top-level command parser and plugin-like module loader; hands subcommand arguments to each module’s `parse_genlopt`.
- **Risks:**
- `strncpy(f->name, str, 15)` may leave non-null-terminated names at exact length boundary.
- Dynamic module lookup uses simple `<name>.so` naming and process symbol table; behavior depends on runtime linker environment.
- Unknown module fallback allocates memory and silently registers placeholder behavior, which can mask configuration issues.
- **Study notes:**
- Works with both dynamic modules and statically linked symbols (paired with `static-syms.c` path).
- Object interface is minimal (`parse` + `print` callbacks), making extension straightforward but loosely typed.

### FILE: `sources/base-system/iproute2/genl/genl_utils.h`
- **Purpose:** Defines the shared module interface for `genl` objects.
- **Important symbols/config:**
- `struct genl_util` fields:
- `next` (linked-list registry),
- `name[16]`,
- `parse_genlopt` callback,
- `print_genlopt` callback.
- Includes `<linux/genetlink.h>` and `utils.h`.
- **Dependencies:** Depends on `struct nlmsghdr` and common utility declarations.
- **Integration role:** ABI contract between frontend loader (`genl.c`) and object modules (e.g., `ctrl.c`).
- **Risks:** Fixed `name[16]` can truncate longer object identifiers; callback signatures are generic and rely on convention.
- **Study notes:** This is the key seam for adding new `genl` object handlers.

### FILE: `sources/base-system/iproute2/genl/static-syms.c`
- **Purpose:** Provides static-build fallback for symbol resolution when dynamic linking is unavailable.
- **Important symbols/config:**
- `_dlsym(const char *sym)` includes generated `static-syms.h`, then returns matched symbol pointer or `NULL`.
- Includes local `"dlfcn.h"` shim and `<string.h>`.
- **Dependencies:** Requires generated `static-syms.h` from Makefile rule; depends on symbol stubs emitted there.
- **Integration role:** Complements `genl.c` dynamic discovery path in non-shared builds by emulating `dlsym` behavior.
- **Risks:**
- Correctness entirely depends on generated header coverage; missed symbols break module discovery silently.
- Build-time source pattern drift can cause incomplete symbol maps.
- **Study notes:** Investigate corresponding `dlfcn.h` shim and generated header content to fully verify static resolution behavior.

