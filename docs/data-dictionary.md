# The format — data dictionary

Task two of [`research-brief.md`](research-brief.md), justified by
[`prior-art-survey.md`](prior-art-survey.md).

Working name **`intentspec`**, version `0.1`. Files are `*.spec.json`; the media
type would be `application/vnd.intentspec+json`. The name is provisional and
collides conceptually with AP2's *Intent Mandate* — deliberately, since this
format is designed to feed one, but if that reads as confusing rather than
continuous it should be renamed before anything depends on it.

Normative schemas: [`schema/intentspec-0.1.schema.json`](../schema/intentspec-0.1.schema.json)
and [`schema/classdict-0.1.schema.json`](../schema/classdict-0.1.schema.json).
Worked examples in [`examples/`](../examples/), validated against both.

---

## Design in one page

**Two layers.** A domain-independent **envelope** carries everything that is true
of wanting anything — budget, tiers, deal-breakers, trusted sources, locale,
timeline. A **class dictionary** declares the typed attribute set for one class of
subject — an NVMe drive, a CRM, a web app. This is the survey's central
structural finding: ECLASS, ETIM and ISO 22745 all independently concluded that
attribute sets are per-class, and it dissolves the brief's "one format or two?"
question into **one envelope, many class dictionaries**.

**Two modes, one envelope.** `mode: "acquire"` (find an existing thing) and
`mode: "build"` (make a new thing) share the envelope. They differ in which class
dictionary applies and in which optional sections carry meaning — `search_scope`
and `vendor` are inert when building; `acceptance` is inert when acquiring. The
development/procurement split is a *mode flag*, not a second format.

**Structuring is lossy, and the loss must be recoverable.** Two mechanisms.
`summary` keeps the whole intent in prose, as AP2 does, and is never dropped.
Every individual requirement carries `provenance.utterance` — the words the
requester actually said — so any field can be audited back to the mind-dump. A
field the requester never spoke to is marked `provenance.derived: true`.

**Screening gates are not weighted criteria.** `tier: "deal_breaker"`
disqualifies at screening; `tier: "must_have"` is scored and heavily weighted.
The vendor-selection literature keeps these apart and the brief conflated them.

**The agent may not invent.** Anything underspecified goes in `open_questions`
rather than being filled with a plausible value. This is spec-kit's
`[NEEDS CLARIFICATION: …]` sentinel promoted from a grep-able string to a field.

---

## Document type 1 — the spec

### Top level

| Field | Type | Req. | Description |
|---|---|:--:|---|
| `spec_version` | string, const `intentspec/0.1` | ● | Format identifier and version. |
| `id` | string (UUID) | ● | Stable identity. Survives every revision — the ReqIF lesson: identity that changes cannot be traced. |
| `revision` | integer ≥ 1 | ● | Increments on each edit. `id` + `revision` is the citable reference. |
| `created` | string (date-time) | ● | ISO 8601. |
| `updated` | string (date-time) | | ISO 8601. Absent on revision 1. |
| `mode` | enum `acquire` \| `build` | ● | Find an existing thing, or make a new one. |
| `class` | string (class id) | ● | Which class dictionary governs `class_attributes`. Dotted, e.g. `hardware.storage.ssd.nvme`. |
| `title` | string | ● | Short human label. Not parsed. |
| `summary` | string | ● | The intent in prose, agent-generated and requester-confirmed. **Never dropped, never superseded by the structured fields.** |
| `status` | enum `draft` \| `confirmed` \| `active` \| `fulfilled` \| `abandoned` | ● | `confirmed` means a human approved the structuring. Agents should refuse to act on `draft`. |
| `source` | object | | Provenance of the spec as a whole → below. |
| `requester` | object | | Who wants it → below. |
| `context` | object | | Where and when they are → below. |
| `budget` | object | | → below. |
| `quantity` | object | | → below. |
| `timeline` | object | | → below. |
| `requirements` | array\<Requirement> | ● | The core. May be empty only while `status: "draft"`. |
| `exclusions` | array\<Exclusion> | | Explicitly ruled out. |
| `prior_art` | array\<PriorArt> | | What they have already tried. |
| `fixed_attributes` | object | | Attribute values already determined and not open to trade-off. Keys defined by the class dictionary → below. |
| `trusted_sources` | array\<TrustedSource> | | Whose opinion counts. |
| `review_checks` | array\<ReviewCheck> | | What to look for in third-party coverage. |
| `vendor` | object | | Constraints on who makes it. `acquire` mode only. |
| `search_scope` | object | | Where to look. `acquire` mode only. |
| `acceptance` | array\<AcceptanceCriterion> | | How "done" is judged. `build` mode only. |
| `output` | object | | What the requester wants back → below. |
| `open_questions` | array\<OpenQuestion> | | Underspecification, made explicit. |
| `notes` | string | | Anything the format has no home for. Its recurring use is a signal to extend the format. |

