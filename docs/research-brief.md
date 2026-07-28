# Research brief

Structured restatement of `brief-transcript.md`. Where the transcript is
ambiguous this document says so rather than inventing a position.

## The problem

Specs get written for two superficially different things:

- **Software / development** — "it must do this, this is the platform, these are
  the features we need."
- **Procurement** — physical goods (a 2 TB M.2 2280 NVMe for a ThinkPad, from a
  quality manufacturer, bought in the US) and digital services (a CRM: must-haves,
  nice-to-haves, deal-breakers, budget, SaaS vs. self-hosted, which communities'
  reviews to trust).

Both start the same way: a long, unstructured voice mind-dump. Being *insanely
specific* is what makes an AI agent useful on either, and voice is what makes it
practical to be that specific — ten minutes of talking captures what a form never
would.

The gap is between that mind-dump and something an agent can act on
deterministically.

## Two-stage model

1. **Stage one — mind dump.** Everything out, disorganised, possibly
   self-contradictory. No structure imposed.
2. **Stage two — structuring.** Turn it into a coherent spec. This is the step
   that makes or breaks the usefulness of whatever search or build follows.

Stage two is deliberately cheap: a small model (llama3-class) is expected to be
sufficient, because the task is reformatting rather than reasoning.

## Task one — prior art

**What already exists?** Before building anything, establish whether this is
solved. Specifically:

- Has anyone defined a *structure* for specs — a schema, not a prose template?
- Has anyone built a **bridge from natural language to structured language**
  (JSON and formats like it) for spec-writing?
- If such a bridge exists, does one bridge serve multiple domains, or is
  procurement different enough from development to need its own format?

Spec-driven development and task decomposition are both established, well-tooled
ideas; the open question is whether that tooling reaches the procurement case.

## Task two — conditional on task one

Only if task one finds nothing that meets the need: define **the base of a
specification standard** for expressing a spec in a programmatic format.

Shape sketched in the brief:

- Enumerated option sets where the domain has known values — e.g. for an online
  tech service, deployment options `SaaS` / `on-premise`, with the user able to
  mark which they are open to.
- A **separate object for user comments** alongside the structured fields, so
  nuance survives: "open to self-hosting a CRM, but only as a last resort, and
  only if there's a good backup option."
- Requirement tiers: must-have, nice-to-have, deal-breaker.
- Budget.
- Trusted review sources — named subreddits, credible reviewers — and what to
  look for in third-party reviews ("great tool but early stage").
- Optionally vendor attributes: company size, certifications (SOC and similar,
  "usually not").

## The agent in the middle — two candidate paths

Both assume voice input.

**Path A — one agent.** Voice note → multimodal model that accepts audio tokens →
structured spec. The model is given the specification as a reference and told:
the user has described requirements for a product; output this in format *X*.
Output goes straight to the search agent.

**Path B — two agents.** Voice note → transcription (Whisper, AssemblyAI,
anything) → text-level agent that converts raw transcript to the structured
format → search agent.

**Unresolved, and explicitly an engineering question rather than a design one:**
which is more reliable. The stated instinct is fewer moving parts, which favours
Path A. The counter-argument is modularity, which favours Path B — Whisper costs
almost nothing and returns in a second, and the second stage is then a very
simple text agent. Both are considered easy for a model that handles audio and
text together.

The format itself is unnamed; the brief refers to it as "format X".

## Known constraint, recorded in passing

Retailer coverage is asymmetric. Newegg and Amazon are well-scraped and easy for
agents to work with; Israeli retailers (Ivory, KSP) are geo-fenced, defended
against scraping, and have far less existing tooling. Any procurement spec needs
to carry locale, and any agent acting on one needs a route that works from
Israel.

## Order of work

Task one gates task two. Nothing gets designed until the survey says it needs to
exist.
