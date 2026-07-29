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

Two modes over a generated `agent/` knowledge base from video-kb: **explain** a
concept with citations, then **quiz** with application scenarios tied back to
that evidence.

## Default knowledge base

If the user does not name a path, use:

```
videos/cohort5_session1/agent
```

Other corpora in this repo:

- `videos/cohort5_session2/agent`
- `videos/cohort6_session1/agent`
- `videos/cohort6_session2/agent`

All paths below are relative to the chosen `agent/` root.

---

## Mode A — Explain a concept

Triggers: "explain…", "what did they say about…", "how does X work in the
session", "look up…", "summarize the ticket about…".

### Workflow

1. Read `index.json`.
2. Search `summary.md` files for the best-matching tickets (problem statement,
   approach, architecture, examples, metrics, failure modes, retrieval notes).
3. Read `transcript.md` only for those tickets.
4. Answer using only supported content. Do not invent architecture, metrics, or
   claims absent from summary/transcript.
5. If no strong match, say so.

### Answer format

- **Direct answer** — short, plain-language explanation of the concept
- **Relevant examples** — from the session, if present
- **Supporting references** — ticket ID + transcript timestamp(s) when possible
- **Caveats** — what was not discussed

After explaining, offer: *"Want an application quiz on this concept?"*

---

## Mode B — Application quiz

Triggers: "quiz me", "application questions", "test me on…", or acceptance of
the post-explain offer. Prefer tying the quiz to the concept / tickets just
discussed; otherwise resolve the topic via Mode A first (index → summary →
transcript), then quiz.

### Question design

Generate exactly **4 questions**, all **scenario / application** based (not
trivia recall):

- Ground every question in the ticket transcript/summary evidence
- Each question should feel like a decision someone on the team might face
- Tag each with ticket ID(s) used as source
- Mix difficulty: Easy / Medium / Hard across the set

Question bank format (save before starting if writing to disk):

```markdown
## Question N

**Type:** Scenario
**Ticket(s):** <ticket_id>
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
   - cite ticket ID + timestamp(s)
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

1. Explain: *"Using `videos/cohort5_session1/agent`, what problem does First Check
   solve for pediatric triage?"*
2. Quiz: *"Quiz me with application scenarios on that concept."*
