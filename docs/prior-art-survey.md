# Prior art survey

Task one of [`research-brief.md`](research-brief.md): does a natural-language-to-
structured-spec bridge already exist, and does one format serve both the
development and procurement cases?

Surveyed 2026-07-28. Method: web search plus direct reading of primary sources
where they were reachable. Claims read from source are marked **verified**;
claims taken from vendor documentation or secondary write-ups are marked
**reported**.

---

## Verdict

**No. Nothing occupies the target position.** Six families of work surround it,
each solving an adjacent problem, and the gap between them is real rather than a
search failure:

- Spec-driven development tooling produces **prose specs**, not data. Its
  templates are Markdown with grep-able ID prefixes and nothing more.
- Requirements engineering has **rigorous data models**, but they describe a
  system you are going to build, not a thing you are going to buy.
- Procurement standards structure **the transaction and the product**, and
  assume the requirement was already resolved into a part number.
- Agentic commerce protocols capture intent, but **deliberately leave it as a
  free-text string** with a handful of hard constraints bolted on.
- The academic NL→structured work is a **technique**, not a shared format.
- Vendor-selection practice has exactly the right *concepts* — must-have,
  nice-to-have, deal-breaker, weighting — and keeps them **in spreadsheets**.

The second question answers itself along the way: nobody has tried to make one
format serve both cases, because no one format serves either case yet.

---

## 1. Spec-driven development tooling

The most visible family, and the least structured.

| Tool | Spec artefact | Machine-readable? |
|---|---|---|
| GitHub **Spec Kit** | Per-feature Markdown; `/specify` → `/plan` → `/tasks` | No |
| **OpenSpec** | One living Markdown spec; delta specs marked ADDED/MODIFIED/REMOVED | No |
| AWS **Kiro** | `requirements.md` (EARS) → `design.md` → `tasks.md`, in-IDE | No |
| **BMAD-METHOD** | Agent-role-driven Markdown | No |

**Verified** by reading `templates/spec-template.md` from `github/spec-kit`: the
template has four H2 sections (User Scenarios & Testing, Requirements, Success
Criteria, Assumptions), sequential IDs `FR-001…` and `SC-001…`, priority tags
`P1/P2/P3`, prose Given/When/Then, and a literal sentinel string
`[NEEDS CLARIFICATION: …]`. There is **no JSON, no YAML, and no front matter
anywhere in it**. Author guidance is carried in HTML comments. It is
*semi-structured* — stable ID prefixes and a grep-able sentinel — but it is a
document, not a record.

This is the important negative result. The entire SDD wave, which is where the
phrase "spec" currently gets its energy, has not defined a schema. Spec Kit has
an open feature request (issue #1356) to adopt EARS notation, which would tighten
the *sentence* grammar without introducing a data model. **Reported:** Kiro added
a 2026 "Requirements Analysis" feature using SMT solvers to detect contradictions
before code generation — the closest anyone comes to treating a spec as something
formally checkable, and it operates over EARS sentences rather than over fields.

Wikipedia's *Spec-driven development* article, **verified** by fetch (last edited
2026-04-24), is a two-sentence stub citing Ostroff/Makalsky/Paige 2004. It names
no tools and no formats. The term's current usage has outrun its documentation.

## 2. Requirements engineering formalisms

This family has what SDD lacks: real, standardised data models, decades old.

- **ReqIF** (OMG, XML, `.reqif`/`.reqifz`) — a tool-neutral *interchange*
  format with a two-layer self-describing design: the file carries the datatype
  definitions as well as the data, so arbitrary item types can be declared.
  Mandatory persistent GUIDs enable loss-free round-trips. Pioneered by
  automotive OEMs for supplier exchange. **Reported.**
- **Doorstop** — one YAML file per requirement, git-friendly, but with an
  implicit grammar encoded ad-hoc in its validation rules. **Reported.**
- **StrictDoc** — a Doorstop successor; `.sdoc` text files with an *explicit*
  TextX grammar, typed parent/child relations with role strings
  ("refines", "verifies", "implements"), and ReqIF import/export via the separate
  `reqif` library. **Reported.**
