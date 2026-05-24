### `sources/graphics/mesa/src/etnaviv/hwdb/nxp/gc_feature_database.h` (chunk-7debd1f802ef-00005-of-00006, partial)

- **Purpose**
  - This chunk is a large slice of the NXP/Vivante hardware feature database table: per-chip records mapping `(ChipID, ChipRevision, ProductID, EcoID, CustomerID, PatchVersion)` to numeric capability fields (`gcFEATURE_VALUE_*`) and boolean feature/workaround flags (`gcFEATURE_BIT_*`).

- **Important symbols/configuration**
  - Identification keys: `ChipID`, `ChipRevision`, `ProductID`, `EcoID`, `CustomerID`, `PatchVersion`.
  - Capacity/profile fields: e.g. `gcFEATURE_VALUE_ThreadCount`, `NumShaderCores`, `NumPixelPipes`, `VIRTUAL_ADDRESS_BITS`, `PHYSICAL_ADDRESS_BITS`, NN/TP fields like `NNCoreCount`, `VIP_SRAM_SIZE`, `TPEngine_CoreCount`.
  - Boolean capability/workaround switches: very long `gcFEATURE_BIT_*` list, including base GPU features (`REG_*`), pipeline features, and many `*_FIX` errata toggles.
  - Visible entries include `gc7000ULN_v123`, multiple `gc7000L_DEC400` variants, `gc8203_6401_pid0x70`, and `vipnano-si+` variants (customer IDs `0x9f` and `0xa0`).

- **Observed patterns in this chunk**
  - `gc7000ULN_v123`: mostly graphics-centric; NN/TP-related value fields are mostly `0x0`.
  - `gc7000L_DEC400`: repeated near-duplicate records with different `EcoID`; feature bits differ subtly, implying silicon stepping-specific behavior.
  - `gc8203_6401_pid0x70`: much larger shader/local storage profile and more advanced graphics flags.
  - `vipnano-si+`: strong NN/TP profile (`NNCoreCount=0x6`, `VIP_SRAM_SIZE=0x40000`, many NN/TP fix bits enabled), indicating this table also drives NPU/VIP capability gating.

- **Dependencies**
  - This table depends on stable enum/field ordering for `gcFEATURE_VALUE_*` and `gcFEATURE_BIT_*` definitions elsewhere in the same header or companion headers.
  - Runtime consumers in etnaviv/Mesa must match hardware IDs from registers against these entries and then gate features/workarounds accordingly.

- **Integration role**
  - Central hardware policy source for capability exposure and errata handling.
  - Likely used during device init to determine what paths are enabled (format support, compression, cache behavior, NN/TP pipeline options, workaround activation).

- **Risks**
  - Positional initializer fragility: any enum reorder/addition can silently corrupt mapping.
  - High duplication across near-identical chip entries raises drift risk during manual edits.
  - Many flags are similarly named and typo-prone (`...CONFICT...`, `...ALGINE...`), increasing maintenance error risk.
  - Same base chip with multiple steppings/customers means matching precedence/order must be correct or wrong profile may be selected.

- **Study notes**
  - Next pass should diff sibling records (`gc7000L_DEC400` variants, `vipnano-si+` customer variants) to isolate meaningful deltas.
  - Confirm whether this file is generated from a vendor database; if generated, edits should happen at source, not directly here.
  - Cross-check lookup logic to verify tie-break behavior when multiple rows share ChipID/ProductID but differ in `EcoID`/`CustomerID`.
