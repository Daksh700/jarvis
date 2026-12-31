# JARVIS — Learning State
**Purpose:** the honest record of what Daksh actually knows right now. **Every chat in this project must read this before explaining anything.**

**Why this file exists:** the first version of the JARVIS plan assumed knowledge that wasn't there, and the whole plan had to be rewritten. This file makes that failure impossible to repeat.

---

## How to use

Update **every week**, at the end of the session. Be brutally honest — an inflated entry here produces explanations that go over your head, which is exactly the problem this solves.

**Levels:**
- 🔴 **Not started** — no exposure
- 🟠 **Copy-paste** — can make it work by following instructions, cannot explain why
- 🟡 **Shaky** — understand the idea, fumble the details, need to look things up constantly
- 🟢 **Solid** — can explain it to someone else and debug it without help
- 🔵 **Deep** — understand the layer below it too

**The honesty test for 🟢:** could you explain this to a junior dev without looking anything up? If no, it's 🟡.

---

## Instructions to any AI reading this file

1. **Never assume a skill above the level listed here**, even if the project stack implies it. Daksh uses Prisma daily and SQL is 🟡 — that combination is normal and expected.
2. When explaining, target one level above current: for 🟠, explain the mental model; for 🟡, explain the edge cases; for 🟢, skip to the point.
3. If a task needs a 🔴/🟠 skill, **say so before giving the solution.** "Ye karne se pehle ek cheez samajhni hogi..." is more useful than working code.
4. Never hand over code that requires an unlisted skill without flagging it.

---

