# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/fedora/mkosi.conf.d/knot.conf

Source group: `group-008477-eaef20e4a5a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.conf.d/fedora/mkosi.conf.d/knot.conf`

### Purpose
Adds the Fedora package `knot-keymgr` to mkosi images, but only for selected Fedora releases. The comment indicates this is specifically to satisfy `TEST-75-RESOLVED`.

### Important Symbols / Configuration
- `[Match]`
  - `Release=!40`
  - `Release=!41`
  - `Release=!42`
  - `Release=!43`  
  These negative matches exclude Fedora 40–43 from applying this drop-in.
- `[Content]`
  - `Packages=knot-keymgr`  
  Requests installation of the `knot-keymgr` package when the match conditions pass.

### Dependencies
- Depends on Fedora package availability for `knot-keymgr` in the target release repos.
- Implicit dependency on mkosi’s config-merge behavior and `Release` matching semantics.
- Indirect dependency on whatever `TEST-75-RESOLVED` exercises (likely DNSSEC/key-management tooling path).

### Integration Role
This file is a Fedora-specific mkosi config fragment in systemd’s image build config tree. It acts as a conditional package augmentation for test readiness, avoiding known-incompatible or unsupported release ranges (40–43).

### Risks
- Release gating via explicit negation can become stale as Fedora versions advance; behavior may unintentionally apply to future releases without validation.
- If `knot-keymgr` naming/splitting changes in Fedora packaging, image builds or related tests may fail.
- Sparse comment context (“New package needed…”) provides limited traceability to exact failure mode.

### Study Notes
- Verify mkosi `Release` matching precedence and how multiple `Release=!` lines combine.
- Correlate with `TEST-75-RESOLVED` requirements to confirm why only non-40..43 should include this package.
- Check neighboring Fedora mkosi drop-ins for similar release guards to infer policy pattern (e.g., package introduced after/before certain Fedora versions).

