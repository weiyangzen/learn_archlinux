### FILE: `.../P69/ibm69n01.xml`
- **Purpose**: Negative well-formedness case for malformed parameter-entity reference token.
- **Important symbols/config**: Declares `%paaa` but uses standalone `%;` (missing name) inside internal subset.
- **Dependencies**: XML DTD parser support for parameter entities and PE reference grammar.
- **Integration role**: Ensures `QXmlStream`/XML-Test-Suite harness rejects empty-name PE references in DTD.
- **Risks checked**: Lenient tokenization could wrongly accept `%;` and continue, masking DTD syntax errors.
- **Study notes**: Isolates the lexical form of PE reference itself, not entity value expansion behavior.

### FILE: `.../P69/ibm69n02.xml`
- **Purpose**: Negative case for PE reference missing trailing semicolon.
- **Important symbols/config**: `%paaa` appears without `;` in internal subset.
- **Dependencies**: Strict recognition of `%Name;` form in DTD.
- **Integration role**: Guards against permissive parsing that tolerates truncated PE references.
- **Risks checked**: Error recovery might incorrectly reinterpret following tokens and produce cascading misparses.
- **Study notes**: Tests delimiter enforcement, a common parser edge around entity syntax.

### FILE: `.../P69/ibm69n03.xml`
- **Purpose**: Negative case for whitespace before semicolon in PE reference.
- **Important symbols/config**: `%paaa ;` includes extra space between name and `;`.
- **Dependencies**: Grammar-level strictness for contiguous PE reference token.
- **Integration role**: Verifies parser rejects split-token variants that resemble valid refs visually.
- **Risks checked**: Token normalizers that collapse spaces may accidentally accept invalid syntax.
- **Study notes**: Useful for distinguishing lexical token rules from general whitespace handling in DTDs.

### FILE: `.../P69/ibm69n04.xml`
- **Purpose**: Negative case for whitespace after `%` in PE reference.
- **Important symbols/config**: `% paaa;` separates `%` and entity name.
- **Dependencies**: Correct tokenizer behavior for PE reference start marker.
- **Integration role**: Confirms parser does not treat `%` + name with intervening whitespace as valid PE ref.
- **Risks checked**: Loose scanners may accept this and alter downstream DTD state.
- **Study notes**: Complements `ibm69n03` by testing the other whitespace boundary.

### FILE: `.../P69/ibm69n05.xml`
- **Purpose**: Negative case for referencing a PE before declaration (WFC entity declaration ordering).
- **Important symbols/config**: `%paaa;` appears before `<!ENTITY % paaa "...">`; `standalone="yes"` is present.
- **Dependencies**: Enforcement of well-formedness constraint that referenced entities must be declared.
- **Integration role**: Validates declaration-order checks during internal subset parse.
- **Risks checked**: Deferred-resolution implementations may incorrectly allow forward references.
- **Study notes**: `standalone="yes"` is likely incidental here; core fault is undeclared-at-point-of-use.

### FILE: `.../P69/ibm69n06.xml`
- **Purpose**: Negative case for direct recursive PE expansion.
- **Important symbols/config**: `%paaa` expands to `&bbb;`; general entity `bbb` expands to `%paaa;`, creating recursion loop.
- **Dependencies**: Entity expansion stack/loop detection across PE and general entities in DTD context.
- **Integration role**: Ensures parser detects recursion and fails cleanly instead of infinite expansion.
- **Risks checked**: Infinite loop, stack overflow, or resource exhaustion if recursion guards are weak.
- **Study notes**: Mixed PE/general-entity cycle tests cross-type recursion handling.

### FILE: `.../P69/ibm69n07.xml`
- **Purpose**: Negative case for indirect recursive PE expansion through multiple entities.
- **Important symbols/config**: `%paaa -> &bbb; -> &ccc; -> &ddd; -> &eee; -> %paaa;`.
- **Dependencies**: Robust cycle detection over multi-hop expansion graph.
- **Integration role**: Stress-tests non-trivial recursion detection (not just immediate self-reference).
- **Risks checked**: Deep/indirect loops can bypass simplistic recursion checks and trigger denial-of-service behavior.
- **Study notes**: Good probe for algorithms tracking full expansion ancestry rather than local depth only.
