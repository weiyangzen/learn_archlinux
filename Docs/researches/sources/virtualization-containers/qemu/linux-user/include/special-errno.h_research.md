# Research: sources/virtualization-containers/qemu/linux-user/include/special-errno.h

Source group: `group-036493-7aea446510d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/include/special-errno.h`

### Purpose
Defines **QEMU-internal pseudo-errno codes** used by linux-user syscall/emulation flow control. These values are not guest-visible; they act as control signals between syscall handlers and the main execution loop.

### Important symbols / configuration
- `QEMU_ERESTARTSYS` (`512`)
  - Signals: syscall should be restarted.
  - Main loop behavior: rewind guest PC so syscall re-executes after pending signal handling.
- `QEMU_ESIGRETURN` (`513`)
  - Signals: `sigreturn` succeeded and already restored guest registers.
  - Main loop behavior: must not modify guest registers afterward.
- `QEMU_ESETPC` (`514`)
  - Signals: plugin used `qemu_plugin_set_pc` and may have changed PC/registers.
  - Main loop behavior: must not overwrite guest register state.

Header guard: `SPECIAL_ERRNO_H`.

### Dependencies
- No direct includes in this header.
- Implicitly depends on linux-user syscall/main-loop code interpreting these constants consistently.
- `QEMU_ESETPC` is coupled to plugin API usage (`qemu_plugin_set_pc`).

### Integration role
This file is a **contract boundary**: syscall/plugin paths return these sentinel codes, and the core loop branches on them to decide whether to restart syscalls or skip normal register writeback paths.

### Risks
- **Value collision risk** if other internal/host/guest errno spaces overlap despite comments warning against it.
- **Control-flow fragility**: mishandling one sentinel in the main loop can corrupt guest state (double writeback, missed restart, wrong PC).
- **Plugin interaction risk**: `QEMU_ESETPC` requires strict discipline so post-syscall logic does not clobber plugin-modified state.

### Study notes
- Track all call sites that return these codes and all switch/if handlers that consume them.
- Verify restart semantics (`QEMU_ERESTARTSYS`) alongside signal delivery paths.
- Confirm register writeback suppression logic for `QEMU_ESIGRETURN` and `QEMU_ESETPC` is centralized and consistently applied.

