# Research: sources/virtualization-containers/libvirt/src/cpu_map/x86_Skylake-Client-noTSX-IBRS.xml

Source group: `group-029600-e628f8bbd4d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `x86_Haswell-IBRS.xml`
- **Purpose:** Intel Haswell CPU model with Spectre-v2 mitigation exposure for guests.
- **Key symbols/config:** `model name='Haswell-IBRS'`, `check partial='compat'`, `decode host/guest='on'`, Haswell signatures (`6/60,63,69,70`), adds `spec-ctrl`; retains TSX (`hle`,`rtm`) and rich VMX capability list.
- **Dependencies/integration/risk/study:** Consumed by libvirt CPU map for named CPU baselines and migration compatibility; risk is TSX-related incompatibility on hosts with TSX disabled/microcode-masked.

### `x86_Haswell-noTSX-IBRS.xml`
- **Purpose:** Haswell baseline with IBRS but without TSX exposure.
- **Key symbols/config:** Same signatures/vendor as Haswell; includes `spec-ctrl`; omits `hle`/`rtm`.
- **Dependencies/integration/risk/study:** Used for safer cross-host migration when TSX is unavailable/disabled; risk is guest feature loss vs full Haswell.

### `x86_Haswell-noTSX.xml`
- **Purpose:** Haswell model without TSX and without IBRS flag.
- **Key symbols/config:** Same Haswell signatures; omits `hle`,`rtm`,`spec-ctrl`.
- **Dependencies/integration/risk/study:** Legacy compatibility target; risk is weaker mitigation signaling and possible policy mismatch on hardened environments.

### `x86_Haswell-v1.xml`
- **Purpose:** Versioned alias for stable ABI.
- **Key symbols/config:** Wrapper: `<model name='Haswell-v1'>` -> `<model name='Haswell'/>`, `guest='off'`.
- **Dependencies/integration/risk/study:** Depends entirely on `x86_Haswell.xml`; used by machine-type version pinning; low direct risk.

### `x86_Haswell-v2.xml`
- **Purpose:** Versioned alias for no-TSX Haswell.
- **Key symbols/config:** Wrapper to `Haswell-noTSX`.
- **Dependencies/integration/risk/study:** Migration-safe profile where TSX is removed.

### `x86_Haswell-v3.xml`
- **Purpose:** Versioned alias for Haswell with IBRS.
- **Key symbols/config:** Wrapper to `Haswell-IBRS`.
- **Dependencies/integration/risk/study:** Used when mitigation feature signaling must be stable across guests.

### `x86_Haswell-v4.xml`
- **Purpose:** Versioned alias for Haswell no-TSX + IBRS.
- **Key symbols/config:** Wrapper to `Haswell-noTSX-IBRS`.
- **Dependencies/integration/risk/study:** Highest Haswell compatibility profile among listed variants.

### `x86_Haswell.xml`
- **Purpose:** Base Haswell CPU model definition.
- **Key symbols/config:** Haswell signatures, TSX (`hle`,`rtm`), broad VMX flags, `check partial='compat'`, `decode guest='on'`.
- **Dependencies/integration/risk/study:** Foundational model referenced by wrappers; risk on hosts where TSX is disabled by firmware/microcode.

### `x86_Icelake-Client-noTSX.xml`
- **Purpose:** Ice Lake client model without TSX.
- **Key symbols/config:** Signature `6/126`, AVX-512 client subset (`vbmi/vnni/...`), `spec-ctrl`,`ssbd`, `intel-pt removed='yes'`, no `hle`/`rtm`.
- **Dependencies/integration/risk/study:** Client-side no-TSX baseline for migration; risk is lower performance/features for TSX-aware workloads.

### `x86_Icelake-Client.xml`
- **Purpose:** Base Ice Lake client model with TSX.
- **Key symbols/config:** Same signature/features as noTSX plus `hle`,`rtm`; `intel-pt` explicitly removed.
- **Dependencies/integration/risk/study:** Used as richer client baseline; risk on TSX-disabled hosts.

### `x86_Icelake-Server-noTSX.xml`
- **Purpose:** Ice Lake server model without TSX.
- **Key symbols/config:** Signature `6/106`, larger AVX-512 server set (`bw/dq/f/vl`), `la57`, many VMX subfeatures (`page-walk-5`,`pml`,`xsaves`), `mpx removed='yes'`.
- **Dependencies/integration/risk/study:** Strong server migration baseline; risk is strict host requirements due to deep VMX/AVX512 feature set.

### `x86_Icelake-Server-v1.xml`
- **Purpose:** Versioned alias.
- **Key symbols/config:** Wrapper to `Icelake-Server`.
- **Dependencies/integration/risk/study:** Stable ABI indirection for machine types.

### `x86_Icelake-Server-v2.xml`
- **Purpose:** Versioned alias.
- **Key symbols/config:** Wrapper to `Icelake-Server-noTSX`.
- **Dependencies/integration/risk/study:** Compatibility pin for TSX-disabled server pools.

### `x86_Icelake-Server-v3.xml`
- **Purpose:** Expanded frozen Ice Lake server profile with mitigation metadata.
- **Key symbols/config:** Inline full feature list; adds mitigation/capability flags (`arch-capabilities`,`ibrs-all`,`mds-no`,`taa-no`,`rdctl-no`,`skip-l1dfl-vmentry`).
- **Dependencies/integration/risk/study:** More explicit security contract than v1/v2 wrappers; risk is narrower host compatibility.

### `x86_Icelake-Server-v4.xml`
- **Purpose:** v3 plus incremental ISA/security additions.
- **Key symbols/config:** Adds `avx512ifma`,`fsrm`,`rdpid`,`sha-ni`, keeps mitigation flags.
- **Dependencies/integration/risk/study:** Better modern guest capability exposure; migration risk to slightly older Ice Lake microcode.

### `x86_Icelake-Server-v5.xml`
- **Purpose:** v4 plus xsave/VMX state evolution.
- **Key symbols/config:** Adds `vmx-xsaves` and `xsaves` exposure.
- **Dependencies/integration/risk/study:** Important for guests using advanced XSAVE state; risk if hosts differ in XSAVES support.

### `x86_Icelake-Server-v6.xml`
- **Purpose:** v5 plus deeper paging virtualization.
- **Key symbols/config:** Adds `vmx-page-walk-5` while keeping prior v5 set.
- **Dependencies/integration/risk/study:** Improves nested/EPT feature parity; compatibility risk on hosts lacking 5-level walk virtualization support.

### `x86_Icelake-Server-v7.xml`
- **Purpose:** v6 plus TSX re-enabled profile.
- **Key symbols/config:** Adds `hle`,`rtm` back.
- **Dependencies/integration/risk/study:** Performance-oriented variant; TSX availability becomes migration constraint.

### `x86_Icelake-Server.xml`
- **Purpose:** Base Ice Lake server model.
- **Key symbols/config:** Signature `6/106`, TSX on (`hle`,`rtm`), AVX-512 server subset, mitigation basics (`spec-ctrl`,`ssbd`), large VMX list.
- **Dependencies/integration/risk/study:** Parent for v1; broad but not maximal mitigation declaration compared with later v3+ frozen variants.

### `x86_IvyBridge-IBRS.xml`
- **Purpose:** Ivy Bridge with IBRS signaling.
- **Key symbols/config:** Signatures `6/58,62`, adds `spec-ctrl`, includes VMX/EPT capabilities.
- **Dependencies/integration/risk/study:** Used where older Intel hosts need mitigation feature exposure; risk is conservative feature ceiling.

### `x86_IvyBridge-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `IvyBridge`.
- **Dependencies/integration/risk/study:** Stable name for migration ABI.

