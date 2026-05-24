# Research: sources/virtualization-containers/libvirt/src/cpu_map/x86_YongFeng-v3.xml

Source group: `group-029601-bf700ef3491d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_YongFeng-v2.xml`
- **Purpose:** Defines versioned CPU model `YongFeng-v2` for libvirt x86 CPU mapping.
- **Key symbols/config:** `decode host='on' guest='off'`, signature `family='7' model='11'`, vendor `Zhaoxin CentaurHauls`, and a large explicit feature set (SIMD, security bits, VMX controls, Zhaoxin/Centaur crypto extensions).
- **Dependencies/integration:** Feature names must exist in `x86_features.xml`; vendor label must match `x86_vendors.xml`. Used by libvirt CPU selection/compatibility and guest CPU exposure.
- **Risks/study notes:** Very dense VMX feature list increases mismatch risk across hosts; `guest='off'` suggests stricter/static exposure behavior than non-versioned model.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_YongFeng-v3.xml`
- **Purpose:** Defines `YongFeng-v3` versioned model.
- **Key symbols/config:** Same visible structure as `YongFeng-v2` (`decode host='on' guest='off'`, same signature/vendor/features in this snippet).
- **Dependencies/integration:** Same dependency chain as v2 (`x86_features.xml`, `x86_vendors.xml`, libvirt CPU matcher).
- **Risks/study notes:** If v2/v3 remain identical, semantic version distinction may only be for migration ABI tracking; check git history for why both exist.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_YongFeng.xml`
- **Purpose:** Base `YongFeng` model definition.
- **Key symbols/config:** `decode host='on' guest='on'` (notably different from `-v2/-v3`), same signature/vendor/features as shown.
- **Dependencies/integration:** Canonical base model likely referenced by user-visible CPU model selection.
- **Risks/study notes:** `guest='on'` can make behavior more host-influenced; compare with versioned variants when evaluating migration safety.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_athlon-v1.xml`
- **Purpose:** Versioned wrapper model `athlon-v1`.
- **Key symbols/config:** Minimal indirection: `<model name='athlon'/>` with `decode host='on' guest='off'`.
- **Dependencies/integration:** Fully depends on `x86_athlon.xml` for actual feature set.
- **Risks/study notes:** Any base `athlon` change can affect wrapper semantics unless versioning policy freezes behavior elsewhere.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_athlon.xml`
- **Purpose:** Base AMD Athlon-era capability profile.
- **Key symbols/config:** `check partial='compat'`, `decode host='on' guest='on'`, vendor `AMD`, includes legacy AMD features (`3dnow`, `3dnowext`, `mmxext`) and baseline x86 flags.
- **Dependencies/integration:** Uses shared feature dictionary in `x86_features.xml`; selected by libvirt CPU mode/compat logic.
- **Risks/study notes:** Legacy SIMD flags may be unsupported in modern hosts/accelerators; partial compatibility check means non-exact matches are acceptable.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_core2duo-v1.xml`
- **Purpose:** Versioned wrapper for `core2duo`.
- **Key symbols/config:** Indirect model reference with `decode host='on' guest='off'`.
- **Dependencies/integration:** Inherits features from `x86_core2duo.xml`.
- **Risks/study notes:** Wrapper stability depends on whether base model is treated as mutable.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_core2duo.xml`
- **Purpose:** Intel Core 2 Duo profile with explicit VMX capability flags.
- **Key symbols/config:** `check partial='compat'`, vendor `Intel`, baseline 64-bit/SSE flags plus many `vmx-*` entries marked `added='yes'`.
- **Dependencies/integration:** VMX feature names map to MSR-based definitions in `x86_features.xml`.
- **Risks/study notes:** `added='yes'` indicates post-hoc model enrichment; verify migration compatibility expectations across libvirt/QEMU versions.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_coreduo-v1.xml`
- **Purpose:** Versioned wrapper for `coreduo`.
- **Key symbols/config:** `<model name='coreduo'/>` and `decode host='on' guest='off'`.
- **Dependencies/integration:** Delegates to base model file.
- **Risks/study notes:** Same wrapper/base drift concern as other `-v1` files.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_coreduo.xml`
- **Purpose:** Intel Core Duo-era model profile.
- **Key symbols/config:** `check partial='compat'`, vendor `Intel`, no `lm` flag (32-bit class), includes a smaller `vmx-*` set (`added='yes'`).
- **Dependencies/integration:** Used for older Intel guest CPU emulation/compat choices.
- **Risks/study notes:** Mixed legacy core features + virtualization extensions can produce non-intuitive compatibility results on modern hardware.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_cpu64-rhel5.xml`
- **Purpose:** Named 64-bit compatibility profile (`cpu64-rhel5`).
- **Key symbols/config:** `check partial='compat'`, `decode host='off' guest='off'`, static minimal x86-64 feature list.
- **Dependencies/integration:** Likely compatibility target model for older enterprise baselines; feature names resolved via `x86_features.xml`.
- **Risks/study notes:** Host decode disabled implies intentionally fixed ABI surface; may omit newer mitigations/features needed by modern guests.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_cpu64-rhel6.xml`
- **Purpose:** Similar compatibility profile for `cpu64-rhel6`.
- **Key symbols/config:** Same decode strategy (`off/off`) with slight feature bump vs rhel5 (`cx16`, `lahf_lm` present).
- **Dependencies/integration:** Same static compatibility role.
- **Risks/study notes:** Small delta from rhel5 is important for migration contracts; verify exact expected guest ABI when selecting between them.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_features.xml`
- **Purpose:** Central feature dictionary mapping symbolic feature names to CPUID/MSR bits.
- **Key symbols/config:** Auto-generated; includes aliases (`source='qemu'/'linux'`), migratability markers (`migratable='no'`), and extensive VMX/SVM/security/ISA extension coverage.
- **Dependencies/integration:** All model files depend on these canonical names; generated via `sync_qemu_features_i386.py`.
- **Risks/study notes:** Manual edits are explicitly unsafe (overwritten); stale generation or naming mismatches can break model parsing/feature matching globally.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_kvm32-v1.xml`
- **Purpose:** Versioned wrapper for `kvm32`.
- **Key symbols/config:** Thin indirection with `decode host='on' guest='off'`.
- **Dependencies/integration:** Pulls full feature list from `x86_kvm32.xml`.
- **Risks/study notes:** Wrapper keeps stable name for migration while base may evolve.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_kvm32.xml`
- **Purpose:** 32-bit KVM-oriented synthetic baseline.
- **Key symbols/config:** `check partial='compat'`, decode `on/on`, core x86 features plus VMX controls marked `added='yes'`.
- **Dependencies/integration:** Used where generic KVM CPU profile is needed independent of vendor branding.
- **Risks/study notes:** VMX presence in a generic profile can be surprising on non-Intel or restricted hosts; compatibility checks are partial, not strict.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_kvm64-v1.xml`
- **Purpose:** Versioned wrapper for `kvm64`.
- **Key symbols/config:** `<model name='kvm64'/>`, `decode host='on' guest='off'`.
- **Dependencies/integration:** Delegates to base `kvm64` model.
- **Risks/study notes:** Same wrapper/base versioning caveat.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_kvm64.xml`
- **Purpose:** 64-bit KVM-oriented generic profile.
- **Key symbols/config:** Includes `lm`, `nx`, `syscall`, and a moderate VMX set (`added='yes'`), with `check partial='compat'`.
- **Dependencies/integration:** Common fallback/portable model for virtualized 64-bit guests.
- **Risks/study notes:** Partial compatibility and VMX assumptions may diverge from strict migration needs across heterogeneous clusters.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_n270-v1.xml`
- **Purpose:** Versioned wrapper for Intel Atom N270 profile.
- **Key symbols/config:** Thin reference to `n270` plus `decode host='on' guest='off'`.
- **Dependencies/integration:** Depends on `x86_n270.xml`.
- **Risks/study notes:** Wrapper-only file; behavior lives in base model.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_n270.xml`
- **Purpose:** Intel Atom N270-era CPU profile.
- **Key symbols/config:** Vendor `Intel`, `check partial='compat'`, legacy/low-power-era flags (`ssse3`, `monitor`, no AVX-class features).
- **Dependencies/integration:** Enables targeting older Intel guest ABI.
- **Risks/study notes:** Very old feature level can constrain guest OS/software expectations.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentium-v1.xml`
- **Purpose:** Versioned wrapper for `pentium`.
- **Key symbols/config:** Minimal indirection and `decode host='on' guest='off'`.
- **Dependencies/integration:** Inherits from `x86_pentium.xml`.
- **Risks/study notes:** Useful as stable alias; no intrinsic feature definitions here.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentium.xml`
- **Purpose:** Very old Pentium-class baseline.
- **Key symbols/config:** Minimal flags (`fpu`, `mmx`, `tsc`, etc.), `check partial='compat'`, `decode on/on`.
- **Dependencies/integration:** Historical compatibility profile for very old guest targets.
- **Risks/study notes:** Lacks modern safety and 64-bit features; unsuitable for most modern workloads except strict legacy compatibility.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentium2-v1.xml`
- **Purpose:** Versioned wrapper for `pentium2`.
- **Key symbols/config:** Base-model reference only, `decode host='on' guest='off'`.
- **Dependencies/integration:** Pulls capabilities from `x86_pentium2.xml`.
- **Risks/study notes:** Same wrapper pattern.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentium2.xml`
- **Purpose:** Pentium II-class profile.
- **Key symbols/config:** Adds `cmov`, `fxsr`, `mtrr`, `pae`, `pse36` over earlier Pentium baseline.
- **Dependencies/integration:** Legacy step-up model in x86 lineage.
- **Risks/study notes:** Still pre-SSE2 generation; modern guest software compatibility may be limited.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentium3-v1.xml`
- **Purpose:** Versioned wrapper for `pentium3`.
- **Key symbols/config:** Thin mapping to base model with `decode host='on' guest='off'`.
- **Dependencies/integration:** Depends on `x86_pentium3.xml`.
- **Risks/study notes:** No independent feature logic.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentium3.xml`
- **Purpose:** Pentium III-class profile.
- **Key symbols/config:** Similar to pentium2 plus `sse`; `check partial='compat'`.
- **Dependencies/integration:** Another legacy compatibility target in model ladder.
- **Risks/study notes:** Still lacks SSE2+/x86-64; useful mainly for historical guest emulation.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_pentiumpro.xml`
- **Purpose:** Pentium Pro model profile.
- **Key symbols/config:** Includes surprisingly modern-looking `sse`/`sse2` flags in this mapping, plus basic legacy features.
- **Dependencies/integration:** Legacy named model used by libvirt compatibility logic.
- **Risks/study notes:** Historical naming may not strictly match real silicon generations; treat as compatibility label, not hardware-faithful microarch spec.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_phenom-v1.xml`
- **Purpose:** Versioned wrapper for `phenom`.
- **Key symbols/config:** Indirection only with `decode host='on' guest='off'`.
- **Dependencies/integration:** Depends on `x86_phenom.xml`.
- **Risks/study notes:** Wrapper stability considerations as above.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_phenom.xml`
- **Purpose:** AMD Phenom-era model.
- **Key symbols/config:** Vendor `AMD`, `check partial='compat'`, includes AMD-specific flags (`3dnow*`, `mmxext`, `fxsr_opt`, `svm`) plus x86-64 baseline.
- **Dependencies/integration:** Used for AMD-compatible guest ABI targeting.
- **Risks/study notes:** Mix of deprecated AMD extensions and virtualization flag (`svm`) can affect portability across non-AMD hosts.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_qemu32-v1.xml`
- **Purpose:** Versioned wrapper for `qemu32`.
- **Key symbols/config:** Simple alias with `decode host='on' guest='off'`.
- **Dependencies/integration:** Delegates to `x86_qemu32.xml`.
- **Risks/study notes:** No standalone feature data.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_qemu32.xml`
- **Purpose:** Generic 32-bit QEMU baseline model.
- **Key symbols/config:** Compact, portable feature set with `check partial='compat'`.
- **Dependencies/integration:** Common neutral guest CPU profile for broad compatibility.
- **Risks/study notes:** Intentionally minimal; may under-advertise host capabilities and reduce guest performance/features.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_qemu64-v1.xml`
- **Purpose:** Versioned wrapper for `qemu64`.
- **Key symbols/config:** Alias to base model with `decode host='on' guest='off'`.
- **Dependencies/integration:** Depends on `x86_qemu64.xml`.
- **Risks/study notes:** Same wrapper concerns.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_qemu64.xml`
- **Purpose:** Generic 64-bit QEMU baseline model.
- **Key symbols/config:** Includes x86-64 core features plus `svm`; in-file comment explicitly omits some TCG-only or host-dependent flags from default exposure.
- **Dependencies/integration:** Important fallback model balancing portability with capability.
- **Risks/study notes:** Comment documents a key policy choice: avoid advertising features not consistently available under KVM unless host provides them.

### FILE: `sources/virtualization-containers/libvirt/src/cpu_map/x86_vendors.xml`
- **Purpose:** Canonical vendor-name mapping table.
- **Key symbols/config:** Maps logical vendor names to CPUID strings (`Intel`, `AMD`, `Hygon`, `Zhaoxin CentaurHauls`).
- **Dependencies/integration:** Referenced by model files’ `<vendor name='...'>`; ensures consistent vendor matching in libvirt CPU logic.
- **Risks/study notes:** Any mismatch between model vendor names and this table breaks vendor resolution; this file is a central normalization point.

