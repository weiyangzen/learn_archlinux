# Research: sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-noTSX.xml

Source group: `group-029599-f52a8ebcdc77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Ampere-1.xml`
- **Purpose + key config:** Defines ARM CPU model `Ampere-1` with vendor `Ampere` and `pvr=0xac3`.
- **Dependencies + integration role:** Consumed via `index.xml` ARM group and installed via `meson.build`; used for host-model/compat matching in libvirt CPU map.
- **Risks + study notes:** Incorrect PVR/vendor pairing can mis-detect hosts; verify against kernel MIDR/PVR reporting.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Ampere-1a.xml`
- **Purpose + key config:** Defines `Ampere-1a` with vendor `Ampere`, `pvr=0xac4`.
- **Dependencies + integration role:** Included by ARM Ampere group in `index.xml`; packaged by `cpumap_data`.
- **Risks + study notes:** Very close to `Ampere-1`; keep variant boundaries explicit to avoid migration/baseline drift.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_FT-2000plus.xml`
- **Purpose + key config:** Defines Phytium `FT-2000+` model (`pvr=0x662`).
- **Dependencies + integration role:** Referenced by Phytium ARM group in `index.xml`.
- **Risks + study notes:** Naming contains `+`; ensure callers use exact model string.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Falkor.xml`
- **Purpose + key config:** Defines Qualcomm `Falkor` (`pvr=0xc00`).
- **Dependencies + integration role:** Included under Qualcomm ARM models in `index.xml`.
- **Risks + study notes:** Single-PVR model; revisions outside this value need separate map entries.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Kunpeng-920.xml`
- **Purpose + key config:** Defines HiSilicon `Kunpeng-920` (`pvr=0xd01`).
- **Dependencies + integration role:** Pulled into ARM Hisilicon group in `index.xml`.
- **Risks + study notes:** Vendor string must stay aligned with `arm_vendors.xml` naming.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Neoverse-N1.xml`
- **Purpose + key config:** ARM `Neoverse-N1` model (`pvr=0xd0c`).
- **Dependencies + integration role:** Core ARM-based model entry in index ARM group.
- **Risks + study notes:** Common cloud baseline; PVR mistakes have broad compatibility impact.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Neoverse-N2.xml`
- **Purpose + key config:** ARM `Neoverse-N2` (`pvr=0xd49`).
- **Dependencies + integration role:** Included in ARM-based CPU models list.
- **Risks + study notes:** Keep separated from V-series; feature expectations differ by microarchitecture.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Neoverse-V1.xml`
- **Purpose + key config:** ARM `Neoverse-V1` (`pvr=0xd40`).
- **Dependencies + integration role:** Indexed as ARM-based model.
- **Risks + study notes:** High-performance core class; avoid accidental aliasing to N-series.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Neoverse-V2.xml`
- **Purpose + key config:** ARM `Neoverse-V2` (`pvr=0xd4f`).
- **Dependencies + integration role:** Registered in ARM group for model selection.
- **Risks + study notes:** Newer PVR range; verify QEMU/libvirt support parity when adding related features.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_Tengyun-S2500.xml`
- **Purpose + key config:** Defines Phytium `Tengyun-S2500` (`pvr=0x663`).
- **Dependencies + integration role:** Included in Phytium ARM group.
- **Risks + study notes:** Adjacent to FT-2000+ (`0x662`); easy to misclassify without strict PVR checks.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_ThunderX299xx.xml`
- **Purpose + key config:** Defines Cavium `ThunderX2 99xx` (`pvr=0x0af`).
- **Dependencies + integration role:** Included in Cavium ARM group in index.
- **Risks + study notes:** Model name includes space; downstream consumers must handle exact string.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_a64fx.xml`
- **Purpose + key config:** Defines Fujitsu `a64fx` (`pvr=0x001`).
- **Dependencies + integration role:** Included in Fujitsu ARM group.
- **Risks + study notes:** Low numeric PVR; ensure parsers treat it as hex value, not padded-decimal artifact.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_cortex-a53.xml`
- **Purpose + key config:** Defines ARM `cortex-a53` (`pvr=0xd03`).
- **Dependencies + integration role:** ARM baseline model in index.
- **Risks + study notes:** Often used as compatibility floor; changing semantics can break broad guest portability.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_cortex-a57.xml`
- **Purpose + key config:** Defines `cortex-a57` (`pvr=0xd07`).
- **Dependencies + integration role:** Included under ARM-based models.
- **Risks + study notes:** Keep this generation distinct from A72/N-series in policy docs/tests.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_cortex-a72.xml`
- **Purpose + key config:** Defines `cortex-a72` (`pvr=0xd08`).
- **Dependencies + integration role:** Part of ARM generic model set.
- **Risks + study notes:** Adjacent to A57/A53 compatibility expectations; validate baseline ordering externally.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_features.xml`
- **Purpose + key config:** Declares ARM feature vocabulary: `sve`, explicit SVE vector-length flags (`sve128`…`sve2048`), and `pauth`.
- **Dependencies + integration role:** Referenced by ARM arch in `index.xml`; consumed by CPU feature validation logic.
- **Risks + study notes:** Feature names are ABI-facing; renames/removals break domain XML compatibility.

### `sources/virtualization-containers/libvirt/src/cpu_map/arm_vendors.xml`
- **Purpose + key config:** Canonical ARM implementer/vendor table (name -> numeric `value` like ARM `0x41`, Ampere `0xc0`).
- **Dependencies + integration role:** Shared by ARM model XMLs through `index.xml`.
- **Risks + study notes:** Vendor value errors can invalidate all dependent model matches.

### `sources/virtualization-containers/libvirt/src/cpu_map/index.xml`
- **Purpose + key config:** Master CPU-map registry by architecture; includes vendor/feature files and per-vendor model groups.
- **Dependencies + integration role:** Central integration point for all `cpu_map/*.xml`; drives discoverability and loading order.
- **Risks + study notes:** Missing include means model exists on disk but is effectively invisible; keep synchronized with `meson.build`.

### `sources/virtualization-containers/libvirt/src/cpu_map/libcpuinfo_aliases.xml`
- **Purpose + key config:** External alias map so libcpuinfo feature names translate to libvirt naming (e.g., `pclmulqdq` -> `pclmuldq`).
- **Dependencies + integration role:** Installed into libcpuinfo alias dir by distro/integration, not directly by libvirt parser.
- **Risks + study notes:** Alias drift causes false unknown-feature mismatches across tooling.

### `sources/virtualization-containers/libvirt/src/cpu_map/meson.build`
- **Purpose + key config:** Build/install manifest (`cpumap_data`) listing all CPU map XML artifacts.
- **Dependencies + integration role:** Controls what gets installed under `pkgdatadir/cpu_map`; must mirror `index.xml` references.
- **Risks + study notes:** File omitted here but present in source/index leads to runtime missing data in installed packages.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWER10.xml`
- **Purpose + key config:** Defines ppc64 `POWER10` model with IBM vendor and masked PVR (`0x00800000`, mask `0xffff0000`).
- **Dependencies + integration role:** Included in ppc64 IBM group in index.
- **Risks + study notes:** Mask-based matching broadens revision support; wrong mask can over/under-match silicon.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWER11.xml`
- **Purpose + key config:** Defines `POWER11` (`pvr=0x00820000`, masked).
- **Dependencies + integration role:** ppc64 IBM lineup via index include.
- **Risks + study notes:** New-generation placeholder; validate against emulator support before using as guest baseline.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWER6.xml`
- **Purpose + key config:** Defines `POWER6` with masked PVR.
- **Dependencies + integration role:** Legacy IBM model entry.
- **Risks + study notes:** Older generation; useful for migration compatibility tests across long-lived estates.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWER7.xml`
- **Purpose + key config:** Defines `POWER7` with two PVR values (multi-stepping support).
- **Dependencies + integration role:** Shared model name spans multiple hardware IDs.
- **Risks + study notes:** Multi-PVR models need careful regression tests for edge stepping behavior.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWER8.xml`
- **Purpose + key config:** Defines `POWER8` with three masked PVR values.
- **Dependencies + integration role:** Consolidates multiple revisions under one libvirt model.
- **Risks + study notes:** Broad grouping can hide feature subtleties between steppings.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWER9.xml`
- **Purpose + key config:** Defines `POWER9` single masked PVR.
- **Dependencies + integration role:** ppc64 IBM model selection.
- **Risks + study notes:** If later steppings diverge, new entries may be needed rather than widening mask.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWERPC_e5500.xml`
- **Purpose + key config:** Defines Freescale `POWERPC_e5500` masked PVR.
- **Dependencies + integration role:** Included under Freescale-based ppc64 group.
- **Risks + study notes:** Non-IBM line; ensure grouping logic remains vendor-accurate.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_POWERPC_e6500.xml`
- **Purpose + key config:** Defines Freescale `POWERPC_e6500` masked PVR.
- **Dependencies + integration role:** Freescale ppc64 model mapping.
- **Risks + study notes:** XML indentation anomaly is cosmetic; functionally still valid.

### `sources/virtualization-containers/libvirt/src/cpu_map/ppc64_vendors.xml`
- **Purpose + key config:** Minimal ppc64 vendor registry (`IBM`, `Freescale`).
- **Dependencies + integration role:** Shared vendor dictionary for all ppc64 model files.
- **Risks + study notes:** Small file but central for vendor name validation consistency.

### `sources/virtualization-containers/libvirt/src/cpu_map/sync_qemu_features_i386.py`
- **Purpose + key config:** Generator syncing `x86_features.xml` from QEMU (or optional libcpuinfo), with aliasing, ignored features, and non-migratable tags.
- **Dependencies + integration role:** Depends on QEMU headers/`target/i386/cpu.c`, optional `pycpuinfo`; outputs authoritative feature map consumed by many x86 model XMLs.
- **Risks + study notes:** Parser is format-sensitive (QEMU source layout); alias and ignore lists are high-risk maintenance hotspots for silent semantic drift.

### `sources/virtualization-containers/libvirt/src/cpu_map/sync_qemu_models_i386.py`
- **Purpose + key config:** Parses QEMU `builtin_x86_defs[]`, translates vendors/features, emits new `x86_*.xml` models, and updates `index.xml` + `meson.build`.
- **Dependencies + integration role:** Uses `lxml` + `lark`; tightly coupled to QEMU C syntax and libvirt naming conventions.
- **Risks + study notes:** Auto-generation must preserve “do not mutate released models”; unknown feature warnings are critical review signals.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_486-v1.xml`
- **Purpose + key config:** Versioned alias `486-v1` pointing to base model `486`; decode host on/guest off.
- **Dependencies + integration role:** Migration-friendly stable alias layer over base model.
- **Risks + study notes:** Alias indirection is intentional ABI contract; avoid repointing once released.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_486.xml`
- **Purpose + key config:** Minimal legacy `486` feature set (`fpu`, `pse`, `vme`) with partial compat check.
- **Dependencies + integration role:** Generic x86 compatibility floor in index generic group.
- **Risks + study notes:** Legacy baseline; unexpected feature additions would break historical semantics.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-IBRS.xml`
- **Purpose + key config:** Broadwell profile with TSX (`hle`,`rtm`) and mitigation flag `spec-ctrl`; rich VMX feature exposure.
- **Dependencies + integration role:** Intel model used for secure-compatible baselines and migration tiers.
- **Risks + study notes:** Mixing TSX and mitigation flags has security/perf tradeoffs; keep variant naming strict.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-noTSX-IBRS.xml`
- **Purpose + key config:** Broadwell with IBRS but without TSX (`hle/rtm` absent).
- **Dependencies + integration role:** Safer migration target where TSX is disabled.
- **Risks + study notes:** Easy to confuse with `Broadwell-IBRS`; compare TSX bits during audits.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-noTSX.xml`
- **Purpose + key config:** Broadwell without TSX and without explicit `spec-ctrl`.
- **Dependencies + integration role:** Intermediate compatibility model used by `Broadwell-v2`.
- **Risks + study notes:** Security posture differs from IBRS variants; select intentionally per fleet policy.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-v1.xml`
- **Purpose + key config:** Alias wrapper `Broadwell-v1` -> `Broadwell`.
- **Dependencies + integration role:** Version-stable naming for migration contracts.
- **Risks + study notes:** Repointing would be ABI-breaking for existing VM definitions.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-v2.xml`
- **Purpose + key config:** Alias `Broadwell-v2` -> `Broadwell-noTSX`.
- **Dependencies + integration role:** Encodes TSX-disabled progression.
- **Risks + study notes:** Variant ordering documents security/compat evolution; preserve chronology.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-v3.xml`
- **Purpose + key config:** Alias `Broadwell-v3` -> `Broadwell-IBRS`.
- **Dependencies + integration role:** Version pin for mitigation-enabled Broadwell.
- **Risks + study notes:** Ensure orchestration layers pick right version for mitigation requirements.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell-v4.xml`
- **Purpose + key config:** Alias `Broadwell-v4` -> `Broadwell-noTSX-IBRS`.
- **Dependencies + integration role:** Combines TSX-off + IBRS in versioned form.
- **Risks + study notes:** Most conservative Broadwell variant; useful default in mixed-security environments.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Broadwell.xml`
- **Purpose + key config:** Baseline Broadwell model with TSX and extensive VMX capabilities.
- **Dependencies + integration role:** Base for Broadwell version chain (`v1..v4`).
- **Risks + study notes:** Compare directly with noTSX/IBRS variants when diagnosing migration incompatibility.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-noTSX.xml`
- **Purpose + key config:** Cascade Lake Server, TSX-disabled (`mpx removed='yes'`, no RTM/HLE), with `spec-ctrl/ssbd` and many VMX bits.
- **Dependencies + integration role:** Maps to post-TSX mitigation baseline for servers.
- **Risks + study notes:** Includes `vmx-xsaves added='yes'`; virtualization feature drift across variants is high-risk.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-v1.xml`
- **Purpose + key config:** Alias `v1` -> `Cascadelake-Server`.
- **Dependencies + integration role:** Stable first-version indirection.
- **Risks + study notes:** Keep immutable once published.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-v2.xml`
- **Purpose + key config:** Explicit full v2 definition adding mitigations (`arch-capabilities`, `ibrs-all`, `rdctl-no`, etc.) and curated VMX set.
- **Dependencies + integration role:** Non-alias version pin when feature set materially changes.
- **Risks + study notes:** Not all VMX bits mirror older “added=yes” style models; audit diff carefully in compatibility debugging.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-v3.xml`
- **Purpose + key config:** Alias `v3` -> `Cascadelake-Server-noTSX`.
- **Dependencies + integration role:** Encodes noTSX branch as a version.
- **Risks + study notes:** Version number alone does not imply superset; always inspect referenced base.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-v4.xml`
- **Purpose + key config:** Full v4 model similar to v2 but TSX-disabled posture.
- **Dependencies + integration role:** Concrete version target for migration without TSX.
- **Risks + study notes:** Small feature deltas vs v2/v5 (notably XSAVES) are operationally important.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server-v5.xml`
- **Purpose + key config:** Full v5 adds `vmx-xsaves` + `xsaves` versus v4.
- **Dependencies + integration role:** Latest Cascade Lake version in this set.
- **Risks + study notes:** XSAVE-state changes can affect live migration CPU compatibility checks.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cascadelake-Server.xml`
- **Purpose + key config:** Base Cascade Lake Server model with AVX-512, mitigation flags, and VMX capability block.
- **Dependencies + integration role:** Parent for v1 alias and reference point for later explicit versions.
- **Risks + study notes:** Contains `mpx removed='yes'`; removal markers are semantically significant and must be preserved.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_ClearwaterForest-v1.xml`
- **Purpose + key config:** Alias `ClearwaterForest-v1` -> `ClearwaterForest`.
- **Dependencies + integration role:** Version indirection for initial release.
- **Risks + study notes:** Alias stability is part of migration ABI.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_ClearwaterForest-v2.xml`
- **Purpose + key config:** Explicit modern Intel server profile: AVX/AVX512/AMX-adjacent era mitigations, CET (`cet-ibt`,`cet-ss`), VMX CET save/load.
- **Dependencies + integration role:** Concrete v2 baseline beyond plain alias model.
- **Risks + study notes:** Very dense mitigation matrix; missing one flag can break strict host-model matching.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_ClearwaterForest-v3.xml`
- **Purpose + key config:** Evolves v2 by adding items like `its-no`; keeps CET and broad mitigation set.
- **Dependencies + integration role:** Newer explicit version for tightened security disclosures.
- **Risks + study notes:** Security flags are fast-moving; maintain changelog-level diff docs for operators.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_ClearwaterForest.xml`
- **Purpose + key config:** Base ClearwaterForest model (large feature set, VMX-heavy, no CET in this base file).
- **Dependencies + integration role:** Parent for v1 alias and comparison baseline for v2/v3 expansions.
- **Risks + study notes:** Base vs versioned files are not always monotonic supersets; treat each as independent contract.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Conroe-v1.xml`
- **Purpose + key config:** Alias `Conroe-v1` -> `Conroe`.
- **Dependencies + integration role:** Historical version wrapper.
- **Risks + study notes:** Mostly legacy but still relevant for old guest compatibility tests.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Conroe.xml`
- **Purpose + key config:** Early Intel x86 model with minimal SSE/VMX-era capabilities.
- **Dependencies + integration role:** Older Intel baseline in index Intel group.
- **Risks + study notes:** Useful control specimen when comparing modern VMX feature growth.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cooperlake-v1.xml`
- **Purpose + key config:** Alias `Cooperlake-v1` -> `Cooperlake`.
- **Dependencies + integration role:** Stable naming for initial Cooper Lake release.
- **Risks + study notes:** Maintain immutable alias mapping.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cooperlake-v2.xml`
- **Purpose + key config:** Explicit v2 with added capabilities (e.g., `xsaves`, `vmx-xsaves`) over base profile.
- **Dependencies + integration role:** Updated migration target for later hosts.
- **Risks + study notes:** XSAVE/VMX additions can invalidate migration to older nodes.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Cooperlake.xml`
- **Purpose + key config:** Cooper Lake base: AVX-512 + BF16 + mitigation features + broad VMX.
- **Dependencies + integration role:** Parent profile for Cooperlake-v1 and reference for v2 diff.
- **Risks + study notes:** Contains many security flags; verify guest policy alignment (performance vs mitigation).

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Denverton-v1.xml`
- **Purpose + key config:** Alias `Denverton-v1` -> `Denverton`.
- **Dependencies + integration role:** First-version indirection.
- **Risks + study notes:** Alias-only, but still part of CPU ABI surface.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Denverton-v2.xml`
- **Purpose + key config:** Explicit v2 removes `mpx` and carries mitigation/security flags.
- **Dependencies + integration role:** Updated Intel Atom/server-lite compatibility target.
- **Risks + study notes:** Feature removal (`mpx`) can surprise workloads expecting legacy behavior.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Denverton-v3.xml`
- **Purpose + key config:** v3 extends v2 with `vmx-xsaves`/`xsaves`.
- **Dependencies + integration role:** Later migration tier for hosts exposing extended XSAVE.
- **Risks + study notes:** Live migration across v2/v3 fleets requires careful CPU baseline pinning.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Denverton.xml`
- **Purpose + key config:** Base Denverton model includes `mpx` and rich VMX list.
- **Dependencies + integration role:** Parent for version evolution in v1/v2/v3.
- **Risks + study notes:** Base includes features later removed in versions; do not assume linear supersets.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Dhyana-v1.xml`
- **Purpose + key config:** Alias `Dhyana-v1` -> `Dhyana`.
- **Dependencies + integration role:** Versioned wrapper for Hygon baseline.
- **Risks + study notes:** Minimal file; correctness depends entirely on base model stability.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Dhyana-v2.xml`
- **Purpose + key config:** Explicit Hygon v2 with AMD-like SVM feature stack and extended xsave set.
- **Dependencies + integration role:** Vendor-specific evolved profile for newer hypervisors/hosts.
- **Risks + study notes:** Hygon/AMD naming overlap (`fxsr_opt`, `nrip-save`) can cause alias confusion.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_Dhyana.xml`
- **Purpose + key config:** Base Hygon Dhyana with core AMD-like features and `monitor removed='yes'`.
- **Dependencies + integration role:** Foundation model for Hygon group in index.
- **Risks + study notes:** Removed-feature markers are significant for compatibility reasoning.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_DiamondRapids-v1.xml`
- **Purpose + key config:** Alias `DiamondRapids-v1` -> `DiamondRapids`.
- **Dependencies + integration role:** Version pin for newest Intel family baseline.
- **Risks + study notes:** As first alias of a cutting-edge model, expect rapid follow-up versions.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_DiamondRapids.xml`
- **Purpose + key config:** Extremely feature-rich next-gen Intel model: AVX10, APX, AMX aliases, FRED, advanced VMX and many mitigation flags.
- **Dependencies + integration role:** High-end baseline for future Intel CPU exposure and migration contracts.
- **Risks + study notes:** Highest churn risk; validate against QEMU feature parser and x86_features definitions on every sync.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Genoa-v1.xml`
- **Purpose + key config:** Alias `EPYC-Genoa-v1` -> `EPYC-Genoa`.
- **Dependencies + integration role:** Initial Genoa version wrapper.
- **Risks + study notes:** Alias stability required for long-lived VM definitions.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Genoa-v2.xml`
- **Purpose + key config:** Explicit Genoa v2 adds advanced AMD virtualization/mitigation flags (`flushbyasid`, `perfmon-v2`, `succor`, etc.).
- **Dependencies + integration role:** Newer AMD server migration target beyond base Genoa.
- **Risks + study notes:** Large delta from base; confirm host cluster homogeneity before adoption.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Genoa.xml`
- **Purpose + key config:** Base Genoa model: AVX-512 generation AMD profile with broad security/virtualization support.
- **Dependencies + integration role:** Parent for Genoa version chain.
- **Risks + study notes:** Missing some v2-only ops/mitigations; ensure right version is selected for security policy.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-IBPB.xml`
- **Purpose + key config:** EPYC variant that explicitly includes `ibpb` mitigation atop first-gen EPYC-like set.
- **Dependencies + integration role:** Transitional model used by `EPYC-v2` alias.
- **Risks + study notes:** Easy to confuse with plain `EPYC`; mitigation-sensitive workloads should prefer explicit variant.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Milan-v1.xml`
- **Purpose + key config:** Alias `EPYC-Milan-v1` -> `EPYC-Milan`.
- **Dependencies + integration role:** Stable Milan entrypoint.
- **Risks + study notes:** Alias-only but critical for migration ABI continuity.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Milan-v2.xml`
- **Purpose + key config:** Expanded Milan profile with additional mitigations (`amd-psfd`, `pku`, `xsaveerptr`, etc.).
- **Dependencies + integration role:** Explicit second-gen Milan compatibility tier.
- **Risks + study notes:** Diff vs base includes security and perf-sensitive flags; baseline selection should be policy-driven.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Milan-v3.xml`
- **Purpose + key config:** Further Milan expansion including AMD virtualization details (`vmcb-clean`, `tsc-scale`, `succor`, etc.).
- **Dependencies + integration role:** Latest Milan tier in this manifest.
- **Risks + study notes:** Adds migration constraints if mixed with earlier Milan versions.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Milan.xml`
- **Purpose + key config:** Base Milan model with mainstream Zen3-era AMD features.
- **Dependencies + integration role:** Parent baseline for v1 and reference for v2/v3 feature growth.
- **Risks + study notes:** Base intentionally conservative relative to v2/v3; do not assume newest mitigations present.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Rome-v1.xml`
- **Purpose + key config:** Alias `EPYC-Rome-v1` -> `EPYC-Rome`.
- **Dependencies + integration role:** Initial Rome version wrapper.
- **Risks + study notes:** Maintain immutable alias semantics.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Rome-v2.xml`
- **Purpose + key config:** Explicit v2 adds mitigation-related and capability flags beyond base Rome.
- **Dependencies + integration role:** Migration target for more capable Rome hosts.
- **Risks + study notes:** Compare against v3/v4/v5 before rollout; not all versions are strict supersets.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Rome-v3.xml`
- **Purpose + key config:** Similar explicit Rome profile retaining extended xsave path (`xsaves` present).
- **Dependencies + integration role:** Another compatibility cut for operational pinning.
- **Risks + study notes:** Very similar files increase copy/paste drift risk; automated diff checks are useful.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Rome-v4.xml`
- **Purpose + key config:** Rome variant without `xsaves` entry at end (notably differs from v3).
- **Dependencies + integration role:** Version used where `xsaves` exposure is undesirable/unavailable.
- **Risks + study notes:** Small single-feature deltas can block migration; monitor with strict CPU compare tooling.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Rome-v5.xml`
- **Purpose + key config:** Rome v5 introduces richer AMD virt flags (`flushbyasid`, `pause-filter`, `vmcb-clean`, etc.) while remaining no-`xsaves`.
- **Dependencies + integration role:** Highest Rome tier in this set.
- **Risks + study notes:** Feature mix departs significantly from older Rome versions; cluster pinning is required.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Rome.xml`
- **Purpose + key config:** Base Rome model with conservative Zen2-era AMD feature set.
- **Dependencies + integration role:** Parent for Rome v1 and baseline reference for later variants.
- **Risks + study notes:** Missing newer mitigations/virt knobs by design; choose version according to host parity.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Turin-v1.xml`
- **Purpose + key config:** Alias `EPYC-Turin-v1` -> `EPYC-Turin`.
- **Dependencies + integration role:** First Turin version anchor.
- **Risks + study notes:** Keep fixed as compatibility contract for early Turin deployments.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-Turin.xml`
- **Purpose + key config:** Next-gen AMD model with AVX-512-era plus AVX-VNNI, advanced mitigations, and expanded virtualization flags.
- **Dependencies + integration role:** New AMD top-tier profile in index/meson.
- **Risks + study notes:** Rapidly evolving ISA area; cross-check with QEMU support before enabling as default.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-v1.xml`
- **Purpose + key config:** Alias `EPYC-v1` -> `EPYC`.
- **Dependencies + integration role:** Stable label for original EPYC baseline.
- **Risks + study notes:** Legacy but widely referenced in existing domain XMLs.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-v2.xml`
- **Purpose + key config:** Alias `EPYC-v2` -> `EPYC-IBPB`.
- **Dependencies + integration role:** Encodes mitigation-enhanced EPYC path.
- **Risks + study notes:** Alias target difference is security-relevant.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-v3.xml`
- **Purpose + key config:** Explicit EPYC v3 adds `xsaves` + some extended feature choices over older EPYC forms.
- **Dependencies + integration role:** Later version tier without changing model family name.
- **Risks + study notes:** Similar to v4; small diffs require careful migration compatibility checks.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-v4.xml`
- **Purpose + key config:** EPYC v4 explicit profile very close to v3.
- **Dependencies + integration role:** Additional version slot for compatibility pinning.
- **Risks + study notes:** Low-visibility differences can still affect strict CPU comparators.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC-v5.xml`
- **Purpose + key config:** EPYC v5 introduces expanded AMD virt flags (`flushbyasid`, `lbrv`, `pause-filter`, `vmcb-clean`, etc.).
- **Dependencies + integration role:** Most featureful EPYC-v* entry in this block.
- **Risks + study notes:** Host support variance is likely; avoid auto-upgrading guest CPU model version blindly.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_EPYC.xml`
- **Purpose + key config:** Base first-gen EPYC model, includes `monitor removed='yes'` and core Zen-era features.
- **Dependencies + integration role:** Anchor for EPYC-v1 and EPYC lineage.
- **Risks + study notes:** Old baseline may be required for long-term migration compatibility.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_GraniteRapids-v1.xml`
- **Purpose + key config:** Alias `GraniteRapids-v1` -> `GraniteRapids`.
- **Dependencies + integration role:** Initial versioned name indirection.
- **Risks + study notes:** Alias is stable contract despite rapid upstream ISA evolution.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_GraniteRapids-v2.xml`
- **Purpose + key config:** Explicit v2 adds AVX10 sub-level flags (`avx10-128/256/512`) and extended mitigations.
- **Dependencies + integration role:** Newer Granite Rapids compatibility tier beyond base.
- **Risks + study notes:** AVX10 granularity introduces scheduler/baseline complexity in mixed clusters.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_GraniteRapids-v3.xml`
- **Purpose + key config:** Similar to v2, curated feature set without CET flags in this file.
- **Dependencies + integration role:** Additional pinning point for environments not exposing all v2/v4 features.
- **Risks + study notes:** Near-duplicate versions increase maintenance and human diff error risk.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_GraniteRapids-v4.xml`
- **Purpose + key config:** v4 adds CET (`cet-ibt`, `cet-ss`) and VMX CET save/load on top of Granite Rapids stack.
- **Dependencies + integration role:** Security-hardened Granite Rapids version.
- **Risks + study notes:** CET exposure can change guest kernel/userspace behavior; validate before migration rollout.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_GraniteRapids-v5.xml`
- **Purpose + key config:** v5 includes `its-no` and retains CET/AVX10-era feature breadth.
- **Dependencies + integration role:** Latest Granite Rapids version in this manifest.
- **Risks + study notes:** Security-disclosure flags (`its-no`) are subtle but policy-critical; keep documentation explicit.

### `sources/virtualization-containers/libvirt/src/cpu_map/x86_GraniteRapids.xml`
- **Purpose + key config:** Base Granite Rapids model with AVX-512/AMX generation features and large VMX/mitigation set, but without later AVX10 sub-level flags.
- **Dependencies + integration role:** Parent baseline for GraniteRapids-v1 and reference for v2+ deltas.
- **Risks + study notes:** Fast-moving frontier model; safest workflow is generator sync + deterministic diff review of each versioned file.