### `x86_IvyBridge-v2.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `IvyBridge-IBRS`.
- **Dependencies/integration/risk/study:** Security-signaled IvyBridge baseline.

### `x86_IvyBridge.xml`
- **Purpose:** Base Ivy Bridge model.
- **Key symbols/config:** Legacy AVX-era Intel set with VMX/EPT, no `spec-ctrl`.
- **Dependencies/integration/risk/study:** Parent for v1; risk is missing explicit Spectre mitigation flags.

### `x86_KnightsMill-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `KnightsMill`.
- **Dependencies/integration/risk/study:** Machine-type stable indirection.

### `x86_KnightsMill.xml`
- **Purpose:** Intel Xeon Phi (Knights Mill) model.
- **Key symbols/config:** Signature `6/133`, AVX512 MIC-specific features (`4fmaps`,`4vnniw`,`er`,`pf`), no VMX block.
- **Dependencies/integration/risk/study:** Specialized HPC profile; risk is very limited host applicability.

### `x86_Nehalem-IBRS.xml`
- **Purpose:** Nehalem model with `spec-ctrl`.
- **Key symbols/config:** Multiple Nehalem signatures, legacy SSE4-era feature set, extensive VMX flags.
- **Dependencies/integration/risk/study:** Backward-compatible mitigation profile; very old baseline limits guest ISA.

