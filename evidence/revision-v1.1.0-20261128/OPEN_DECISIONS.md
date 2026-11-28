# Decisions made during the revision

## D001 — Execution and review order (2026-11-28)

The task requires book-order review and extensive build work. The options were
one serial reviewer or contiguous chapter blocks reviewed concurrently. The
revision uses contiguous ordered blocks, each read in book order, with a separate
build stream. The final records and assembly retain the supplied global order.
This makes independent technical work concurrent without treating automated
structural checks as semantic reviews. Initial ownership: early, orders 1–188;
middle, 189–410; root, 411–722; build, typography and engine repair.
After the first successful build, orders 604–722 were assigned to the build
reviewer as an additional ordered review block; root retained orders 411–603.

## D002 — Model and effort provenance

The runtime identifies the assistant as GPT-6 Astra Pro. It does not expose an
effort-setting value. The records therefore state “effort setting not exposed”
instead of guessing a setting. All collaborating agents inherit the same model
configuration; review events name their stream.

## D003 — Required units whose correct wording needs no alteration

The request both requires every complete revised unit and prohibits unchanged
copies of attached source files. Some units consist solely of correct import
commands or already-correct short tables. Options were to change protected
machinery gratuitously, omit a required unit, or include the unit after actual
review while reporting zero textual changes. The last option preserves the
mathematics and the explicit complete-edition deliverable. “Revised and checked”
means the unit underwent the requested review; zero-change units are identified
honestly. The prohibition excludes redundant reference/source copies from ZIPs;
it does not justify inventing linguistic or mathematical edits. Attached English,
fonts, scans, historical reviews, and reference snapshots are not packaged.

## D004 — Term identity, inflection, and mathematical senses

One term per concept means one controlled lemma or phrase with grammatical
Telugu inflections. A symbol for a function and a set-theoretic function, a
model's universe and a function's domain, or computability and countability are
distinct senses and must not be collapsed by blind replacement. Priorities are
the supplied token table, then recorded decisions and sound observed usage.
Supplied claims that earlier reviewers inspected a Telugu source are described
as inherited evidence, not as sources newly opened in this run.

## D005 — Corrected English comparison copy

The supplied errata diff contains mixed line endings. Applying it directly to a
uniform-text comparison tree fails on 22 files solely because of line endings.
Only the scratch comparison copy and the scratch diff are normalized to LF;
the attached originals remain untouched. All branch hunks then apply. The
separate doubled-comma correction in ENGLISH_ERRATA_OTHER.md is added to that
comparison copy. ENB-001 through ENB-226 are assigned by class-b list order;
ENO-001 identifies the additional entry. File paths take precedence over ids
from another language edition when matching errata to Telugu units.

## D006 — Evidence records and proof-event claims

An automated index locates candidate findings; it makes no disposition. Reviewers
read the actual English and Telugu and then record each applicable finding's
outcome. Repeated occurrences retain their source-file identity. A chapter-wide
record that the index associates too broadly is identified as inapplicable,
with the reason. Historical source snapshots and manifests are evidence
containers rather than additional findings; substantive reports within their
folders are considered. Generated CHECK_EVENTS identify sentence-by-sentence
translation comparison as a targeted proof check, as the prompt defines it;
they never claim an independent re-proof or computation that was not performed.

## D007 — Build dependencies already supplied

The final archive contains the new single-file edition and new build adapters,
not duplicate copies of supplied fonts, macros, figures, or bibliography. Build
commands locate those dependencies in the unpacked attachment. This preserves
reproducibility while observing the no-reference-copies packaging rule.

## D008 — Supplied errata supersede incompatible historical workarounds

Historical records are evaluated against the current English and the supplied
class-b correction branch. In OLP-0397, older reviews retained the erroneous
Lukasiewicz matrix and gave it a descriptive name. ENB-087 supplies the actual
RM3 implication table. That table is applied, the intended R-Mingle name is
restored, and the lead-in now says that implication as well as designation
changes. The older workaround is explicitly rejected as superseded. The same
rule applies wherever a concrete current correction resolves an older proposal.

## D009 — Explicit signatures control the many-valued matrix definitions

When a definition lists exactly four positive-arity operations and provides
exactly their four interpretations, it is described as the corresponding
variable-generated fragment of the earlier standard language L0. An unlisted
nullary falsity operation is not silently invented. This keeps the three-valued
and infinite-valued Lukasiewicz definitions comparable, and preserves the
Kleene no-tautology result on its actual intended language. Where the signature
explicitly lists falsity (Goedel and the corrected RM3 matrix), its interpretation
is explicitly supplied. Historical full-language completions are rejected where
they would make a later assertion of identical languages false.

## D010 — Partial lambda computations require definedness to be preserved