## Current state — last updated: **Week 11 (31 Dec 2026)** — first typed code: Pydantic, mypy, httpx, `list_prs.py`
### Foundations (Track 0)
| Skill | Level | Notes |
|---|---|---|
| Terminal / shell | 🟡 | Pipes, redirection (`1>`/`2>`/`2>&1`), exit codes, `chmod`, `PATH` clear. Still shaky on: `PATH` modification. |
| Bash scripting | 🟠 | Can read and write simple scripts. Knows `set -x`, `chmod +x`, `#!/bin/bash`. `status.sh` written and working. |
| Git — daily commands | 🟡 | add/commit/push/branch/merge comfortable. Relative refs (`HEAD^`, `HEAD~3`) clear. Wk9: sirf Python files selectively `git add` kiye (docs alag), `git status` poori list padhke `.DS_Store` tracked hona pakda aur `git rm --cached` se untrack kiya. Wk10: pehli baar `feat/` branch, PR, squash merge. `git pull` ka "Already up to date" aur `git branch -d` ka warning dekhke pakda ki PR abhi merge nahi hua tha. Wk11: second `feat/` branch, draft PR, squash merge (#2); verified the merge afterwards with `git pull` + `git log`. Checked that `.env` is ignored with `git status` and `git check-ignore -v .env`. |
| Git — mental model | 🟡 | Commits as snapshots+pointers, branches as pointers clear. `reflog` vs `git log` understood. Rebase mental model solid. Still shaky: merge conflicts in complex scenarios. |
| HTTP / REST | 🟡 | Status codes, headers, CORS clear (Vionaut endpoints curl se dekhe). Idempotency vague. Wk11: `httpx` `get`/`params`/`headers=`/`json()`; `raise_for_status()` must be called explicitly. Saw on a real private repo: no token gives 404 (not 401), a wrong token gives 401 even on a public repo. |
| Auth (JWT/OAuth/API keys) | 🟡 | Bearer token flow clear (Clerk secret → user → session → JWT → header, curl se verify). Clerk internals aur OAuth abhi nahi. Login (bcrypt compare + JWT) aur Bearer header check sahi padhe (Gate, Wk8). Wk11: fine-grained GitHub token (read-only, one repo, with expiry) kept in `.env`, read with `os.environ.get`. |
| Webhooks | 🟠 | Vionaut has one (Clerk→Svix); mechanism unclear |
| SQL | 🟡 | SELECT/JOIN/GROUP BY, 3 TekPOS Prisma queries raw SQL mein compare kiye. Gap: indexes ka hands-on, query plans. |
| Database concepts (indexes, transactions, ACID) | 🟡 | `$transaction` ka purpose clear (BEGIN/COMMIT/ROLLBACK). Interactive transaction ka default timeout 5000 ms — debugger se andar rukne pe expire hoti hai (Week 8). Indexes, ACID, N+1 conceptually covered, hands-on nahi.  `tx` (interactive transaction ka client) Gate mein miss hua, Tutor mein clear.|
| Docker | 🟡 | Image vs container vs volume clear. Compose + named volume + `pg_dumpall` hands-on kiya. |
| Linux / servers / SSH | 🟠 | Concepts clear (`authorized_keys`, `known_hosts`, `systemctl`, `rwx`). Hands-on SSH pending — no server to practice on. |
| Networking (ports, TCP, DNS) | 🟠 | |
| How programs run (process/thread/memory) | 🟠 | |
| Concurrency vs parallelism | 🟠 | |
| Testing (unit/integration, pytest) | 🔴 | |
| Debugging with a debugger | 🟠 | VS Code: breakpoint, F10, Continue, Variables, Call Stack, Debug Console, logpoint. TekPOS ka planted bug (purchase return, galat variable) pakda, `git diff` se verify. Har step guided tha — solo bug baaki, tab 🟡. |
| Reading stack traces | 🟠 | Prisma error mein "kahan" (file:line:col) aur "kyun" (message) alag padh leta hai. Gap: code bug vs environment side effect (timeout) alag kaise pakdein. |
| Reading code Claude wrote | 🟡 | Gate (Wk8): 30 lines mein 6 N (20%), pass. Simple handlers (null check, early return, query, 401/404) sahi padhe. Gaps: tokens skip (`?.`, `!`, `tx`) aur 3 galat beliefs. Self-score 0 N tha, real 6 N: "U" likhne ki feeling aur asli samajh match nahi karte. Unknown helper pe guess karne ki jagah F12 / hover use karna hai. |
| Security / secrets management | 🟡 | Uses `.env`; no threat model |

### Languages
| Skill | Level | Notes |
|---|---|---|
| JavaScript / TypeScript | 🟡 | Ships React Native + Express; learned path-following with AI help  Gate (Wk8): `?.`, non-null `!`, `Promise<void>`, Node server mein `async` ka matlab — ye gaps the, Tutor mein clear kiye. Wk9: `await` pe function pause hota hai, Node nahi: ye khud explain kiya. Timer/Promise (`resolve`) ke andar kya hota hai, usme hint chahiye tha. |
| React / React Native | 🟡 | Vionaut is live on Play Store |
| Python | 🟠 | Wk9: ABS Ch. 1–3 type along. `'42' + 3` TypeError (JS chupke `"423"` banata), `input()` hamesha string, `/` float aur `//` integer, indentation hi block hai, `if/elif/else`, `for ... in range()`, `while`, `break`. Even-numbers loop khud likha, `uv run` se chalaya. `uv` = `npm` jaisa, venv = per-project `node_modules`, `pyproject.toml` (list) vs `uv.lock` (exact versions), `.venv` commit nahi hota. Wk10: ABS (3rd ed.) Ch. 6–8 aur Ch. 10 (`open`/`with`, `read` vs `readlines`). `plan_counts.py` khud likhi (`with open`, line pe loop, `strip`/`startswith`, dict se counts). Edge cases (indented lines, unknown marker pe `KeyError`) review mein pakde gaye, khud nahi soche. Gap: badi file mein indentation, `[build-system]` aur `[project.scripts]` ka matlab; script cwd-relative path use karti hai, alag folder se chalane pe kya hota hai test nahi kiya. Wk11: skimmed Tutorial Ch. 4/8/9 in the REPL (default args evaluated once, `*args`/`**kwargs`, `try/except/else/finally`, classes, `self`, `@dataclass`). Self-reported shaky at the time: mutable-default prediction, truthiness of `[]`, class variable shared by instances. He says these are clear now; not re-tested yet (Week 12 spaced review). |
| Async Python | 🔴 | |
| Pydantic / type hints | 🟠 | Wk11: wrote `User`/`PullRequest` models (nested model, `model_validate`, extra keys ignored, `ValidationError`) and a typed `fetch_prs(repo: str, token: str | None) -> list[PullRequest]`. mypy: checks hints not runtime; top-level code is checked, an unannotated function body is skipped; it missed a variable that only existed inside an `if` (`UnboundLocalError`). Needed hints to find that bug and to restructure `headers`; not solo. Gap: `str | None` vs `= None` default in a model was not used in the final script. |
| Bash | 🟠 | |
| C / C++ (Arduino, ESP32) | 🔴 | Phase 4 |

### AI / agents
| Skill | Level | Notes |
|---|---|---|
| Prompting (practical) | 🟡 | Runs a real multi-step Claude Desktop → Claude Code workflow daily |
| Claude Code (interactive) | 🟡 | Plan mode → review → execute flow is established |
| Claude Code (headless / `-p`) | 🔴 | |
| LLM APIs (Messages, streaming) | 🔴 | |
| Tool / function calling | 🔴 | |
| Agent loop | 🔴 | |
| MCP | 🔴 | |
| Embeddings / vector search | 🔴 | |
| RAG | 🔴 | |
| Evals | 🔴 | |
| Prompt injection / agent security | 🔴 | |
| How transformers work | 🔴 | |

### Hardware / voice (Phases 3–4)
| Skill | Level |
|---|---|
| Raspberry Pi / Linux SBC | 🔴 |
| Home Assistant | 🔴 |
| Audio fundamentals (sample rate, PCM, VAD) | 🔴 |
| Electronics basics (Ohm's law, GPIO, I2C) | 🔴 |
| Soldering | 🔴 |
| LiPo safety | 🔴 |

### Math
| Skill | Level |
|---|---|
| Linear algebra / vectors / dot product | 🔴 |
| Probability basics | 🟠 |

---

## Concepts currently confusing me
*Living list. Add the moment something doesn't land; remove when it clicks. The Tutor Chat should attack this list first.*
- Thread ka fatal crash poore process ko kab girata hai (memory shared hai)
- Blocking call mein wo *thread* block hota hai jisne call kiya, CPU nahi
- Prisma `Decimal` object (`{s,e,d}`) kya hota hai, JSON mein string kyun
- Code bug vs environment side effect (jaise timeout) alag kaise pakdein
- Timer/Promise ke piche kaun kya karta hai (event loop ginta nahi, background timer ginta hai; `resolve` kya hai): hint se clear hua, bina hint ke dobara explain karna baaki
- Tenant-scoping wala Prisma wrapper aur `getAuth` ka return object — F12 / hover se khud trace karna baaki
- `pyproject.toml` ka `[build-system]` section (`uv_build`) aur `[project.scripts]`: abhi surface level

---

## Wins
*Things that moved 🔴/🟠 → 🟢. Read this when the project feels slow — at <5 hrs/week it will, and this list is the proof it isn't.*

| Date | Skill | From → To | What made it click |
|---|---|---|---|
| Week 1 | Terminal / shell | 🟠 → 🟡 | Tutor chat + 18/18 L1 exercises. Child/parent process model clicked — why `cd` is a built-in. |
| Week 1 | Bash scripting | 🔴 → 🟠 | xargs, awk, jq, pipelines, `set -x`, permissions — via exercises, not just reading. |
| Week 1 end | Bash scripting | 🟠 | status.sh shipped — git branch, uncommitted count, last 5 commits |
| Week 2 | Git — daily commands | 🟠 → 🟡 | Learn Git Branching complete, relative refs comfortable |
| Week 2 | Git — mental model | 🔴 → 🟡 | Commits/branches as pointers clicked. Recovered 3 disasters with reflog. |
| Week 2 | Security / secrets | 🟠 | .gitignore written, .env protected, git status verified — R17 enforced in code |
| Week 3 | HTTP / REST | 🟠 → 🟡 | curl se apne Vionaut endpoints hit kiye — har header ka matlab samjha live |
| Week 3 | Auth | 🟠 → 🟡 | Bearer token flow crystal clear — secret → user → session → JWT → header |
| Week 3 | Networking/DNS | 🔴 → 🟠 | DNS flow + TLS basics — howdns.works + Cloudflare |
| Week 4 | SQL | 🔴 → 🟡 | SQLBolt + Select Star SQL + TekPOS pe raw queries chalai — JOIN aur GROUP BY hands-on kiya |
| Week 4 | Database concepts | 🔴 → 🟡 | $transaction ka purpose samjha — BEGIN/COMMIT/ROLLBACK TekPOS wastage example se |
| Week 5 | Docker | 🟠 → 🟡 | docker-compose.yml from scratch, named volume, pg_dumpall — image/container/volume fark clear |
| Week 6 | Security / secrets | 🟠 → 🟡 | L9 crypto concepts + SSH key pair ko TLS (Week 3) se connect kiya |
| Week 7 | Debugging | 🔴 → 🟠 | VS Code debugger se merge sort ke 4 bugs, breakpoints + Variables + Call Stack |
| Week 8 | Debugging | 🟠 | TekPOS ka real-code bug breakpoint + logpoint se pakda, `git diff` se match kiya. Level wahi, solo run baaki. |
| Week 8 | Reading Claude-written code | — → 🟡 | Gate: 30 lines mein 6 N. Galat beliefs pakdi (guess vs asli), F12/hover se dekhna seekha. |
| Week 9 | Python | 🔴 → 🟠 | ABS Ch. 1–3 type along, `uv` ko `npm` se map kiya, `even.py` khud likha aur `uv run` se chalaya, pehla Python commit. |
| Week 10 | Python | 🟠 | ABS Ch. 6–8 + Ch. 10 type along, phir `plan_counts.py` bina copy-paste ke khud likhi (dict counters, `startswith`, `with open`), grep se verify, pehla PR merged. Level wahi, edge cases khud sochna baaki. |
| Week 11 | Pydantic / type hints | 🔴 → 🟠 | Wrote Pydantic models and a typed `fetch_prs`, ran mypy on own machine, shipped `list_prs.py` (PR #2). Needed hints on the `if`-scope bug, so guided, not solo. |
| Week 11 | Python | 🟠 | Skimmed Tutorial Ch. 4/8/9 in the REPL, predicting before running. Level unchanged: self-reported gaps not re-tested yet. |