### `source` — provenance of the spec

| Field | Type | Description |
|---|---|---|
| `medium` | enum `voice` \| `text` \| `conversation` \| `document` | How the intent was captured. |
| `uri` | string | Pointer to the original artefact (the audio file). |
| `transcript_uri` | string | Pointer to the transcript, if `medium: "voice"`. |
| `captured_at` | string (date-time) | When the requester spoke, not when the JSON was written. |
| `pipeline` | array\<object> | Ordered record of what processed it: `{ stage, tool, model, version }`. Lets a bad structuring run be attributed and re-run. |

### `requester`

| Field | Type | Description |
|---|---|---|
| `name` | string | |
| `role` | string | Free text — "sole trader", "IT lead". Bears on vendor expectations. |
| `organisation` | string | |
| `on_behalf_of` | string | When the spec is written for someone else. |

### `context`

| Field | Type | Description |
|---|---|---|
| `country` | string (ISO 3166-1 alpha-2) | Where the requester is. |
| `city` | string | |
| `currency` | string (ISO 4217) | Default for `budget` if unset there. |
| `languages` | array\<string> (BCP 47) | |
| `availability_windows` | array\<object> | `{ from, to, country, notes }` — periods when a *different* market is reachable. |

`availability_windows` is not decoration. "I'm in Israel, but I'll be in the US
for three weeks this summer" is what makes US retailers a legitimate answer and
Israeli ones optional, and it is invisible to every existing format surveyed.

### `budget`

| Field | Type | Description |
|---|---|---|
| `currency` | string (ISO 4217) | |
| `target` | number | What they expect to pay. |
| `max` | number | Hard ceiling. Exceeding it is a screening failure. |
| `period` | enum `one_time` \| `monthly` \| `annual` | |
| `basis` | enum `total` \| `per_user` \| `per_unit` \| `per_seat` | |
| `flexibility` | enum `hard` \| `soft` \| `negotiable` | Whether `max` is real. |
| `notes` | string | |

### `quantity`

| Field | Type | Description |
|---|---|---|
| `value` | number | |
| `unit` | string | UCUM where one applies, else free text. |
| `min` / `max` | number | For ranges. |

### `timeline`

| Field | Type | Description |
|---|---|---|
| `needed_by` | string (date) | |
| `urgency` | enum `immediate` \| `weeks` \| `months` \| `exploratory` | |
| `blocking` | string | What is held up until this resolves. |

### `fixed_attributes`

A map of class-dictionary attribute keys to values, for attributes the situation
has already settled. The agent treats these as given and does not score them.

The boundary against `tier: "deal_breaker"` is the line between a **fact** and a
**choice**. The laptop's slot is M.2 2280 — that is a fact, and a drive that
isn't one is not a worse candidate but a category error; it belongs in
`fixed_attributes`. "Must not be QLC NAND" is a choice the requester made and
could revisit, so it belongs in `requirements` with a tier, a rationale and
provenance.

