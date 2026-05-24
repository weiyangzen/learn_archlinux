## `ibm68n01.xml`
**Purpose:** Negative well-formedness case: entity reference with no name (`&;`) in character data.  
**Important symbols/config:** Internal DTD defines `root`, attribute `att`, and general entity `aaa`, but document body uses malformed `&;`.  
**Dependencies:** Internal subset only; no external files.  
**Integration role:** Verifies `QXmlStream` rejects empty entity reference syntax.  
**Risks:** Parser might emit a generic tokenization error without precise location/message.  
**Study notes:** Tracks XML entity-reference grammar enforcement at the lexical level.

## `ibm68n02.xml`
**Purpose:** Negative case for missing terminating semicolon in attribute value (`"&aaa"`).  
**Important symbols/config:** `aaa` is declared, but reference syntax is incomplete.  
**Dependencies:** Internal subset only.  
**Integration role:** Confirms attribute-value parsing enforces `;` terminator for entity refs.  
**Risks:** Some parsers may defer/blur the error as attribute normalization failure.  
**Study notes:** Good boundary test for entity parsing inside attributes vs text nodes.

## `ibm68n03.xml`
**Purpose:** Negative case for illegal whitespace inside an entity reference (`& aaa;`).  
**Important symbols/config:** `aaa` exists, but `&` is followed by space, invalidating reference syntax.  
**Dependencies:** Internal subset only.  
**Integration role:** Ensures tokenizer does not accept relaxed spacing after `&`.  
**Risks:** If parser attempts recovery, it may mis-handle downstream text.  
**Study notes:** Distinguishes strict XML entity grammar from forgiving HTML-like behavior.

## `ibm68n04.xml`
**Purpose:** Negative case for case-sensitive entity-name mismatch (`&aAa;` vs declared `aaa`).  
**Important symbols/config:** Entity names in XML are case-sensitive.  
**Dependencies:** Internal subset only.  
**Integration role:** Checks unresolved entity detection despite similar spelling.  
**Risks:** Case-folding bugs could incorrectly resolve this.  
**Study notes:** Useful for validating name-table lookup semantics.

## `ibm68n05.xml`
**Purpose:** Negative case for use of undefined general entity (`&aaa;`).  
**Important symbols/config:** DTD omits `aaa` declaration entirely.  
**Dependencies:** Internal subset only.  
**Integration role:** Confirms parser reports undeclared entity in content.  
**Risks:** Behavior can vary if external DTD loading policies are involved elsewhere; here none are provided.  
**Study notes:** Baseline undeclared-entity failure path.

## `ibm68n06.dtd`
**Purpose:** External DTD fragment declaring `aaa`.  
**Important symbols/config:** `<!ENTITY aaa "aString">`.  
**Dependencies:** Referenced by sibling XML file `ibm68n06.xml`.  
**Integration role:** Supplies external entity declaration used to trigger standalone constraint handling.  
**Risks:** External entity fetch policy in test harness can affect observed failure mode.  
**Study notes:** Minimal external subset crafted for standalone conformance checks.

## `ibm68n06.xml`
**Purpose:** Negative case: `standalone="yes"` with entity declaration only in external subset, then used in attribute.  
**Important symbols/config:** XML declaration sets standalone; DOCTYPE points to `ibm68n06.dtd`; body uses `&aaa;`.  
**Dependencies:** External DTD file `ibm68n06.dtd`.  
**Integration role:** Tests standalone document constraints and external declaration dependency handling.  
**Risks:** Parser configurations that ignore standalone constraints may pass incorrectly.  
**Study notes:** Critical interoperability case for strict XML 1.0 standalone semantics.

## `ibm68n07.xml`
**Purpose:** Negative case: entity referenced in an ATTLIST default before entity declaration appears.  
**Important symbols/config:** `att1` default is `"&aaa;"`, while `aaa` is declared later in internal subset.  
**Dependencies:** Internal subset only.  
**Integration role:** Verifies declaration-order/validity handling in DTD parsing for default attribute values.  
**Risks:** Implementations that resolve entities lazily may miss this constraint.  
**Study notes:** Focuses on DTD-time validity, not runtime element content parsing.

## `ibm68n08.xml`
**Purpose:** Negative case: unparsed entity (`NDATA`) referenced in element content.  
**Important symbols/config:** Notation `JPGformat`; unparsed entity `aImage`; body uses `&aImage;` in PCDATA.  
**Dependencies:** Internal subset declarations for NOTATION + unparsed entity.  
**Integration role:** Ensures parser rejects unparsed entities where parsed character data is expected.  
**Risks:** Confusion between general parsed vs unparsed entity classes in implementation.  
**Study notes:** Important semantic distinction beyond pure syntax checking.

## `ibm68n09.xml`
**Purpose:** Negative case: direct recursive entity cycle (`aaa -> bbb -> aaa`).  
**Important symbols/config:** Two entity declarations referencing each other; content expands `&aaa;`.  
**Dependencies:** Internal subset only.  
**Integration role:** Tests recursion/cycle detection in entity expansion.  
**Risks:** Without guardrails, could cause infinite expansion/DoS behavior.  
**Study notes:** Core safety test for expansion loop protection.

## `ibm68n10.xml`
**Purpose:** Negative case: indirect recursive cycle across multiple entities (`aaa -> bbb -> ccc -> ddd -> eee -> aaa`).  
**Important symbols/config:** Five-step cycle; content expands `&aaa;`.  
**Dependencies:** Internal subset only.  
**Integration role:** Validates deeper cycle detection (not just immediate self-reference).  
**Risks:** Naive depth checks may miss graph cycles unless visited-set logic exists.  
**Study notes:** Stronger stress case for robust entity expansion graph handling.