### `x86_Nehalem-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Nehalem`.
- **Dependencies/integration/risk/study:** Stable legacy ABI target.

### `x86_Nehalem-v2.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Nehalem-IBRS`.
- **Dependencies/integration/risk/study:** Legacy + mitigation signaling profile.

### `x86_Nehalem.xml`
- **Purpose:** Base Nehalem model.
- **Key symbols/config:** Old Intel signature set, no `spec-ctrl`, has VMX/EPT subset.
- **Dependencies/integration/risk/study:** Useful for widest compatibility; security/feature ceiling is low.

### `x86_Opteron_G1-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Opteron_G1`.
- **Dependencies/integration/risk/study:** Old AMD migration pin.

### `x86_Opteron_G1.xml`
- **Purpose:** Earliest Opteron generation model.
- **Key symbols/config:** AMD vendor, family `15/6`, basic x86-64 + SSE2 set, no SVM.
- **Dependencies/integration/risk/study:** Maximum legacy compatibility; minimal virtualization/ISA capabilities.

### `x86_Opteron_G2-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Opteron_G2`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Opteron_G2.xml`
- **Purpose:** Opteron G2 baseline.
- **Key symbols/config:** Adds `cx16`,`lahf_lm`,`rdtscp`,`svm` over G1.
- **Dependencies/integration/risk/study:** Enables AMD virtualization in guests; still highly legacy-constrained.

### `x86_Opteron_G3-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Opteron_G3`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Opteron_G3.xml`
- **Purpose:** Opteron G3 baseline.
- **Key symbols/config:** Adds `abm`,`popcnt`,`sse4a`,`misalignsse`; explicitly `monitor removed='yes'`.
- **Dependencies/integration/risk/study:** Improves guest ISA while preserving old-family compatibility.

### `x86_Opteron_G4-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Opteron_G4`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Opteron_G4.xml`
- **Purpose:** Opteron G4 (Bulldozer-era) model.
- **Key symbols/config:** Family `21/1`, adds `avx`,`fma4`,`xop`,`xsave`,`aes`,`pdpe1gb`.
- **Dependencies/integration/risk/study:** More modern AMD feature set; risk on hosts lacking deprecated AMD-specific extensions (`xop`,`fma4`).

### `x86_Opteron_G5-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Opteron_G5`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Opteron_G5.xml`
- **Purpose:** Opteron G5 (Piledriver-era) model.
- **Key symbols/config:** Family `21/2`, adds `f16c`,`fma`,`tbm` while keeping `fma4`,`xop`.
- **Dependencies/integration/risk/study:** Highest Opteron_G* feature level; migration risk where `tbm`/`xop` are absent.

### `x86_Penryn-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Penryn`.
- **Dependencies/integration/risk/study:** Legacy stable ABI.

