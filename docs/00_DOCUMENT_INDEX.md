# JARVIS — Document Index
**Owner:** Daksh Goel · **Project type:** Personal R&D / learning (not public-facing)
**Read this first.** It tells you what exists, which doc wins on conflict, and which chat to use.

---

## 1. Current state pointer

> **Phase:** 0 (Python + the agent loop)
> **Week:** 11 (Week 10 complete, 14 Dec 2026)
> **Active doc:** `06_EXECUTION_PLAN.md` → Week 10
> **Next gate:** Week 14 — explain the full tool-call cycle (request → `tool_use` → dispatch → `tool_result`) bina code dekhe
> **Repo:** `/Users/dakshgoel/Desktop/jarvis` · public from day one

*Update the four lines above every week. This is the only part of this file that changes often.*

---

## 2. Document map

| # | File | What it is | Changes? | In Project Knowledge? |
|---|---|---|---|---|
| 00 | `00_DOCUMENT_INDEX.md` | This file. Index, conflict rules, chat routing. | Weekly (state pointer) | ✅ |
| 01 | `01_PRD.md` | Vision, full capability map, architecture, safety, success criteria | Rarely | ✅ |
| 02 | `02_STACK_AND_PHASES.md` | Tech stack with alternatives + phase plan + BOM + jargon decoder | Per phase | ❌ (paste the relevant part when needed) |
| 03 | `03_LEARNING_PATH.md` | Full curriculum, Track 0–8, per-phase gates | Rarely | ❌ (paste the current phase into Tutor chat) |
| 04 | `04_WORKFLOW_AUTOMATION.md` | Tool specs for Phase 1 — **pre-v2, rescope pending (Week 13 ADR)** | Phase 1 | ❌ |
| 05 | `05_MASTER_CONTEXT.md` | JARVIS architecture, workflow, approval gates (§5), safety rules (§6). Cross-project workflow now lives in the v2 doc (see §3 below) | Monthly | ❌ |
| 06 | `06_EXECUTION_PLAN.md` | Week-by-week `[ ]` checklist | **Weekly** | ✅ |
| 07 | `07_LEARNING_STATE.md` | What Daksh actually knows: solid / shaky / not started | **Weekly** | ✅ |
| 09 | `09_PROJECT_RULES.md` | Non-negotiable philosophy and guardrails | Rarely | ✅ |
| — | `CLAUDE.md` (repo root) | Working rules for Claude Code inside this repo. The old `docs/08_CLAUDE.md` copy was removed (it was identical). | Rarely | ❌ (Claude Code only) |
| — | `LEARNING_LOG.md` | Append-only journal, one entry per session | Every session | ❌ local only (grows unbounded) |
| — | `IDEAS.md` | Parking lot: NOW / NEXT / NEVER. Replaces the Ideas chat. | On new ideas | ❌ local |
| — | `DECISIONS.md` | Dated, append-only decisions + ADRs — why X over Y | On decisions | ❌ local |
| — | `GLOSSARY.md` | Terms in Daksh's own words as he learns them | Weekly | ❌ local |
| — | `RESOURCES_TRACKER.md` | Books/courses: not started / in progress / done | Weekly | ❌ local |
| — | `COST_LOG.md` | API spend per month vs the ₹1,500 cap | Monthly | ❌ local |
| — | `BOM.md` | Hardware shopping list, prices found, what's bought | Phase 3–4 | ❌ local |
| — | `RUNBOOK.md` | How to restart/recover the Pi and services | Phase 3+ | ❌ local until Phase 3 |
| — | `EVAL_CASES.md` | 20 golden test cases for the agent | Phase 2+ | ❌ local until Phase 2 |

**Rule of thumb for Project Knowledge:** sync only the 5 ✅ files (00, 01, 06, 07, 09), per AI Dev Workflow v2. Keep local anything that only grows (logs), only matters to one phase (runbook, BOM), or is a personal scratchpad.

---

## 3. Conflict hierarchy

If two documents disagree, higher wins:

1. **`09_PROJECT_RULES.md`** — non-negotiable guardrails. Nothing overrides these.
2. **`07_LEARNING_STATE.md`** — if it says a concept is "not started," no chat should assume it. Beats every other doc on what Daksh knows.
3. **`06_EXECUTION_PLAN.md`** — task ordering and current position.
4. **`05_MASTER_CONTEXT.md`** — JARVIS workflow, approval gates, safety rules.
5. **`01_PRD.md`** — scope and architecture intent.
6. **`02_STACK_AND_PHASES.md`** / **`03_LEARNING_PATH.md`** — how and what to learn/build.
7. **`04_WORKFLOW_AUTOMATION.md`** — implementation detail for Phase 1.

**On approval gates and safety, `05_MASTER_CONTEXT.md` §5–6 is absolute** and beats anything in the PRD.

**Outside this repo:** how Daksh works on *all* projects (Vionaut, TekPOS, JARVIS, ...) lives in `~/Desktop/AI Dev Workflow v2 — Har Project Ke Liye.md`. Its JARVIS section is the source for §4 below. Inside this repo, the docs above still win.

---

## 4. Chat routing — which conversation for what

*Follows AI Dev Workflow v2 (19 Nov 2026), JARVIS section.*

| Need | Where | Model / effort | Reset |
|---|---|---|---|
| "Ye concept samajh nahi aaya" / stack traces / quiz me | **Tutor Chat** (Desktop) | Sonnet 5.5, Medium | New chat every phase |
| Weekly plan: 2 weeknight blocks (1.5h) + 1 weekend block (2h) + 1 Sunday deliverable | **Sprint Chat** (Desktop) | Sonnet 5.5, Low | New chat every 4 weeks |
| Coding sessions: Daksh writes, Claude only hints / reviews / explains | **Claude Code** | Sonnet 5.5, Medium | `/clear` per session |
| Design decisions / ADRs (**Week 13+ only**) | **Architecture Chat** (Desktop) | Opus 5.5, High | One ADR per chat, close it once approved |
| "JARVIS could also do X": parking lot, scope control | **`docs/IDEAS.md`** (a file, not a chat) | — | — |
| Sunday wrap: Tutor wrap output + Sprint wrap output, applied together | **Claude Code `/wrap-week <paste>`** | Haiku 5.5, Low | — |

- No JARVIS build-in-public before Phase 1 (v2).
- Never paste the whole `LEARNING_LOG.md` into the Tutor chat. Give only the current week's context.
- **R8 still applies** to any reviewer JARVIS itself builds: the reviewer never shares context with the planner.

---

## 5. What this project is not

- Not a product. No users, no launch date, no revenue.
- Not a race. <5 hrs/week. Missing a week is expected and budgeted for.
- **Primary output is Daksh's capability, not the software.** A working JARVIS that he can't debug is a failure. A half-built JARVIS that he fully understands is a success.
