# Research: sources/security/libcap/kdebug/test-prompt.sh

Source group: `group-026767-09cd104d3e0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/libcap/kdebug/Makefile`
- **Purpose:** Minimal build/test driver for the `kdebug` kernel-in-QEMU test path.
- **Important symbols/configuration:**  
  - `topdir=$(shell pwd)/..` and `include ../Make.Rules` pull shared libcap build rules.  
  - Targets: `test`, `shell`, `exit`, `clean`.  
  - `exit` is built statically: `$(CC) ... --static`.
- **Dependencies:** `../Make.Rules`, `exit.c`, `test-kernel.sh`, system C toolchain.
- **Integration role:** Entry point from this subdir for non-interactive (`make test`) and interactive (`make shell`) kernel test runs.
- **Risks:**  
  - Static linking may fail on systems missing static libc artifacts.  
  - `clean` removes generated runtime artifacts (`fs.conf`, `initramfs.img`) and mode marker (`interactive`).
- **Study notes:** `all` intentionally does not build; it instructs users to run tests from `kdebug` context.

### FILE: `sources/security/libcap/kdebug/exit.c`
- **Purpose:** Guest-side QEMU termination helper; exits VM cleanly and can encode exit status via ISA debug port.
- **Important symbols/configuration:**  
  - `SHUTDOWN_PORT=0x604`, `EXIT_PORT=0x501`.  
  - `clean_exit()` issues `outw(0x2000, SHUTDOWN_PORT)`.  
  - Main path parses `argv[1]`, sleeps 3 seconds, uses `outb(status-1, EXIT_PORT)` when nonzero.
- **Dependencies:** Linux x86 port I/O (`sys/io.h`, `ioperm`, `outw/outb`), privileged I/O access, QEMU `-device isa-debug-exit`.
- **Integration role:** Called by init/test scripts to stop VM and propagate pass/fail signal to host-side QEMU exit code handling.
- **Risks:**  
  - No error checking on `ioperm`; failures are silent.  
  - Behavior is architecture/emulator-specific; non-QEMU or unsupported targets may not exit as expected.  
  - If no arg provided, it still reads `argv[1]` after `clean_exit()`, relying on VM shutdown side effect.
- **Study notes:** Comment documents return mapping (`1 + 2*orig_status`), important for host CI interpretation.

### FILE: `sources/security/libcap/kdebug/test-bash.sh`
- **Purpose:** Wrapper that maps `/bin/bash` calls to POSIX `sh`.
- **Important symbols/configuration:** `exec sh "$@"`.
- **Dependencies:** `/bin/sh` in guest image (provided via busybox symlinking in `fs.conf` generation).
- **Integration role:** Avoids requiring full bash in initramfs while satisfying scripts/tools that invoke `bash` path.
- **Risks:** Bash-specific script features would break under `sh`.
- **Study notes:** This is a compatibility shim, not a shell implementation replacement.

### FILE: `sources/security/libcap/kdebug/test-init.sh`
- **Purpose:** Init process inside test initramfs; mounts pseudo filesystems, runs quick tests, and terminates VM via `exit` helper.
- **Important symbols/configuration:**  
  - Mounts: `proc`, `devtmpfs`, `sysfs`, `devpts`.  
  - Interactive mode gate: presence of `/root/interactive`.  
  - Non-interactive mode fails fast: `./quicktest.sh || ./exit 1`.
- **Dependencies:** Busybox mount utilities, `/root/quicktest.sh`, `/root/exit`, optional `interactive` marker.
- **Integration role:** Central orchestration for in-guest test flow.
- **Risks:**  
  - No mount error handling; later commands may misbehave silently if mounts fail.  
  - Interactive path drops to `sh -i`, requiring manual exit discipline.
- **Study notes:** Final unconditional `./exit` ensures VM shutdown on normal path.

### FILE: `sources/security/libcap/kdebug/test-kernel.sh`
- **Purpose:** End-to-end host-side script to build libcap test artifacts + kernel, generate initramfs, and boot QEMU test VM.
- **Important symbols/configuration:**  
  - `KBASE=../../linux` kernel tree location.  
  - Builds with `LIBCSTATIC=yes`; also builds `progs/tcapsh-static` and `tests/uns_test`.  
  - Generates `fs.conf` for `gen_init_cpio`; embeds libcap tools and busybox links.  
  - Boots with `-device isa-debug-exit`, `-nographic -serial mon:stdio`, SMP topology, `console=ttyS0`.
- **Dependencies:** Bash, GNU make, kernel source/build toolchain, `gen_init_cpio`, `gzip`, `qemu-system-$(uname -m)`, `/usr/sbin/busybox`.
- **Integration role:** Primary harness connecting host builds to guest execution for capability-related smoke tests.
- **Risks:**  
  - `HERE` is used before assignment in early interactive-preservation check; logic may be unreliable unless `HERE` is pre-exported.  
  - `want_interactive` may be unset when numerically compared.  
  - Hardcoded paths (`../../linux`, `/usr/sbin/busybox`) reduce portability.  
  - Assumes kernel already configured (`make *config` done).
- **Study notes:** Supports local extension hook via optional `extras.sh` (explicitly marked as uncommitted/local experiment path).

### FILE: `sources/security/libcap/kdebug/test-passwd`
- **Purpose:** Minimal passwd database for guest environment.
- **Important symbols/configuration:** Defines `root`, `luser`, `nobody` with simple UID/GID mapping and shell paths.
- **Dependencies:** Consumed by initramfs as `/etc/passwd`.
- **Integration role:** Enables identity-dependent commands/tests in guest.
- **Risks:** `/sbin/nologin` for `nobody` may not exist in tiny userspace; mostly harmless unless explicitly invoked.
- **Study notes:** Very small account set, suitable for deterministic test VM behavior.

### FILE: `sources/security/libcap/kdebug/test-prompt.sh`
- **Purpose:** Simple shell prompt helper for interactive guest sessions.
- **Important symbols/configuration:** Prints `$(pwd)# ` without newline.
- **Dependencies:** `/bin/sh`, `pwd`.
- **Integration role:** Improves usability when `make shell` path drops to interactive shell.
- **Risks:** None significant; purely cosmetic.
- **Study notes:** Keeps prompt minimal to avoid extra dependencies.

