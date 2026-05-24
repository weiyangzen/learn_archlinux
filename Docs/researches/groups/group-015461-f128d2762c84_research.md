### `ibm69i01.dtd`
- **Purpose:** Invalid DTD case for XML 1.0 P69 (`VC: Entity Declared`), targeting parameter-entity usage.
- **Important symbols/config:** Declares `ge1`, element `a`, and `attr1` default `"&ge1;"`; declares `%pe1` but references `%pe2;` (undeclared/mismatched name).
- **Dependencies:** Consumed as external subset by `ibm69i01.xml`.
- **Integration role:** Ensures DTD parser rejects unresolved PE reference in declarations.
- **Risks:** Parsers that defer/skip PE validation may miss this error.
- **Study notes:** Distinguish valid general-entity use in attribute default vs invalid PE reference token.

### `ibm69i01.xml`
- **Purpose:** Driver document that loads `ibm69i01.dtd` and triggers the invalid DTD path.
- **Important symbols/config:** `<!DOCTYPE root SYSTEM "ibm69i01.dtd" [...]>`, local `root` content model, instance `<a attr1="xyz"/>`.
- **Dependencies:** External DTD file `ibm69i01.dtd`.
- **Integration role:** Confirms error is raised during DTD processing, not from instance content.
- **Risks:** If external subset loading is disabled, expected failure may not occur.
- **Study notes:** The inline internal subset adds `root`; failure source remains external subset PE reference.

### `ibm69i02.dtd`
- **Purpose:** Invalid P69 variant where a PE is referenced before declaration.
- **Important symbols/config:** `%pe1;` appears before `<!ENTITY % pe1 "...">`; also includes `ge1`, `a`, and `attr1`.
- **Dependencies:** Loaded by `ibm69i02.xml`.
- **Integration role:** Tests declaration-order sensitivity for entity availability.
- **Risks:** Non-conformant parsers may allow forward PE references.
- **Study notes:** Contrast with `ibm69i01.dtd`: here name matches eventually, but timing/order is invalid.

### `ibm69i02.xml`
- **Purpose:** Harness for `ibm69i02.dtd` invalid forward-PE-declaration test.
- **Important symbols/config:** External SYSTEM DTD plus internal `root` declaration; instance includes `<a attr1="xyz"/>`.
- **Dependencies:** `ibm69i02.dtd`.
- **Integration role:** Exercises same runtime path as `ibm69i01.xml` with different invalidity pattern.
- **Risks:** Same external-subset loading caveat.
- **Study notes:** Useful pair with `ibm69i01.xml` to separate “wrong PE name” vs “PE declared too late”.

### `ibm69i03.ent`
- **Purpose:** External entity fragment with invalid PE reference for P69 checking.
- **Important symbols/config:** Declares `%pe2` but references `%pe3;` (undeclared/mismatched).
- **Dependencies:** Pulled indirectly via `%pe1 SYSTEM "ibm69i03.ent"` in `ibm69i03.xml`.
- **Integration role:** Verifies PE validation when declarations come from external parameter entities, not only `.dtd` files.
- **Risks:** Error attribution can be harder since failure is in nested external entity.
- **Study notes:** Structurally mirrors `ibm69i01.dtd` mismatch, but through PE indirection.

### `ibm69i03.xml`
- **Purpose:** Internal-subset-based loader for external `.ent` invalid declarations.
- **Important symbols/config:** `standalone='no'`; defines `%pe1` as SYSTEM external entity and expands `%pe1;`.
- **Dependencies:** `ibm69i03.ent`.
- **Integration role:** Tests parser behavior for external PE expansion from internal subset.
- **Risks:** If standalone/external entity handling differs by parser mode, results may vary.
- **Study notes:** No `<a>` usage needed; DTD validity error should surface before instance semantics matter.

### `ibm69i04.ent`
- **Purpose:** Invalid P69 case with PE referenced before declaration inside external entity.
- **Important symbols/config:** `%pe2;` used before `<!ENTITY % pe2 "...">`; includes `ge1`, `a`, `attr1`.
- **Dependencies:** Included via `ibm69i04.xml` PE indirection.
- **Integration role:** External-entity analog of `ibm69i02.dtd` forward-reference failure.
- **Risks:** Lenient PE-order handling may incorrectly pass.
- **Study notes:** Pair with `ibm69i03.ent` to compare “wrong PE name” vs “declared later”.

### `ibm69i04.xml`
- **Purpose:** Driver for `ibm69i04.ent` forward PE declaration error.
- **Important symbols/config:** `standalone='no'`; internal subset declares `%pe1 SYSTEM "ibm69i04.ent"` and expands it.
- **Dependencies:** `ibm69i04.ent`.
- **Integration role:** Confirms invalidity propagation from external entity expansion path.
- **Risks:** External entity resolution settings can mask expected failure.
- **Study notes:** Together with `ibm69i03.xml`, this isolates error class differences while keeping loading mechanism constant.
