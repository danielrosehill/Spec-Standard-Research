# Spec Standard Research

Is there a **bridge from natural language to a structured spec format** — and if
not, what should the base of one look like?

The premise: AI agents are transformatively good at acting on a spec, provided
the spec is insanely specific. Voice is the practical way to get that specific —
ten minutes of talking captures what a form never would. What's missing is the
step between the mind-dump and something an agent can act on deterministically,
in JSON or a format like it.

The scope deliberately spans two cases that look different but start identically:
a **development spec** (must do this, this is the platform, these are the
features) and a **procurement spec** (a 2 TB NVMe from a quality manufacturer; a
CRM with these must-haves, these deal-breakers, this budget, SaaS preferred over
self-hosted). Whether one format serves both is itself one of the questions.

## The brief

- [`brief.mp3`](brief.mp3) — the original voice note (12:32)
- [`brief-transcript.md`](brief-transcript.md) — verbatim ASR transcript
- [`docs/research-brief.md`](docs/research-brief.md) — structured restatement

## Pipeline

The repo runs in stages, each one leaving its output on disk before the next
starts. The end product is a PDF, rendered with Typst from source held here.

| # | Stage | Output | State |
|---|---|---|---|
| 1 | **Capture** — talk through the problem | `brief.mp3` | done |
| 2 | **Context** — transcribe, then clean up into something usable cold | `brief-transcript.md`, `docs/research-brief.md` | done |
| 3 | **Survey** — task one: what already exists | [`docs/prior-art-survey.md`](docs/prior-art-survey.md) | done |
| 4 | **Proposal** — task two: the format itself, as a data dictionary | [`docs/data-dictionary.md`](docs/data-dictionary.md), [`schema/`](schema/), [`examples/`](examples/) | done |
| 5 | **Render** — the proposed format as a typeset document | `typst/` → `pdf/` | next |

**Survey verdict: nothing occupies this position, so task two is unblocked.**
The spec-driven-development wave produces prose, not data — GitHub Spec Kit's
template contains no JSON, YAML or front matter at all. Requirements engineering
has rigorous models (ReqIF, StrictDoc, EARS) but only for systems you are
building, never for things you are choosing. Procurement standards structure the
product and the transaction, assuming the requirement already resolved to a part
number. And AP2's `IntentMandate` — the most heavily backed attempt to make a
purchase intent machine-actionable — carries the entire requirement as one
free-text string, `natural_language_description`, with structure reserved for
authorisation. That string is exactly where this repo's target sits.

**Task one — prior art.** What already exists? Has anyone defined a structure for
specs, or built the natural-language-to-JSON bridge? Does one bridge serve both
the development and procurement cases?

**Task two — now unblocked.** Define the base of a specification standard: the
proposed format written out as a **data dictionary** — the fields, their types,
what each one means — plus the agent that sits between the voice note and the
search agent. Two candidate topologies are on the table (single multimodal agent
vs. transcribe-then-structure); the survey turned up independent support for the
second from the NL→structured literature, but it stays an open question.

The PDF is the data dictionary, typeset.

## The proposed format

Working name **`intentspec/0.1`** — provisional, and see the note in the
dictionary about its overlap with AP2's *Intent Mandate*.

Two layers. A domain-independent **envelope** carries what is true of wanting
anything: budget, tiers, deal-breakers, trusted sources, locale, timeline. A
**class dictionary** declares the typed attribute set for one class of subject.
That structure comes from the survey — ECLASS, ETIM and ISO 22745 all
independently concluded attribute sets are per-class — and it dissolves the
"one format or two?" question into *one envelope, many class dictionaries*.
`mode: acquire | build` is a flag on the envelope, not a second format.

Three principles carry most of the weight:

- **Structuring is lossy, and the loss must be recoverable.** `summary` keeps the
  whole intent in prose and is never dropped; every requirement carries
  `provenance.utterance`, the words actually spoken.
- **A screening gate is not a weighted criterion.** `deal_breaker` disqualifies;
  `must_have` is scored.
- **The agent may not invent.** Underspecification becomes an `open_question`
  with a stated `default_if_unanswered`.

| Path | What it is |
|---|---|
| [`docs/data-dictionary.md`](docs/data-dictionary.md) | Field-by-field dictionary — types, requiredness, meaning, and the known gaps in 0.1 |
| [`schema/`](schema/) | Normative JSON Schema (draft 2020-12) for both document types |
| [`examples/`](examples/) | Two class dictionaries and two worked specs, quoting the brief transcript verbatim as provenance |
| [`scripts/validate.py`](scripts/validate.py) | Validates examples, plus the cross-document rules JSON Schema can't express |

```bash
python3 scripts/validate.py    # needs jsonschema
```

## Conventions

- Typst source lives in `typst/`; the rendered PDF is committed to `pdf/`.
  It cannot go in `build/` or `dist/` — the global gitignore drops both.
- Markdown in `docs/` is the working record and the source of truth; the Typst
  document is a rendering of it, not a parallel draft.

## A note on the audio

`brief.mp3` doubles as a sample of the ThinkPad's internal microphone after gain
control was added at boot, recorded next to a running white-noise machine (the
apartment borders a construction site). Export settings for this kind of
recording are worked out separately in
[Audacity-Transcription-Export-Presets](https://github.com/danielrosehill/Audacity-Transcription-Export-Presets).