### `x86_Penryn.xml`
- **Purpose:** Pre-Nehalem Intel baseline.
- **Key symbols/config:** Signatures `6/23,29`, SSE4.1-era features, limited VMX set (older controls only).
- **Dependencies/integration/risk/study:** Very broad compatibility but minimal modern security/ISA support.

### `x86_SandyBridge-IBRS.xml`
- **Purpose:** Sandy Bridge with IBRS signaling.
- **Key symbols/config:** Signatures `6/42,45`, adds `spec-ctrl`, AVX era + robust VMX block.
- **Dependencies/integration/risk/study:** Security-updated Sandy profile for mixed old clusters.

### `x86_SandyBridge-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `SandyBridge`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_SandyBridge-v2.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `SandyBridge-IBRS`.
- **Dependencies/integration/risk/study:** Mitigation-signaled alias.

### `x86_SandyBridge.xml`
- **Purpose:** Base Sandy Bridge model.
- **Key symbols/config:** AVX+pclmul+aes generation, no `spec-ctrl`, broad VMX/EPT flags.
- **Dependencies/integration/risk/study:** Widely compatible Intel baseline; security signaling weaker than `-IBRS`.

### `x86_SapphireRapids-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `SapphireRapids`.
- **Dependencies/integration/risk/study:** Stable top-level alias.

### `x86_SapphireRapids-v2.xml`
- **Purpose:** Frozen Sapphire Rapids feature profile (expanded over base).
- **Key symbols/config:** Adds detailed mitigations and modern ISA: AMX, AVX512 BF16/FP16, `bus-lock-detect`, `tsx-ldtrk`, rich VMX + `xsaves`.
- **Dependencies/integration/risk/study:** High-performance modern baseline; strict host requirements are the main migration risk.

### `x86_SapphireRapids-v3.xml`
- **Purpose:** v2 plus further ISA/platform features.
- **Key symbols/config:** Adds `cldemote`,`movdir64b`,`movdiri`,`tsc_adjust`,`ss`.
- **Dependencies/integration/risk/study:** Better modern guest parity; increases incompatibility with earlier microcode/platforms.

### `x86_SapphireRapids-v4.xml`
- **Purpose:** v3 refinement/freeze.
- **Key symbols/config:** Largely same explicit set as v3, maintaining advanced ISA + VMX contract.
- **Dependencies/integration/risk/study:** Primarily ABI pinning step; low semantic change risk.

### `x86_SapphireRapids-v5.xml`
- **Purpose:** v4 plus CET-aware virtualization contract.
- **Key symbols/config:** Adds `cet-ibt`,`cet-ss`, `vmx-entry-load-cet`, `vmx-exit-save-cet`.
- **Dependencies/integration/risk/study:** Needed for CET-enabled guests; risk on hosts lacking CET/VMX CET save-load support.

### `x86_SapphireRapids-v6.xml`
- **Purpose:** v5 plus additional mitigation flagging.
- **Key symbols/config:** Adds `its-no` while retaining CET/AMX/advanced VMX feature set.
- **Dependencies/integration/risk/study:** Tightens security capability reporting; compatibility narrows further.

### `x86_SapphireRapids.xml`
- **Purpose:** Base Sapphire Rapids model.
- **Key symbols/config:** Signature `6/143`, extensive modern ISA (AMX/AVX512/serialize/tsx-ldtrk), mitigation flags, huge VMX set.
- **Dependencies/integration/risk/study:** Parent for `v1`; very capable but demands modern Intel server hosts.

### `x86_SierraForest-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `SierraForest`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_SierraForest-v2.xml`
- **Purpose:** Expanded Sierra Forest frozen profile.
- **Key symbols/config:** Adds newer security/status flags (`bhi-ctrl`,`gds-no`,`ipred-ctrl`,`rfds-no`,`rrsba-ctrl`), modern AVX-VNNI/IFMA and full VMX block.
- **Dependencies/integration/risk/study:** Security-rich E-core server baseline; high risk of host mismatch outside newest platforms.

