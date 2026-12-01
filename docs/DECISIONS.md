# JARVIS — Decisions Log
**Append-only. Newest at the bottom. Never edit an old entry; add a new one that supersedes it.**
Format: `YYYY-MM-DD — title` → Decision · Why · Consequences.

---

## 2026-11-19 — Adopt AI Dev Workflow v2 for JARVIS
- **Decision:** JARVIS follows the JARVIS section of `~/Desktop/AI Dev Workflow v2 — Har Project Ke Liye.md`.
  - Weekly loop: Sprint chat plans 2×1.5h weeknight blocks + 1×2h weekend block + 1 Sunday deliverable.
  - Daksh writes the code; Claude Code only hints, reviews and explains.
  - Tutor chat is new every phase, Sprint chat new every 4 weeks, Architecture chat one ADR per chat from Week 13.
  - Ideas chat is replaced by `docs/IDEAS.md`.
  - Sunday wrap runs through `/wrap-week`.
  - Only 00, 01, 06, 07, 09 are synced to the Desktop project.
- **Why:** the whole dev loop moved into Claude Code skills. Long-running chats grow and go stale; files don't.
- **Consequences:** applied to the docs on 2026-12-01 (see below).

## 2026-11-30 — Vionaut is being rebuilt (facts JARVIS docs depend on)
- **Decision (Daksh's, recorded here):** Vionaut is being rebuilt from scratch with no old code reused.
  - `~/Desktop/vionaut` = the new rebuild (spec stage; folder created 24 Nov 2026).
  - `~/Desktop/vionaut2` = the old app, still live on the Play Store, to be replaced.
  - Kept the same: Play Console account, upload key, package name, Railway hosting, MongoDB Atlas, Gemini (different model).
- **Why:** many features changed, so a rewrite was preferred over a migration.
- **Consequences:**
  - Old Vionaut `docs/11_EXECUTION_PLAN.md` was archived (18 Nov 2026), and the 19-doc list in older JARVIS docs is stale.
  - The old and new apps share Railway + Atlas, so R21 covers both until the old app is retired.

## 2026-12-01 — Docs brought in line with v2
- **Decision:**
  - `05_MASTER_CONTEXT.md` slimmed to JARVIS only. The full old version is in `docs/archive/05_MASTER_CONTEXT_pre-v2.md`. §5 gates and §6 safety were kept word-for-word, with † marks on EAS and PM2 rows for review.
  - `docs/08_CLAUDE.md` removed (identical to root `CLAUDE.md`).
  - `04` got a pre-v2 banner.
  - `00` routing rewritten for v2.
  - R13 now points to `IDEAS.md`.
- **Decision:** docs-only commits (files under `docs/`, plus root `CLAUDE.md`) may go directly to main, and `/wrap-week` may push them (`/wrap-week` itself only touches `docs/`). Code always goes on `feat/<name>`.
  - **Why:** solo repo, no CI, no deploy; a bad doc commit is one `git revert` away. Branching every weekly checkbox tick is ceremony at <5 hrs/week. Code on branches builds the branch → merge habit v2 uses everywhere.
- **Decision:** Week 10 deliverable parses JARVIS `docs/06_EXECUTION_PLAN.md` instead of Vionaut `docs/11_EXECUTION_PLAN.md`.
  - **Why:** the Vionaut file is archived; JARVIS `06` has known markers and no R21 risk.
- **Decision:** v2's DoD tools (`ruff`, `mypy`, `pytest`) come in with the curriculum (mypy ~Week 11, pytest Week 14), not all on day 1.
  - **Why:** CLAUDE.md "no code the owner can't read" and JIT learning.
- **Deferred to Week 13 (Architecture chat ADR): rescope Phase 1 and the Phase 2 marketing agent.** Inputs:
  1. The copy-paste loop that Phase 1 was built to automate no longer exists.
  2. The v2 RN feature loop already does a fresh-context subagent review (R8); the generic daily loop still self-audits in-session.
  3. v2 denies Claude `eas build`, `eas submit` and `eas update`, but JARVIS docs plan EAS tools.
  4. `claude -p` would draw from the same Pro weekly limit as all dev work.
  5. Notion is no longer in the workflow (affects W14 `read_notion_page`, W20).
  6. TekPOS deploy steps are unwritten; the Hostinger/PM2 tools are unverified.
  7. What is still manual under v2: the phone path, the marketing pipeline, Sunday hygiene, and "status?" while away from the laptop.
  8. Old and new Vionaut share Railway + Atlas.
