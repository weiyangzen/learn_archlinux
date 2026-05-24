# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/weakdep-loop/etc/modprobe.d/dumb-weakdep.conf

Source group: `group-003577-f2d67d666f0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [dumb-weakdep.conf](/home/sansha/Github/learn_archlinux/sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/weakdep-loop/etc/modprobe.d/dumb-weakdep.conf)

- **Purpose**: Defines a `modprobe.d` weak dependency rule used by kmod tests to exercise weakdep behavior, specifically a loop scenario (`mod-loop-a`/`mod-loop-b`) plus an extra module (`mod-simple`).
- **Important symbols/config**:  
  `weakdep mod-loop-b mod-loop-a mod-simple`
  - `weakdep`: declarative weak dependency directive for module resolution hints.
  - Target module: `mod-loop-b`.
  - Listed weak deps: `mod-loop-a`, `mod-simple`.
- **Dependencies**: Relies on `modprobe`/kmod parsing support for `weakdep` and on test modules named `mod-loop-b`, `mod-loop-a`, and `mod-simple` being present in the test rootfs/module set.
- **Integration role**: Part of `testsuite/rootfs-pristine/test-modprobe/weakdep-loop`, likely paired with other config/module fixtures to validate loop handling and ensure weak deps do not cause incorrect hard dependency behavior.
- **Risks**:  
  - Loop-related ambiguity if test expectations are not explicit about traversal/termination.  
  - Fragility if module fixture names diverge from config tokens.  
  - Behavior may vary across kmod versions if weakdep semantics change.
- **Study notes**:  
  - Compare with companion files in `weakdep-loop` to identify the reciprocal edge (likely `mod-loop-a -> mod-loop-b`) and expected modprobe output/order.  
  - Confirm whether weakdeps are only advisory (install-time hints) in this test versus enforced load dependencies.