### `x86_SierraForest-v3.xml`
- **Purpose:** v2 ABI refresh.
- **Key symbols/config:** Feature set is effectively v2-equivalent in provided view.
- **Dependencies/integration/risk/study:** Likely version pinning continuity; semantic drift risk is low.

### `x86_SierraForest-v4.xml`
- **Purpose:** v3 plus CET virtualization support.
- **Key symbols/config:** Adds `cet-ibt`,`cet-ss`,`vmx-entry-load-cet`,`vmx-exit-save-cet`.
- **Dependencies/integration/risk/study:** Required for CET guest enablement; migration constraint to CET-capable hosts.

### `x86_SierraForest-v5.xml`
- **Purpose:** v4 plus mitigation flag extension.
- **Key symbols/config:** Adds `its-no`.
- **Dependencies/integration/risk/study:** Security-reporting refinement; potential compatibility loss on older microcode.

### `x86_SierraForest.xml`
- **Purpose:** Base Sierra Forest model.
- **Key symbols/config:** Signature `6/175`, modern E-core oriented set (AVX-VNNI, no AVX-512), strong VMX list, mitigation flags (`ibrs-all`,`mds-no`, etc.).
- **Dependencies/integration/risk/study:** Parent for v1; newer v2+ add extra security capability signaling.

### `x86_Skylake-Client-IBRS.xml`
- **Purpose:** Skylake client family with IBRS.
- **Key symbols/config:** Multi-signature coverage includes Kaby/Coffee fallback models (`94,78,142,158`), adds `spec-ctrl`, keeps TSX (`hle`,`rtm`), `mpx removed='yes'`.
- **Dependencies/integration/risk/study:** Good mixed-client Intel baseline; TSX may block migration on disabled hosts.

### `x86_Skylake-Client-noTSX-IBRS.xml`
- **Purpose:** Skylake client with IBRS, TSX removed.
- **Key symbols/config:** Same signatures/core features; omits `hle`,`rtm`; includes `spec-ctrl` and `vmx-xsaves`.
- **Dependencies/integration/risk/study:** Preferred compatibility/security profile for heterogeneous client pools.

### `x86_Skylake-Client-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Skylake-Client`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Skylake-Client-v2.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Skylake-Client-IBRS`.
- **Dependencies/integration/risk/study:** Mitigation-signaled alias.

### `x86_Skylake-Client-v3.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Skylake-Client-noTSX-IBRS`.
- **Dependencies/integration/risk/study:** TSX-safe mitigation alias.

### `x86_Skylake-Client-v4.xml`
- **Purpose:** Inline frozen Skylake client no-TSX+IBRS profile.
- **Key symbols/config:** Explicit signature/features list (not wrapper), includes `spec-ctrl` + `vmx-xsaves` + `xsaves`.
- **Dependencies/integration/risk/study:** Locks migration ABI independent of upstream base model edits.

### `x86_Skylake-Client.xml`
- **Purpose:** Base Skylake client model.
- **Key symbols/config:** Signatures include Skylake/Kaby/Coffee, TSX enabled, `mpx removed='yes'`, rich VMX block.
- **Dependencies/integration/risk/study:** Parent for v1; no explicit `spec-ctrl` in base.

### `x86_Skylake-Server-IBRS.xml`
- **Purpose:** Skylake server with IBRS.
- **Key symbols/config:** Signature `6/85 stepping 0-4`, AVX-512 server subset, `spec-ctrl`, TSX on.
- **Dependencies/integration/risk/study:** Server baseline for mitigated environments; TSX can still constrain migration.

### `x86_Skylake-Server-noTSX-IBRS.xml`
- **Purpose:** Skylake server with IBRS, TSX removed.
- **Key symbols/config:** Same server signature/features; no `hle`,`rtm`; includes `vmx-xsaves`.
- **Dependencies/integration/risk/study:** Safer mixed-host profile than TSX-enabled variant.

### `x86_Skylake-Server-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Skylake-Server`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Skylake-Server-v2.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Skylake-Server-IBRS`.
- **Dependencies/integration/risk/study:** Mitigation-signaled alias.