Keeping them apart matters because the two behave differently under pressure:
when nothing meets the spec, an agent may legitimately come back and ask about a
deal-breaker, and may never ask about a fact.

### Requirement

The unit of the format. One requirement is one thing the requester wants,
expressed both as a sentence and — where possible — as a machine-testable
constraint.

| Field | Type | Req. | Description |
|---|---|:--:|---|
| `id` | string, `REQ-###` | ● | Stable within the spec. |
| `statement` | string | ● | Controlled natural language. EARS-influenced: *The `<subject>` shall `<response>`*, optionally prefixed `While <state>` / `When <trigger>` / `Where <feature>`. Always readable standalone. |
| `tier` | enum `deal_breaker` \| `must_have` \| `nice_to_have` \| `indifferent` | ● | `deal_breaker` disqualifies at screening. `must_have` is scored and weighted. `indifferent` records that the requester was asked and did not care — which stops it being asked again. |
| `weight` | number 0–1 | | Relative importance within its tier. Meaningless for `deal_breaker`. |
| `attribute` | string | | Key in the class dictionary, when the requirement reduces to an attribute constraint. Absent for requirements that don't. |
| `operator` | enum `eq` `neq` `gte` `lte` `gt` `lt` `in` `not_in` `contains` `exists` `between` | | Required if `attribute` is set. |
| `value` | any | | Scalar, array (for `in`/`not_in`), or two-element array (for `between`). |
| `unit` | string | | |
| `value_notes` | object\<string, string> | | **Per-option commentary.** Maps an entry in `value` to the requester's remark about it. This is the brief's "separate object for user comments", and it is where nuance that would otherwise be lost survives: `{"self_hosted": "last resort, and only with a good backup story"}`. |
| `rationale` | string | | Why they want it. Distinct from the requirement. |
| `provenance` | object | ● | → below. |
| `verification` | object | | → below. |
| `depends_on` | array\<string> | | Other `REQ-###` ids that must hold for this to apply. |

### `Requirement.provenance`

| Field | Type | Req. | Description |
|---|---|:--:|---|
| `utterance` | string | | Verbatim quote from the transcript. Absent only when `derived: true`. |
| `char_start` / `char_end` | integer | | Offsets into `source.transcript_uri`. Enables highlighting the source of any field. |
| `derived` | boolean | ● | `true` = inferred by the agent, not stated. Anything `derived` should be reviewable in bulk. |
| `confidence` | number 0–1 | | The structuring agent's own confidence. Low confidence plus `derived` is the signal to raise an `open_question` instead. |

### `Requirement.verification`

| Field | Type | Description |
|---|---|---|
| `method` | enum `vendor_claim` \| `documentation` \| `third_party_review` \| `hands_on` \| `certification` \| `benchmark` | How the claim gets checked. |
| `evidence_required` | array\<string> | What would satisfy it: "SOC 2 Type II report", "PoC log", "sustained write benchmark". |
| `sufficient` | enum `any` \| `all` | Whether one piece of evidence closes it or all listed are needed. |

The distinction matters because a vendor's marketing page satisfying
`vendor_claim` is not the same evidence as `hands_on`, and the requester usually
knows which they will accept.

### Exclusion

| Field | Type | Description |
|---|---|---|
| `id` | string, `EXC-###` | |
| `scope` | enum `vendor` \| `product` \| `technology` \| `category` \| `country` | What kind of thing is being ruled out. |
| `target` | string | The thing. |
| `hardness` | enum `hard` \| `soft` | `hard` disqualifies; `soft` penalises. |
| `reason` | string | |
| `provenance` | object | Same shape as `Requirement.provenance`. |

Exclusions are separate from `tier: "deal_breaker"` requirements on purpose. A
deal-breaker is a property a candidate must not have; an exclusion names a
specific candidate or family. "No budget brands" is an exclusion; "must sustain
2 GB/s writes" is a requirement.

### PriorArt