- **EARS** (Mavin et al., Rolls-Royce, RE'09) — five sentence patterns:
  ubiquitous (no keyword), state-driven (`While`), event-driven (`When`),
  unwanted behaviour (`If…Then`), optional feature (`Where`), composing to
  `While <state>, When <trigger>, the <system> SHALL <response>`. Zero-or-many
  preconditions, zero-or-one trigger, exactly one system name, one-or-many
  responses. **Reported.**

**Why it doesn't fit.** All of it models requirements *on a system under
construction*, authored by the party building it, traced to tests. The
procurement question — "here is what I want; go find which existing thing has
it" — has no place in the model. There is no notion of a candidate, of scoring
one, of a deal-breaker, or of a trusted third-party review. EARS is the piece
most worth stealing: it is a controlled natural language, which is precisely the
midpoint between a voice note and a record.

## 3. Procurement and product-data standards

Structure exists here in quantity — pointed at the wrong end of the problem.

- **UBL** (OASIS, ISO/IEC 19845) — includes a `RequestForQuotation` document
  type since UBL 2.0, namespace
  `urn:oasis:names:specification:ubl:schema:xsd:RequestForQuotation-2`, with
  OASIS publishing a reference instance. It models the *envelope*: response due
  date, buyer contact, delivery location, line items. It does not model why you
  want those line items or what would disqualify a substitute. **Reported.**
- **ECLASS / ETIM** — classification systems that define, per class, the
  attribute set a product of that class must carry ("properties" in ECLASS,
  "features" in ETIM; ECLASS built on ISO 13584-42 / IEC 61360). **This is the
  closest thing in existence to a data dictionary for physical goods.**
  **Reported.**
- **UNSPSC** — four-level hierarchy, eight-digit code, procurement and spend
  analysis. Categories only, no attribute layer. **Reported.**
- **ISO 22745 / ECCMA eOTD** — the sleeper hit. Part 30 defines an
  **identification guide**: an XML statement of *which properties a description
  of this class of item must supply*. Part 40 defines the catalogue: master data
  records as **property-value pairs where the property is a resolvable concept
  ID**, not a word. Built for NATO-style parts cataloguing, explicitly to
  replace ambiguous free text with resolvable identifiers. The eOTD dictionary
  itself is free; the standards documents are paywalled. **Reported.**
- **GoodRelations / schema.org `Demand`** — `Demand` is the announcement by a
  person or organisation that they *seek* goods or services, linked by the
  `seeks` property, and is **property-identical to `Offer`**: price
  specification, eligible region, eligible quantity, business function, item
  condition, warranty, delivery method all apply to the buyer side. Martin Hepp
  split it out from `gr:Offering` during the 2012 schema.org integration
  precisely so an entity's meaning wouldn't depend on an inbound relationship.
  **Reported.**

**Why it doesn't fit.** ISO 22745's identification guide is conceptually the
right shape — a declaration of required fields for a class of thing — but it
describes items that exist in a catalogue, in a defence-logistics idiom, and says
nothing about preference, tier, or budget. `schema:Demand` is genuinely a
buyer-side structured want, and it is the single closest published vocabulary to
the procurement half of the brief — but its properties are commercial terms
(price, region, quantity, condition), not requirements. There is no
`mustHave`/`niceToHave`, no deal-breaker, no trusted-source list, no free-text
rationale attached to a choice.

## 4. Agentic commerce protocols

Three competing standards as of 2026: **AP2** (Google), **ACP** (OpenAI/Stripe),
**UCP** (Shopify). ACP and UCP concern checkout mechanics — cart, feed, orders,
delegated payment and authentication — and do not model requirements at all.

AP2 does model intent, and it is worth reading exactly what it models.
**Verified** by reading `code/sdk/python/ap2/models/mandate.py` at
`google-agentic-commerce/AP2`, the entire `IntentMandate` is six fields:

| Field | Type | Meaning |
|---|---|---|
| `user_cart_confirmation_required` | `bool` | If false, the agent may buy unattended once conditions are met |
| `natural_language_description` | `str` | **The intent itself.** Example in source: `'High top, old school, red basketball shoes'` |
| `merchants` | `list[str] \| None` | Merchants allowed to fulfil it; unset means any |
| `skus` | `list[str] \| None` | Specific SKUs; unset means any |
| `requires_refundability` | `bool \| None` | Items must be refundable |
| `intent_expiry` | `str` | ISO 8601 |

The docstring states these are the human-present fields and that human-not-present
flows will add more.

**This is the finding that decides the survey.** The most heavily backed attempt
in existence to make a purchase intent machine-actionable — 60+ launch partners,
W3C Verifiable Credentials, cryptographic signing, the whole apparatus — carries
the requirement as **one free-text string**. Everything AP2 structures is about
*authorisation*: who may fulfil it, until when, whether a human must confirm. The
structure exists to make the mandate signable and verifiable, not to make the
requirement matchable. A buyer's must-haves, budget, deal-breakers and tradeoffs
live inside `natural_language_description` or nowhere.

The brief's target sits exactly in that string.

**Reported** context worth keeping: OpenAI shut down Instant Checkout in March
2026 after ~5 months with near-zero sales; the ACP spec survives the product.
Adoption of this whole layer is unsettled, which argues for treating these
protocols as a *downstream* consumer of a spec rather than as the place to define
one.

## 5. Natural-language → structured, as research

The bridge exists as technique, repeatedly, and never as a shared format.

- **nl2spec** (Cosler et al.) — NL to temporal logic via LLM.
- **OnionL** (Ma et al.) — LLMs map informal requirements to a JSON-like
  intermediate language, then rule-based translation to LTL. A follow-up
  prompts the model under formal guidance, using the schema as a structural
  prior to constrain generation, with chain-of-thought that fixes global scope
  first and then recursively decomposes into a semantically faithful tree.
- **Property Specification Patterns** (Guidotti et al.) — NL to an intermediate
  formalism that retargets to several logics.
- **SLOT** (arXiv 2505.04016) — a small fine-tuned model that post-hoc maps
  unstructured LLM output onto a JSON Schema, leaving the big model untouched.
- **SoLM** (Amazon Science) — trained to emit one specific schema, with
  confidence-aware substructure beam search against hallucination; motivated by
  the observation that built-in JSON modes handle only limited schema complexity.
- Systematic reviews of LLMs in requirements engineering report elicitation,
  specification generation and quality assurance as active areas, with recurring
  pitfalls: semantic ambiguity, no ground-truth datasets, poor tool
  interoperability, weak traceability, and specification oversimplification or
  fabrication.

All **reported**. The consistent architectural finding across this literature is
the **two-stage pipeline**: an LLM emits a constrained intermediate JSON
representation, then deterministic code converts it onward — chosen because it
avoids parsing prose or regex-matching model output, and because schema
validation can then check completeness. That is an independent argument for the
brief's Path B, from a different direction than the modularity one.

## 6. Vendor-selection practice

The concepts in the brief are standard practice — and unstructured everywhere.

Must-have vs. nice-to-have vs. deal-breaker, weights by risk and impact, 0–5
scoring against weighted categories, evidence requirements (SOC 2 report, PoC
log), scenario tests. One useful distinction from the practitioner sources:
**deal-breaker is not the same as must-have** — a deal-breaker is a disqualifying
gate applied at screening, while a must-have is scored but weighted heavily.
That is a sharper separation than the brief draws, and worth adopting.

The ecosystem is Excel templates and SaaS wizards (SelectHub, LeanIX, and a long
tail). **No published JSON schema for selection requirements surfaced.**
**Reported.**

Adjacent and relevant: research on shopping agents converges on two-stage
preference extraction and on modelling preferences as **typed, individually
addressable dimensions** — their evaluation methodology only works if a specific
preference dimension can be named as missing or wrong. Also the practical
distinction between **hard constraints that filter** ("under $150", "by Friday")
and **soft preferences that rank** ("for trail use"). **Reported.**

---

## What this means for task two

Task two is unblocked: the survey found nothing to adopt, so defining a base
specification standard is justified rather than duplicative.

Nothing needs inventing from scratch either. The pieces to borrow:

| Source | What to take |
|---|---|
| ISO 22745 Part 30 | The **identification guide** idea: per-class declaration of which fields a spec of that class must supply |
| ISO 22745 Part 40 | Property-value pairs where the **property is a resolvable identifier**, not a word |
| ECLASS / ETIM | Attribute sets are **per class**, not global — a spec schema needs a class layer |
| `schema:Demand` | A published buyer-side vocabulary for commercial terms; likely the right thing to *reference* rather than restate |
| EARS | Controlled natural language as the midpoint between voice and record |
| ReqIF | Self-describing two-layer design; stable GUIDs; loss-free round-trip as a design goal |
| StrictDoc | Explicit grammar beats implicit; git-friendly text beats XML |
| AP2 `IntentMandate` | Keep `natural_language_description` **and** the structured fields — provenance and consent live in the prose |
| Vendor-selection practice | Deal-breaker as a screening gate distinct from a weighted must-have; evidence requirements as first-class |
| Shopping-agent research | Typed addressable dimensions; hard constraints filter, soft preferences rank |
| SLOT / SoLM / OnionL | Two-stage: constrained JSON intermediate, then deterministic conversion |

Two design questions the survey raises that the brief did not:

1. **Does the spec reference a class dictionary or carry its own fields?**
   ECLASS, ETIM and ISO 22745 all answer that a spec is meaningless without
   knowing the class of thing being specified. A CRM spec and an NVMe spec share
   the envelope (budget, tiers, deal-breakers, trusted sources, locale) and share
   nothing below it. This suggests a **two-layer format**: a common envelope plus
   a per-class field set — which also answers the brief's "one format or two"
   question as "one envelope, many class dictionaries" rather than as a
   development/procurement split.
2. **Where does the free text live?** AP2 keeps it as the primary field. The
   brief wants a comments object alongside structured fields. Both are the same
   instinct: structuring is lossy, and the loss must be recoverable. Worth making
   explicit that **every structured field can carry the utterance it came from**.

## Confirmed vs. inferred

**Verified by reading primary sources:** the AP2 `IntentMandate` field list and
its docstrings; the Spec Kit template's sections, ID conventions and complete
absence of machine-readable structure; the Wikipedia SDD article's stub status
and edit date.

**Reported** (vendor documentation, standards abstracts, secondary write-ups, not
read from the normative text): everything concerning ReqIF, Doorstop, StrictDoc,
EARS, UBL, ECLASS, ETIM, UNSPSC, ISO 22745 (the standards are paywalled — parts
30 and 40 were not read), GoodRelations/`schema:Demand`, ACP, UCP, the academic
NL→structured work, and the vendor-selection material.

**Not attempted:** ISO/IEC/IEEE 29148 and IEEE 830 SRS structures; SysML/MBSE
requirement blocks; cXML, OAGIS, PIDX, Peppol BIS profiles; Gherkin as a spec
format; commercial RM tools (DOORS, Polarion, Jama). None seemed likely to change
the verdict, but none were checked.

## Sources

- [Spec Kit vs OpenSpec](https://intent-driven.dev/knowledge/spec-kit-vs-openspec/) · [Spec Kit vs BMAD vs OpenSpec (2026)](https://dev.to/willtorber/spec-kit-vs-bmad-vs-openspec-choosing-an-sdd-framework-in-2026-d3j) · [Kiro specs docs](https://kiro.dev/docs/specs/) · [spec-kit template](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md) · [spec-kit issue #1356 (EARS)](https://github.com/github/spec-kit/issues/1356) · [Spec-driven development (Wikipedia)](https://en.wikipedia.org/wiki/Spec-driven_development)
- [ReqIF (OMG)](https://www.omg.org/reqif/) · [ReqIF (Wikipedia)](https://en.wikipedia.org/wiki/Requirements_Interchange_Format) · [StrictDoc FAQ](https://strictdoc.readthedocs.io/en/latest/latest/docs/strictdoc_03_faq.html) · [Doorstop ReqIF issue #646](https://github.com/doorstop-dev/doorstop/issues/646) · [EARS (Wikipedia)](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax) · [EARS definitive guide (QRA)](https://qracorp.com/guides_checklists/the-easy-approach-to-requirements-syntax-ears/)
- [UBL 2.3 (OASIS)](https://docs.oasis-open.org/ubl/UBL-2.3.html) · [UBL RFQ 2.1 example](https://docs.oasis-open.org/ubl/os-UBL-2.1/xml/UBL-RequestForQuotation-2.1-Example.xml) · [ECLASS (Wikipedia)](https://en.wikipedia.org/wiki/ECLASS) · [Classification systems overview (Unite)](https://unite.eu/en-gb/support/catalogue-enrichment/classification-systems) · [ECCMA eOTD](https://eccma.org/eotd-eccma-open-technical-dictionary/) · [ISO/TS 22745-30](https://www.iso.org/standard/54000.html) · [ISO/TS 22745-40](https://www.iso.org/standard/51938.html)
- [schema.org Demand](https://schema.org/Demand) · [GoodRelations (Wikipedia)](https://en.wikipedia.org/wiki/GoodRelations) · [GoodRelations wiki](http://wiki.goodrelations-vocabulary.org/Documentation/Product_or_Service)
- [AP2 repo](https://github.com/google-agentic-commerce/AP2) · [`mandate.py`](https://github.com/google-agentic-commerce/AP2/blob/main/code/sdk/python/ap2/models/mandate.py) · [AP2 announcement (Google Cloud)](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol) · [ACP repo](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) · [UCP vs ACP vs AP2 (2026)](https://www.digitalapplied.com/blog/agentic-commerce-standards-ucp-acp-ap2-2026-merchant-guide)
- [LLMs in RE: systematic review (Frontiers)](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1519437/full) · [SLOT (arXiv 2505.04016)](https://arxiv.org/pdf/2505.04016) · [SoLM (Amazon Science)](https://www.amazon.science/blog/lightweight-llm-for-converting-text-to-structured-data) · [LLM requirements specification in IT consulting (arXiv 2507.19113)](https://arxiv.org/pdf/2507.19113) · [NL→LTL hierarchical decomposition (arXiv 2512.17334)](https://arxiv.org/pdf/2512.17334)
- [Software selection criteria template (GetApp)](https://www.getapp.com/resources/software-selection-criteria-template/) · [IT vendor selection checklist (TechnologyMatch)](https://technologymatch.com/blog/the-essential-it-vendor-selection-criteria-and-checklist) · [SaaS evaluation matrix (LeanIX)](https://www.leanix.net/en/wiki/apm/saas-evaluation) · [Shopping Companion benchmark (arXiv 2603.14864)](https://arxiv.org/pdf/2603.14864)
