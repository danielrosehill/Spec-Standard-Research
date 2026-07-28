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
| 4 | **Proposal** — task two: the format itself, as a data dictionary | `docs/` | next |
| 5 | **Render** — the proposed format as a typeset document | `typst/` → `pdf/` | after 4 |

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