| Field | Type | Description |
|---|---|---|
| `name` | string | |
| `outcome` | enum `rejected` \| `outgrown` \| `current` \| `evaluated` \| `abandoned` | |
| `reason` | string | Why it didn't work — usually the highest-signal content in the whole spec. |
| `period` | string | Roughly when. |

### TrustedSource

| Field | Type | Description |
|---|---|---|
| `type` | enum `subreddit` \| `forum` \| `publication` \| `person` \| `benchmark` \| `certification_body` \| `community` | |
| `identifier` | string | `r/DataHoarder`, a URL, a handle. |
| `weight` | number 0–1 | How much their view counts. |
| `notes` | string | |

### ReviewCheck

| Field | Type | Description |
|---|---|---|
| `question` | string | What to go looking for: "has anyone called it early-stage or unstable?" |
| `concern` | enum `maturity` \| `reliability` \| `support` \| `vendor_stability` \| `hidden_cost` \| `lock_in` \| `security` \| `performance` | |
| `disqualifying` | boolean | Whether a confirmed hit kills the candidate or just weighs against it. |

### `vendor` — `acquire` mode only

| Field | Type | Description |
|---|---|---|
| `min_size` | enum `any` \| `startup` \| `established` \| `enterprise` | |
| `certifications_required` | array\<string> | |
| `certifications_preferred` | array\<string> | |
| `exclude_countries` | array\<string> (ISO 3166-1) | |
| `quality_tier` | enum `any` \| `value` \| `quality` \| `premium` | Captures "not a budget brand, a quality manufacturer" without pretending it is measurable. |
| `notes` | string | |

### `search_scope` — `acquire` mode only

| Field | Type | Description |
|---|---|---|
| `channels` | array\<string> | Retailers or marketplaces to search. |
| `exclude_channels` | array\<string> | |
| `regions` | array\<string> (ISO 3166-1) | Which markets are in play — usually derived from `context`. |
| `notes` | string | Where reachability is the issue: geo-fencing, anti-scraping, thin local coverage. |

### `acceptance` — `build` mode only

| Field | Type | Description |
|---|---|---|
| `id` | string, `AC-###` | |
| `statement` | string | Given/When/Then or a measurable outcome. |
| `measurable` | boolean | Whether it can be checked without judgement. |
| `satisfies` | array\<string> | `REQ-###` ids this demonstrates. |

### `output`

What the requester wants handed back. Absent this, agents default to prose essays.

| Field | Type | Description |
|---|---|---|
| `format` | enum `ranked_list` \| `comparison_table` \| `single_recommendation` \| `shortlist` \| `report` | |
| `count` | integer | "Give me the three best options." |
| `justification_required` | boolean | "Tell me why they're good." |
| `comparison_axes` | array\<string> | Columns, if a table. |
| `include_rejected` | boolean | Whether to show what was screened out and why. Cheap to produce and the main defence against a silently wrong screening gate. |

### OpenQuestion

| Field | Type | Description |
|---|---|---|
| `id` | string, `OQ-###` | |
| `question` | string | Asked of the requester, not rhetorical. |
| `blocking` | boolean | Whether work can proceed without an answer. |
| `relates_to` | array\<string> | `REQ-###` / `EXC-###` ids. |
| `default_if_unanswered` | any | What will be assumed, stated in advance. |

---

## Document type 2 — the class dictionary

One per class of subject. This is ISO 22745's *identification guide* idea —
a declaration of which properties a description of this class must supply — with
ECLASS's per-class attribute sets and ReqIF's self-describing typing.

| Field | Type | Req. | Description |
|---|---|:--:|---|
| `classdict_version` | string, const `classdict/0.1` | ● | |
| `class` | string | ● | Dotted identifier, e.g. `software.saas.crm`. |
| `extends` | string | | Parent class. Attributes are inherited and may be narrowed, never widened. |
| `title` | string | ● | |
| `description` | string | | |
| `applies_to_modes` | array\<enum> | ● | `acquire`, `build`, or both. |
| `attributes` | array\<Attribute> | ● | |
| `external_mappings` | object | | → below. |

