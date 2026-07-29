---
name: video-kb-learn
description: >
  Query a video-kb agent knowledge base to explain concepts from Demo Day /
  Maven session recordings, then run application-based quizzes grounded in the
  same tickets. Use when the user asks to explain, look up, or understand a
  concept from the video KB; when they say "quiz me", "application questions",
  or "test me" on a session concept; or when they point at videos/*/agent/.
---

# Video KB Learn

Two modes over the video-kb `agent/` corpora: **explain** a concept with
citations, then **quiz** with application scenarios tied back to that evidence.

## Knowledge bases (use all by default)

Search **all** of these unless the user names a specific session:

```
videos/cohort5_session1/agent
videos/cohort5_session2/agent
videos/cohort6_session1/agent
videos/cohort6_session2/agent
```

These are text artifacts (`index.json`, `summary.md`, `transcript.md`) — read
them freely; do not wait for a single default path. If the user scopes to one
session, limit to that `agent/` only.

Cite hits as `<agent-path> / <ticket_id>` (e.g.
`videos/cohort5_session1/agent` / `013-first-check-…`).

---

## Mode A — Explain a concept

Triggers: "explain…", "what did they say about…", "how does X work in the
session", "look up…", "summarize the ticket about…".

### Workflow

1. Read every `index.json` under the corpora above (in parallel is fine).
2. From titles/keywords, shortlist matching tickets across sessions; open their
   `summary.md` files (problem statement, approach, architecture, examples,
   metrics, failure modes, retrieval notes).
3. Read `transcript.md` only for the best-matching tickets.
4. Answer using only supported content. Do not invent architecture, metrics, or
   claims absent from summary/transcript.
5. If several sessions cover the topic, note which sessions contribute. If no
   strong match, say so.

### Answer format

- **Direct answer** — short, plain-language explanation of the concept
- **Relevant examples** — from the session(s), if present
- **Supporting references** — agent path + ticket ID + transcript timestamp(s)
- **Caveats** — what was not discussed

After explaining, offer: *"Want an application quiz on this concept?"*

---

## Mode B — Application quiz

Triggers: "quiz me", "application questions", "test me on…", or acceptance of
the post-explain offer. Prefer tying the quiz to the concept / tickets just
discussed; otherwise resolve the topic via Mode A first (all indexes →
summaries → transcripts), then quiz.

### Question design

Generate exactly **4 questions**, all **scenario / application** based (not
trivia recall):

- Ground every question in ticket transcript/summary evidence (any corpus)
- Each question should feel like a decision someone on the team might face
- Tag each with agent path + ticket ID(s) used as source
- Mix difficulty: Easy / Medium / Hard across the set

Question bank format (save before starting if writing to disk):

```markdown
## Question N

**Type:** Scenario
**Source:** <agent-path> / <ticket_id>
**Topics:** <comma-separated>
**Difficulty:** Easy | Medium | Hard

**Scenario:**
<2–4 sentence realistic situation>

**Question:**
<What should they do / how would they apply the concept?>

**Model answer outline:**
- <point grounded in transcript>
- <point grounded in transcript>
```

### Run the quiz

1. Present **one question at a time** — scenario + question only (hide type,
   difficulty, model outline until feedback).
2. On answer (or "skip" / "I don't know"): give feedback —
   - what they got right
   - gaps, with why it matters
   - model outline
   - cite agent path + ticket ID + timestamp(s)
   - score out of 10
3. Continue to the next question without asking permission.
4. After question 4, give a short session summary: total score, one strength,
   one area to review, and which tickets to re-read.

### Rules

- Questions and model answers must be supportable from the KB; if the transcript
  does not cover a scenario angle, do not invent product details.
- Prefer application over definitions.
- Honest scoring; teach, do not just grade.

---

## Pitch-friendly demo prompts

Use these when demonstrating in ~2 minutes:

1. Explain: *"Across the Demo Day knowledge bases, what problem does First Check
   solve for pediatric triage?"*
2. Quiz: *"Quiz me with application scenarios on that concept."*