### `x86_Skylake-Server-v3.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Skylake-Server-noTSX-IBRS`.
- **Dependencies/integration/risk/study:** TSX-safe mitigated alias.

### `x86_Skylake-Server-v4.xml`
- **Purpose:** Inline frozen noTSX+IBRS Skylake server profile.
- **Key symbols/config:** Explicit list includes `spec-ctrl`; excludes TSX; no `vmx-xsaves`/`xsaves` in this version.
- **Dependencies/integration/risk/study:** Locked ABI for migration; older capability ceiling than v5.

### `x86_Skylake-Server-v5.xml`
- **Purpose:** v4 plus extended xsave virtualization.
- **Key symbols/config:** Adds `vmx-xsaves` and `xsaves`.
- **Dependencies/integration/risk/study:** Better guest xstate support; host capability mismatch risk.

### `x86_Skylake-Server.xml`
- **Purpose:** Base Skylake server model.
- **Key symbols/config:** TSX-enabled AVX-512 server set, `mpx removed='yes'`, broad VMX list.
- **Dependencies/integration/risk/study:** Parent for v1; missing explicit `spec-ctrl` compared with IBRS variants.

### `x86_Snowridge-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Snowridge`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Snowridge-v2.xml`
- **Purpose:** Inline Snowridge frozen profile.
- **Key symbols/config:** Signature `6/134`, Atom server-centric set (`core-capability`,`split-lock-detect`), no AVX/AVX2, robust VMX/EPT.
- **Dependencies/integration/risk/study:** Suited for low-power Xeon D class hosts; limited SIMD capability is a guest constraint.

### `x86_Snowridge-v3.xml`
- **Purpose:** v2 plus xsave state expansion.
- **Key symbols/config:** Adds `vmx-xsaves` and `xsaves`.
- **Dependencies/integration/risk/study:** Better guest xstate handling; requires matching host support.

### `x86_Snowridge-v4.xml`
- **Purpose:** Variant of Snowridge frozen profile.
- **Key symbols/config:** Similar to v3 but drops some flags present in v2/v3 view (`core-capability`,`split-lock-detect` absent here).
- **Dependencies/integration/risk/study:** Possible compatibility broadening at cost of reduced capability contract; verify intended downgrade before relying on it.

### `x86_Snowridge.xml`
- **Purpose:** Base Snowridge model.
- **Key symbols/config:** Signature `6/134`, includes `core-capability`,`split-lock-detect`, VMX with many `added='yes'` entries.
- **Dependencies/integration/risk/study:** Parent for v1; later versions freeze/adjust feature contract for migration stability.

### `x86_Westmere-IBRS.xml`
- **Purpose:** Westmere with IBRS signaling.
- **Key symbols/config:** Signature `6/44`, adds `spec-ctrl`, legacy SSE4-era + VMX/EPT block.
- **Dependencies/integration/risk/study:** Security-signaled legacy baseline.

### `x86_Westmere-v1.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Westmere`.
- **Dependencies/integration/risk/study:** Stable alias.

### `x86_Westmere-v2.xml`
- **Purpose:** Version alias.
- **Key symbols/config:** Wrapper to `Westmere-IBRS`.
- **Dependencies/integration/risk/study:** Mitigation-signaled alias.

### `x86_Westmere.xml`
- **Purpose:** Base Westmere model.
- **Key symbols/config:** Signatures `6/44,47,37`, AES-era legacy Intel feature set, no explicit `spec-ctrl`.
- **Dependencies/integration/risk/study:** Very broad old-hardware compatibility; weaker mitigation signaling.

### `x86_YongFeng-v1.xml`
- **Purpose:** Versioned alias for YongFeng model.
- **Key symbols/config:** Wrapper only: `YongFeng-v1 -> YongFeng`, `decode guest='off'`.
- **Dependencies/integration/risk/study:** Depends on `x86_YongFeng.xml` definition (not in this work item); study next should inspect that base file for actual feature contract.