### Attribute

| Field | Type | Req. | Description |
|---|---|:--:|---|
| `key` | string | ● | Referenced by `Requirement.attribute` and keyed in `class_attributes`. |
| `label` | string | ● | Human name. |
| `datatype` | enum `string` \| `number` \| `integer` \| `boolean` \| `enum` \| `quantity` \| `date` \| `uri` | ● | |
| `unit` | string | | Canonical unit for `quantity`. Values in specs are stored in this unit. |
| `enum_values` | array\<string> | | Required when `datatype: "enum"`. |
| `cardinality` | enum `single` \| `multi` | ● | |
| `required_for_spec` | boolean | ● | **The identification-guide bit.** True means a spec of this class is incomplete without it — the structuring agent must either fill it or raise an `open_question`. |
| `operators` | array\<enum> | ● | Which comparisons are meaningful. Prevents `gte` on a colour. |
| `description` | string | | |
| `maps_to` | object | | External identifier: `{ standard, id, uri }` — an ECLASS property IRN, an ETIM feature code, a schema.org property. |

### `external_mappings`

| Field | Type | Description |
|---|---|---|
| `unspsc` | string | Eight-digit commodity code. |
| `eclass` | string | Eight-digit class key. |
| `etim` | string | Class code. |
| `schema_org` | string | `Product`, `SoftwareApplication`, … |
| `eotd` | string | ECCMA concept identifier. |

Mappings are advisory. They exist so a spec can be *translated outward* into
UBL, a `schema:Demand`, or an AP2 `IntentMandate` without the translator
guessing. Nothing in the format requires that a mapping exist.

---

## How it is produced — the agent contract

The survey found independent support for the brief's **Path B** (transcribe, then
structure) from the NL→structured literature, where the recurring architecture is
an LLM emitting a constrained JSON intermediate followed by deterministic
conversion — chosen precisely so that schema validation can check completeness.
Combined with the brief's own preference for fewer moving parts pulling the other
way, the honest position is that Path B is better supported by evidence and Path A
better supported by intuition, and this is settled by measurement, not argument.

Either way the structuring agent's contract is the same:

1. **Fill `summary` first**, and confirm it with the requester before anything
   else. It is the consent artefact.
2. **Never invent a value.** Underspecified → `open_questions`, with
   `default_if_unanswered` stated.
3. **Attach provenance to every requirement.** Verbatim utterance where one
   exists; `derived: true` where none does.
4. **Honour `required_for_spec`.** Every such attribute in the class dictionary
   is either filled or raised as an open question. This is what makes a spec
   *complete* rather than merely valid.
5. **Emit contradictions rather than resolving them.** A mind-dump legitimately
   contains "I want SaaS" and "I'd self-host if I had to". That is a
   `value_notes` entry, not a conflict to be silently arbitrated.
6. **Validate before returning.** The spec must pass
   `schema/intentspec-0.1.schema.json`.

## Known gaps in 0.1

- **No scoring model.** The format states weights and tiers but does not define
  how a candidate is scored against them. That is deliberate — scoring is the
  consuming agent's business — but it means two agents can rank differently from
  the same spec.
- **No revision diff.** `revision` increments but nothing expresses what changed.
  OpenSpec's ADDED/MODIFIED/REMOVED delta idea would fit here.
- **`quality_tier` is unfalsifiable.** "Quality manufacturer, not a budget
  brand" is real and universally understood and has no measurable definition.
  It is recorded honestly as a vague enum rather than dressed up.
- **Class dictionaries have no registry.** Nothing says who defines
  `software.saas.crm` or how two people's versions reconcile. ECLASS solves this
  with a governing body; a single user solves it with a folder.
- **Multi-item specs are out of scope.** One spec, one subject. "Lots of
  different bits and pieces" is several specs, not one with an array.
