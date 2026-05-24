# Research: sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-lenovo-ideapad-slim-5-oled.json

Source group: `group-008595-7c150500e32a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/boot/hwids/aa64/msm8998-lenovo-miix-630-81f1.json`
- **Purpose:** DeviceTree HWID map for Lenovo Miix 630 on `msm8998`.
- **Important symbols/config:** `type=devicetree`, `compatible=lenovo,miix-630`, `hwids` has 10 UUIDs.
- **Dependencies/integration:** Consumed by systemd boot HWID matching for aa64 platform identification.
- **Risks/study notes:** Any UUID drift or wrong `compatible` breaks model-specific matching; verify against firmware-reported DT compatible.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc7180-acer-aspire1.json`
- **Purpose:** HWID mapping for Acer Aspire 1 (`sc7180` family).
- **Important symbols/config:** `compatible=acer,aspire1`; 11 UUIDs.
- **Dependencies/integration:** Same JSON schema dependency as other `hwids/aa64` entries.
- **Risks/study notes:** One UUID (`7c107a7f-...`) appears in later Acer files too; check whether shared component/platform ID is intentional.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8180x-lenovo-flex-5g-81xe.json`
- **Purpose:** Lenovo Yoga/Flex 5G variant mapping (`81XE` SKU).
- **Important symbols/config:** `name=LENOVO Yoga 5G 14Q8CX05`, `compatible=lenovo,flex-5g`, 11 UUIDs.
- **Dependencies/integration:** Used to map SKU-specific identifiers to one DT compatible.
- **Risks/study notes:** Shares `compatible` with another Flex file; SKU split depends entirely on UUID sets.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8180x-lenovo-flex-5g-82ak.json`
- **Purpose:** Lenovo Flex 5G variant mapping (`82AK` SKU).
- **Important symbols/config:** `compatible=lenovo,flex-5g`, 11 UUIDs.
- **Dependencies/integration:** Parallel entry to `81xe`; consumer likely matches first/any UUID hit.
- **Risks/study notes:** Duplicate or misplaced UUIDs between `81xe`/`82ak` would blur SKU distinction.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8280xp-huawei-gaokun3.json`
- **Purpose:** Huawei MateBook E (`gaokun3`) mapping.
- **Important symbols/config:** `compatible=huawei,gaokun3`; 13 UUIDs.
- **Dependencies/integration:** Feeds DT-based hardware identification for sc8280xp systems.
- **Risks/study notes:** Larger UUID set suggests many revisions; keep list normalized and deduplicated.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8280xp-lenovo-thinkpad-x13s-21bx.json`
- **Purpose:** ThinkPad X13s Gen 1 SKU `21BX`.
- **Important symbols/config:** `compatible=lenovo,thinkpad-x13s`; 11 UUIDs.
- **Dependencies/integration:** One of multiple files for same model/compatible.
- **Risks/study notes:** Cross-SKU overlap could cause ambiguous mapping if UUID reuse is accidental.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8280xp-lenovo-thinkpad-x13s-21by.json`
- **Purpose:** ThinkPad X13s Gen 1 SKU `21BY`.
- **Important symbols/config:** Same `compatible` as other X13s files; 11 UUIDs.
- **Dependencies/integration:** Works with sibling X13s JSONs to cover regional/manufacturing variants.
- **Risks/study notes:** Ensure no transposed UUIDs across `21bx`/`21by`.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8280xp-lenovo-thinkpad-x13s-4810.json`
- **Purpose:** ThinkPad X13s Gen 1 SKU `4810`.
- **Important symbols/config:** `compatible=lenovo,thinkpad-x13s`; 13 UUIDs.
- **Dependencies/integration:** Extends X13s coverage with additional IDs.
- **Risks/study notes:** Different cardinality vs other X13s entries suggests broader OEM batch coverage; review source of extra UUIDs.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8280xp-microsoft-blackrock.json`
- **Purpose:** Microsoft Surface (`blackrock`) mapping.
- **Important symbols/config:** `compatible=microsoft,blackrock`; 11 UUIDs.
- **Dependencies/integration:** Surface-specific DT selector for sc8280xp generation.
- **Risks/study notes:** Generic `name` (“Surface”) relies on `compatible` for specificity.