Naive substitution/composition can erase an undefined argument under normal
order reduction. Direct Church constructions are therefore stated with their
required totality hypotheses. General partial-computability equivalence is
established through an independent normal-form/partial-recursive route, avoiding
a circular appeal to the equivalence being proved. Exact reduction witnesses
and the dependency choices are in records/root and the unit dispositions.

## D011 — Parallel beta-eta development needs a coherent overlap treatment

OLP-0371's overlapping complete-development clauses were made deterministic by
giving eta reduction priority. The triangle proof was replaced by simultaneous
structural induction with an application lemma; freshness and capture-avoidance
conditions are explicit. A separate bounded enumeration is recorded only as a
diagnostic, not as a universal proof. The corrected argument also received an
independent collaborator check. Primary comparison source: Kozen, D. (2010).
Church–Rosser made easy. Fundamenta Informaticae, 105, 1–8.
https://doi.org/10.3233/FI-2010-306
(Section 4; https://www.cs.cornell.edu/kozen/Papers/ChurchRosser.pdf).

## D012 — Rational/irrational polarity follows the reopened native page

The supplied AP10-027 page was directly reopened: the statement identifies
sqrt(2) as కరణీయ, and its contradiction assumption identifies a ratio of
integers as అకరణీయ. Therefore rational is అకరణీయ సంఖ్య and irrational is
కరణీయ సంఖ్య in this edition. The reversed historical REV-TE-T235 proposal is
rejected. The exact evidence and scope are recorded in
records/early/rational_polarity_evidence.json; this is a terminology observation,
not an assertion that a historical report itself proves the mathematics.

## D013 — Protected comments and reader-visible prose

Rule 6 explicitly says comments stay as they are. Existing non-rendering author
comments, including commented alternative arguments, are therefore preserved
without translation or activation. The requirement to leave no untranslated
English prose governs the reader-visible edition. An actual identified source
or TeX defect may still be corrected under the stated exceptions and recorded;
English comments alone are not such a defect. Already translated editorial
environments remain visible and are reviewed as prose.

## D014 — Review ownership rebalanced

After their original book orders604–722, the build reviewer also owns350–410. The middle reviewer stops at349. Root remains411–603 and the early reviewer1–188. This is a disjoint reassignment to maintain complete sentence review while build work continues.

## D015 — Finite support and modal completeness

The axiomatic first-order derivability definition in0113/0118 now makes finite premise support explicit, with coordinated local eigenconstant renaming in dependent proofs. The prior ambient-infinite-premise freshness reading can invalidate monotonicity; the linked counterexample and refined definition are recorded separately.

For modal tableaux0468, arbitrary-premise closed tableaux likewise use finite prefix-closed support, with freshness measured on the actual finite branch. The literal infinite initial branch can occupy every prefix and block the required witness rule; that reading is explicitly refuted. The unqualified completeness theorem and corollaries are retained. This run adds a separately identified standard-translation/first-order-compactness extension, independently checked by the middle reviewer, and the previously promised but absent finite-K termination argument. These are current-run mathematical repairs, not work claimed by the historical source review. The supported-language and selective-profile limitations remain explicit; no unsolved exercise case is filled in.

## D016 — Complete remaining reviews through disjoint reassignment

After completing book orders411–603, root takes160–188; the early reviewer now
stops at159. The middle and build allocations remain as inD014. This rebalances
the remaining sentence review without duplicate ownership. The coordinated
finite-support annotation already made in0115 is preserved and receives its
full unit review under root. Final terminology reconciliation appends changes
to existing review records rather than replacing their semantic findings.

## D017 — Specify the distinct legacy axiomatic calculus

OLP-0643 is required in the complete edition but its proofs use an older
Ax0–Ax3 system that the current neighboring chapter does not define. It is
preserved in full. A local scope paragraph specifies propositional tautologies,
guarded universal instantiation, universal distribution, vacuous
generalization, their finite universal closures, and modus ponens as the sole
rule. A guarded existential instance axiom is included when that quantifier is
primitive; otherwise its usual negated-universal definition applies. This
supports the retained exercise without supplying its answer. Missing
capture-free substitution conditions are stated explicitly. The calculus is
not silently equated with the sentence/closed-term/QR presentation. A second
reviewer checked this bounded compatibility treatment; the unit record
separates it from the older six local repairs and from formal certification.

## D018 — Final review allocation, 28 November 2026

To complete the remaining reviews in parallel, root takes book156–159 (OLP-0072,0076,0080,0082) from the early reviewer. The early reviewer now owns book1–155; root owns156–188 and411–603; middle owns189–349; late/build owns350–410 and604–722. This changes responsibility only; every transferred unit still receives its complete bilingual read before a completion record is written.

## D019 — Final parallel review of the theory chapter

After finishing its original180 units and successful build integration, the build reviewer takes book149–155 (OLP-0167–0173) for complete review. Early finishes through148/0166 and the terminology table reconciliation; root retains156–188 and411–603; middle retains189–349. Build additionally retains350–410 and604–722. The build’s final passes and visual checks still wait for all722 reviewed bytes. This responsibility transfer does not lower any sentence-comparison or record gate.

## D020 — Exclude redundant source readbacks from final packaging

Nine text files used to read the supplied historical reports were placed in the
working records directory. They are copies or extractions of attached evidence,
not newly authored review notes. They have been moved to scratch intermediates;
their hashes and the reason are retained in `records/source_readback_relocations.json`.
All current-run dispositions, exact historical locators, proof checks and the
three newly authored upstream comparison readbacks remain. Earlier checkpoint
archives remain immutable. The final archive follows the no-source-copies rule;
this rule takes precedence over carrying redundant reference copies forward.
The nonempty-file hash audit separately permits only the complete reviewed units
that the prompt explicitly requires, as explained in D003.

## D021 — Statement-event coverage includes unlabeled and conditional material

Formal environments and their labels alone omit inline definitions, multi-part
exercises, unlabelled arguments and conditional alternatives. The final locator
inventory therefore includes formal environments, every relevant label and
subitem, and a coverage superset of reader-visible prose/display blocks outside
formal environments. Comments are excluded; repeated conditional labels have
variant identifiers. These additional locators are explicitly targeted
translation checks, not counts of new theorems or independent re-proofs.
Separately authored proof, computation and refutation events remain unchanged.
Every refutation points to an explicit event for its refined statement.

## D022 — Resolve build namespaces without rewriting reviewed units

The complete anthology prints alternative units that were designed for separate
imports. The legacy provability unit OLP0643 and alternate size-of-sets exercise
OLP0040 consequently collide with labels owned by the main chapters. Build-local
namespaces isolate those alternative labels and preserve the intended main
cross-references. The complete reviewed unit bodies remain byte-identical to
their own files inside the single-file source. The mappings and their rationale
are recorded in `records/build/DECISIONS.md`; no body is suppressed to remove a
duplicate-label warning.

## D023 — Preserve configuration branches and describe the rendered profile

The 722 units contain mutually dependent primitive/defined-connective and
proof-system alternatives. The final source preserves every alternative, and
the sentence review and statement inventory cover them. The PDF uses the
documented coherent Open Logic profile, including its observed local tag
mutations. Forcing incompatible alternatives to print simultaneously would
change the presentation's mathematical assumptions. A reader note, the static
guard inventory and runtime branch records therefore document what was printed;
the final build is not represented as a compilation of every possible profile.

## D024 — Distinguish complete unit files from their assembled document bodies

The delivered 722 unit files are complete, including their original standalone
document-class wrappers and header comments. For 720 wrapped units, the anthology
embeds the exact bytes between `\\begin{document}` and `\\end{document}`;
the two unwrapped fragments are embedded in full. A repeated document class or
document environment cannot be executed inside the anthology. This is a build
extraction, not a deletion from a revised unit. The assembly manifest therefore
records both the complete file's length/hash and the embedded body's
length/hash/offset. Final verification compares each complete file with its
review record and each independently extracted body with its inlined byte slice.

## D025 — Final-image findings reopen the relevant narrow gate

Actual page inspection exposed connective-name variants on the temporal-language
page and English words generated by cleveref. The former were followed through
all eight matching units by a fresh English-context read; resolution refutation
was kept distinct from negation. Only the identified Telugu words and their
inflections changed. Original-variant counts were added to the same three
glossary rows, the lock hashes were updated, statement events were refreshed,
and the full four-path text gate was rerun. Generated reference type names and
range/list conjunctions are localized in the build. These corrections require
another complete three-pass compilation, without changing any formula token.

## D026 — Reuse visual observations only for exactly identical page images

The first complete chapter-start inspection preceded the final reference-language
and terminology repairs. Its PDF, render plan and attributed observations are
preserved as historical evidence. After rebuilding, the final page images are
rendered again with the same renderer and DPI. An earlier observation may be
carried only when the full PNG SHA-256 is identical; the bridge records both PDF
hashes, the page identities and the image digest. Every different or newly
required image must actually be reopened, with a fresh finding. This preserves
real inspection work without asserting that an unviewed changed page was seen.

## D027 — Preserve the original external bibliographic locator

The final numbered-reference scan found one English locator label in OLP0053:
`\\citeyear[Theorems 132--3]{Dedekind1888}`. The surrounding narrative is Telugu.
This label belongs to the source's external bibliographic postnote, rather than
to an unlocalized generated reference or an untranslated narrative sentence.
It is retained with the protected citation command, key and locator, as are
original-language bibliography titles and formal rule identifiers. This narrow
decision does not permit English words in ordinary generated cross-reference
prose; those were localized and rechecked in the final PDF.