### `sources/base-system/systemd/src/boot/hwids/aa64/sc8280xp-microsoft-surface-pro-9-5G.json`
- **Purpose:** Surface Pro 9 5G line mapping.
- **Important symbols/config:** `compatible=microsoft,arcata`; 11 UUIDs.
- **Dependencies/integration:** Distinguishes this model from other Surface files by DT compatible.
- **Risks/study notes:** Name is generic; avoid conflating with `blackrock`/other Surface compatibles.

### `sources/base-system/systemd/src/boot/hwids/aa64/sdm850-lenovo-yoga-c630.json`
- **Purpose:** Lenovo Yoga C630 ARM mapping.
- **Important symbols/config:** `compatible=lenovo,yoga-c630`; 11 UUIDs.
- **Dependencies/integration:** Legacy Snapdragon generation support in same schema.
- **Risks/study notes:** Older platform file should still follow current parser schema; validate no historical format drift.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e001de-devkit.json`
- **Purpose:** Qualcomm devkit mapping (`x1e001de`).
- **Important symbols/config:** `compatible=qcom,x1e001de-devkit`; 6 UUIDs.
- **Dependencies/integration:** Reference/dev hardware entry for early bring-up.
- **Risks/study notes:** UUID `4bb05d50-...` also appears in `x1e80100-crd`; confirm whether shared board lineage is intentional.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e78100-acer-sfa14-11.json`
- **Purpose:** Acer Swift 14 Go Pro AI (`x1e78100`) mapping.
- **Important symbols/config:** `compatible=acer,swift-sfa14-11`; 13 listed UUIDs.
- **Dependencies/integration:** Production laptop mapping for this SoC family.
- **Risks/study notes:** Contains an in-file duplicate UUID (`3e7aed1f-...` repeated); dedupe check recommended.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e78100-lenovo-thinkpad-t14s-lcd.json`
- **Purpose:** ThinkPad T14s Gen 6 LCD-specific variant.
- **Important symbols/config:** `compatible=lenovo,thinkpad-t14s-lcd`; 9 UUIDs.
- **Dependencies/integration:** Separates panel variant under dedicated compatible.
- **Risks/study notes:** Must stay consistent with broader `t14s` file that also points to LCD compatible.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e78100-lenovo-thinkpad-t14s-oled.json`
- **Purpose:** ThinkPad T14s Gen 6 OLED variant mapping.
- **Important symbols/config:** `compatible=lenovo,thinkpad-t14s-oled`; 6 UUIDs.
- **Dependencies/integration:** Explicit split by display configuration.
- **Risks/study notes:** Small UUID set may under-cover future OLED revisions.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e78100-lenovo-thinkpad-t14s.json`
- **Purpose:** General ThinkPad T14s Gen 6 mapping.
- **Important symbols/config:** `compatible=lenovo,thinkpad-t14s-lcd`; 26 UUIDs (largest in this group).
- **Dependencies/integration:** Acts like umbrella entry for many T14s LCD-identifying units.
- **Risks/study notes:** Overlaps conceptually with `...t14s-lcd.json`; potential maintenance duplication/conflict.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e78100-medion-sprchrgd-14s1-elite.json`
- **Purpose:** Medion SPRCHRGD model mapping.
- **Important symbols/config:** `compatible=medion,sprchrgd14s1`; 13 UUIDs.
- **Dependencies/integration:** Adds non-tier-1 OEM coverage under same aa64 mechanism.
- **Risks/study notes:** Unusual product naming; verify `compatible` string exactly matches DT source.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-asus-vivobook-s15.json`
- **Purpose:** ASUS Vivobook S 15 (`x1e80100`) mapping.
- **Important symbols/config:** `compatible=asus,vivobook-s15`; 13 UUIDs.
- **Dependencies/integration:** Mainline OEM laptop mapping for this SoC tier.
- **Risks/study notes:** Similar model appears again for `x1p42100` with different compatible; avoid cross-generation mixups.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-asus-zenbook-a14-oled.json`
- **Purpose:** ASUS Zenbook A14 OLED variant.
- **Important symbols/config:** `compatible=asus,zenbook-a14-ux3407qa-oled`; only 2 UUIDs.
- **Dependencies/integration:** Narrow variant file keyed by panel/SKU.
- **Risks/study notes:** Very small list is fragile; likely needs frequent updates as shipments expand.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-asus-zenbook-a14.json`
- **Purpose:** ASUS Zenbook A14 non-OLED/base variant mapping.
- **Important symbols/config:** `compatible=asus,zenbook-a14-ux3407ra`; 13 UUIDs.
- **Dependencies/integration:** Companion to OLED file for same product line.
- **Risks/study notes:** Shares UUID `24652d54-...` with x1p42100 ASUS files; verify this is expected shared identity layer.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-crd.json`
- **Purpose:** Qualcomm customer/reference design (`crd`) mapping.
- **Important symbols/config:** `compatible=qcom,x1e80100-crd`; 9 UUIDs.
- **Dependencies/integration:** Baseline reference board support, often used during enablement.
- **Risks/study notes:** Contains UUID `4bb05d50-...` also present in `x1e001de-devkit`; potential intentional carry-over or potential collision.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-dell-inspiron-14-plus-7441.json`
- **Purpose:** Dell Inspiron 14 Plus 7441 mapping.
- **Important symbols/config:** `compatible=dell,inspiron-14-plus-7441`; 13 UUIDs.
- **Dependencies/integration:** OEM-specific identification in x1e80100 family.
- **Risks/study notes:** Brand-level `name` is generic (“Inspiron”); rely on compatible for precision.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-dell-latitude-7455.json`
- **Purpose:** Dell Latitude 7455 mapping.
- **Important symbols/config:** `compatible=dell,latitude-7455`; 10 UUIDs.
- **Dependencies/integration:** Enterprise SKU coverage under same parser path.
- **Risks/study notes:** Fewer UUIDs than neighboring Dell files; watch for under-coverage of regional submodels.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-dell-xps13-9345.json`
- **Purpose:** Dell XPS 13 9345 mapping.
- **Important symbols/config:** `compatible=dell,xps13-9345`; 11 UUIDs.
- **Dependencies/integration:** Premium line support on x1e80100.
- **Risks/study notes:** Similar Dell naming patterns increase risk of copy/paste UUID placement errors.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-hp-elitebook-ultra-g1q.json`
- **Purpose:** HP EliteBook Ultra G1q mapping.
- **Important symbols/config:** `compatible=hp,elitebook-ultra-g1q`; 13 UUIDs.
- **Dependencies/integration:** HP enterprise model identification.
- **Risks/study notes:** Long `name` includes vendor code (`103C_5336AN`); likely sourced from firmware strings, keep exact.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-hp-omnibook-x14.json`
- **Purpose:** HP OmniBook X14 mapping (x1e80100 generation).
- **Important symbols/config:** `compatible=hp,omnibook-x14`; 10 UUIDs.
- **Dependencies/integration:** Predecessor/parallel to x1p42100 OmniBook entry.
- **Risks/study notes:** Must be kept distinct from `hp,omnibook-x14-fe1` file to avoid generation confusion.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-lenovo-yoga-slim7x.json`
- **Purpose:** Lenovo Yoga Slim 7x mapping.
- **Important symbols/config:** `compatible=lenovo,yoga-slim7x`; 11 UUIDs.
- **Dependencies/integration:** Lenovo consumer line support in x1e80100 bucket.
- **Risks/study notes:** Straightforward structure; main risk is stale UUID inventory as BIOS releases evolve.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-microsoft-denali.json`
- **Purpose:** Microsoft Surface `denali` (OLED) mapping.
- **Important symbols/config:** `compatible=microsoft,denali-oled`; 20 UUIDs.
- **Dependencies/integration:** High-volume Surface variant coverage.
- **Risks/study notes:** Large set increases maintenance burden; dedupe and provenance tracking are important.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-microsoft-romulus13.json`
- **Purpose:** Microsoft Surface `romulus13` mapping.
- **Important symbols/config:** `compatible=microsoft,romulus13`; 13 UUIDs.
- **Dependencies/integration:** One of paired romulus entries by size/model.
- **Risks/study notes:** Shares multiple UUIDs with `romulus15`; verify shared IDs are truly cross-model.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1e80100-microsoft-romulus15.json`
- **Purpose:** Microsoft Surface `romulus15` mapping.
- **Important symbols/config:** `compatible=microsoft,romulus15`; 13 UUIDs.
- **Dependencies/integration:** Complement to `romulus13` with overlapping platform identifiers.
- **Risks/study notes:** Reused IDs (`892e90c9...`, `3c329240...`, `224ba2ff...`, etc.) could reduce model granularity if consumer expects uniqueness.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-acer-swift-go14-01.json`
- **Purpose:** Acer Swift Go 14 AI mapping (`x1p42100`).
- **Important symbols/config:** `compatible=acer,swift-go14-01`; 13 UUIDs.
- **Dependencies/integration:** Next-gen Acer coverage under same DT schema.
- **Risks/study notes:** Includes UUID `7c107a7f-...` seen in older Acer entries; assess whether it denotes common module vs mistaken carryover.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-asus-vivobook-s15.json`
- **Purpose:** ASUS Vivobook S 15 mapping (`x1p42100` variant).
- **Important symbols/config:** `compatible=asus,vivobook-s15-x1p4`; 13 UUIDs.
- **Dependencies/integration:** Separate from x1e80100 Vivobook by compatible string.
- **Risks/study notes:** Shares UUID `24652d54-...` with ASUS Zenbook files; review uniqueness assumptions.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-asus-zenbook-a14.json`
- **Purpose:** ASUS Zenbook A14 LCD mapping (`x1p42100`).
- **Important symbols/config:** `compatible=asus,zenbook-a14-ux3407qa-lcd`; 13 UUIDs.
- **Dependencies/integration:** Distinct from x1e80100 Zenbook compatibles and OLED variant naming.
- **Risks/study notes:** Cross-file reused UUID (`24652d54-...`) suggests shared platform identity; ensure matcher behavior is acceptable.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-hp-omnibook-x14.json`
- **Purpose:** HP OmniBook X14 FE1 mapping (`x1p42100`).
- **Important symbols/config:** `compatible=hp,omnibook-x14-fe1`; 10 UUIDs.
- **Dependencies/integration:** Generation-specific successor to x1e80100 OmniBook entry.
- **Risks/study notes:** Very similar product/name to older file; compatible naming is critical for split correctness.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-lenovo-ideapad-5-2in1.json`
- **Purpose:** Lenovo IdeaPad 5 2-in-1 mapping.
- **Important symbols/config:** `compatible=lenovo,ideapad-5-2in1`; 18 UUIDs.
- **Dependencies/integration:** Broad coverage for many IdeaPad 2-in-1 variants.
- **Risks/study notes:** Large UUID list likely spans many manufacturing lots; higher chance of stale/duplicate entries.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-lenovo-ideapad-slim-5-oled.json`
- **Purpose:** Lenovo IdeaPad Slim 5 OLED mapping.
- **Important symbols/config:** `compatible=lenovo,ideapad-slim5x-oled`; 13 UUIDs.
- **Dependencies/integration:** OLED-specific split for Slim line.
- **Risks/study notes:** Naming includes panel type; future non-OLED sibling likely needs separate file to avoid ambiguity.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-lenovo-thinkbook-16.json`
- **Purpose:** Lenovo ThinkBook 16 G7 QOY mapping.
- **Important symbols/config:** `compatible=lenovo,thinkbook-16`; 13 UUIDs.
- **Dependencies/integration:** Business line coverage in x1p42100 set.
- **Risks/study notes:** Standard schema usage; main risk is missing newly shipped SKUs.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p42100-microsoft-surface-pro-12in.json`
- **Purpose:** Microsoft Surface Pro 12-inch mapping.
- **Important symbols/config:** `compatible=microsoft,sp12`; 13 UUIDs.
- **Dependencies/integration:** Newer Surface line mapped through DT compatible plus UUIDs.
- **Risks/study notes:** Generic `name` again requires strict reliance on compatible/UUID for differentiation.

### `sources/base-system/systemd/src/boot/hwids/aa64/x1p64100-acer-swift-sf14-11.json`
- **Purpose:** Acer Swift 14 AI mapping (`x1p64100`).
- **Important symbols/config:** `compatible=acer,swift-sf14-11`; 13 UUIDs.
- **Dependencies/integration:** Later Acer platform generation using same schema.
- **Risks/study notes:** Shares UUIDs (`3f49141c-...`, `7c107a7f-...`) with `x1p42100` Acer file; verify intentional common identity vs collision.

