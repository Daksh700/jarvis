# LEARNING_LOG.md
**Append-only. Har session ke baad ek entry. Yahi build-in-public content hai.**

---

## Week 1, Session 1 — Aug 2026

Aaj shell ke basics kiye — teen quote types, stream redirection, exit codes, aur child/parent processes. Sabse interesting cheez: `cd` built-in isliye hai kyunki child process parent ki directory change kar hi nahi sakta. File permissions ka `rwx` system samjha — `chmod +x` se pehle script run hi nahi hoti thi. Pipeline bhi banaya: `find | grep | sort | uniq -c | head` se Desktop ke top file extensions nikale. Concept tha simple — har command ka output doosre ka input.

---

## Week 1, Session 2 — Aug 2026

Aaj 18 exercises complete kiye — xargs se samjha ki stdin lines ko arguments kaise bante hain, aur `-print0`/`-0` pair kyun zaruri hai spaces ke liye. curl se HTML fetch kiya aur grep se lectures count kiye. jq se JSON filter kiya. awk se columns swap kiye. Aur sabse satisfying — apni poori zsh_history pe pipeline chalaya: `cat | awk | sort | uniq -c | sort -rn | head` — nikla ki git 316 baar use kiya hai. Yeh sab alag tools hain but ek saath mile toh real kaam karte hain.

---

## Week 1, Session 3 — Aug 2026

L2 exercises khatam kiye. `--` ne sikhaaya ki flags aur arguments mein farak kaise bataate hain shell ko. Process substitution `<()` interesting tha — command ka output temporary file ban jaata hai, `diff` ko pata bhi nahi chalta. `marco`/`polo` se samjha ki bash functions mein global variables kaise kaam karte hain, aur `source` kyun zaroori tha. Sabse satisfying — flaky script wala: `while` loop ne 88 baar chalaya jab tak 42 nahi aaya. Poora concept ek saath kaam karta dikh gaya.

---

## Week 1 Complete — Aug 2026

`status.sh` ship kiya — Vionaut ka branch, uncommitted file count, aur last 5 commits ek script mein. Raste mein L1 aur L2 ke 18+18 exercises kiye. Sabse important cheez jo samajh aayi: child process parent ki state change nahi kar sakta — isliye `cd` built-in hai, isliye `marco`/`polo` ke liye `source` chahiye tha, isliye `wait` different session mein kaam nahi karta. Ek concept, teen jagah kaam aaya.

---

## Week 2, Session 1 — Aug 2026

Learn Git Branching ka Main sequence aur Push & Pull (Remote) section kiya. Sabse important cheez jo samajh aayi: Git ka data model — commits sirf pointers hain apne parent pe, branches sirf pointers hain commits pe. Kuch bhi copy nahi hota — sirf references move hote hain. `git branch -f main C6` ek line mein poori branch ko move kar deta hai bina checkout ke. Relative refs (`HEAD^`, `HEAD~3`) se navigate karna ab comfortable lagta hai.

---

## Week 2, Session 2 — Aug 2026

Scratch repo mein deliberately teen disasters kiye aur `reflog` se recover kiya. `reset --hard` se 3 commits gayab kiye — `reflog` ne sha diya, `reset --hard` se wapas aaye. Detached HEAD mein commit kiya, branch switch kiya — orphan commit gayab — `git branch recovered <sha>` se wapas laya. Rebase undo kiya — phir se reflog. Pattern har baar same tha: `git reflog` → sha dhundo → recover karo. Sabse important realization: `git log` sirf reachable commits dikhata hai, `reflog` HEAD ki poori movement history hai — kuch bhi permanently delete nahi hota jab tak git garbage collect na kare.

---

## Week 2 Complete — Aug 2026

`.gitignore` banaya jarvis repo mein — `.env` aur `.env.local` dono protected. `git status` se verify kiya ki `.env` untracked nahi dikh raha. Commit aur push kiya. Week 2 done: git ka data model samajh aaya, reflog se teen disasters recover kiye, aur repo ko secrets ke liye safe banaya.

---

## Week 3, Session 1 — Sep 2026

MDN HTTP guide padha — Overview, Messages, Methods, Status codes, Headers. HTTP stateless hai but cookies se sessions maintain hote hain. Request structure samjha — start line (method + path + version), headers, blank line, body. Response mein status code sabse important — 200 success, 401 unauthenticated, 403 authenticated but no permission, 404 not found, 429 rate limited, 500 server error. CORS samjha — browser ek origin ka JS doosre origin se data nahi maang sakta by default, server `Access-Control-Allow-Origin` header se allow karta hai.

---

## Week 3, Session 2 — Sep 2026

Vionaut staging endpoints curl kiye. `/health` aur `/api/rates` bina auth ke 200 diya — `ratelimit` header mein Arcjet ka kaam dikha (30 req/min). `/api/trips` aur `/api/search/cities` ne 401 diya — `x-clerk-auth-status: signed-out` header se samajh aaya ki Clerk reject kar raha hai. Phir Clerk secret se test user banaya, session banaya, JWT token nikala — us token se `/api/trips` aur `/api/user/me` hit kiye, 200 mila. Bearer token ka flow ab crystal clear hai: secret → user → session → JWT → Authorization header.

---

## Week 3 Complete — Sep 2026

DNS aur TLS bhi padha. DNS ka flow: browser → resolver (ISP) → root server → TLD → authoritative nameserver → IP. Glue records ne circular dependency solve kiya. TLS = encryption + authentication + data integrity. HTTPS = HTTP + TLS, port 443. Public/private key pair — public key se encrypt, private key se decrypt. Sabse valuable cheez: curl se apne hi Vionaut API ko hit kiya aur har header ka matlab samjha — rate limiting, auth status, content type — yeh sab ab real endpoints dekh ke samjha, sirf padhke nahi.

---

## Week 4, Session 1 — Sep/Oct 2026

SQLBolt ke lessons 1–18 kiye — SELECT, WHERE, ORDER BY, LIMIT/OFFSET, JOIN (INNER, LEFT, RIGHT, FULL), NULL handling (IS NULL / IS NOT NULL), aggregate functions (COUNT, SUM, AVG, MIN, MAX), GROUP BY, HAVING, subqueries, INSERT, UPDATE, DELETE, CREATE/ALTER/DROP TABLE, constraints (PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL). Lessons 18–19 (additional topics) skip kiye — woh optional extension tha. Sabse important concept: normalization — kyun alag tables mein data rakhte hain. JOIN ka mental model clear hua — ek common key pe do tables ko combine karo, ek bhi row miss nahi hoti INNER JOIN mein jab tak match ho.

---

## Week 4, Session 2 — Oct 2026

Select Star SQL ke 3 chapters kiye (Beazley, Claims of Innocence, The Long Tail) — real Texas execution dataset pe queries chalai. GROUP BY practically samjha — WHERE filter pehle chalta hai, GROUP BY baad mein grouping karta hai, HAVING aggregation ke baad filter karta hai. Nested queries samjhi — outer query mein inner query ka result use karo percentage calculate karne ke liye. Chapter 4 nahi kiya is session mein.

---

## Week 4 Complete — Oct 2026

TekPOS ke 3 real Prisma queries ko raw SQL mein convert kiya aur psql se local database pe chalaya (Postgres.app, `psql -U dakshgoel -d tekpos`). Query 1: simple SELECT with WHERE — 5 User rows mile (superadmin, owner, manager, cashier, chef). Query 2: INNER JOIN with Branch — Priya Nair ka branch "Koramangala" nikla. Query 3: Wastage + WastageItem JOIN — 1 row, expired chicken, 2.000 quantity, processed. Transaction ka purpose samjha: BEGIN → parent INSERT (RETURNING id) → children INSERT → COMMIT — agar beech mein fail ho toh ROLLBACK, orphan records nahi bante. `$transaction` isliye zaruri hai TekPOS mein — wastage aur wastage items ek saath ya dono nahi.

---

## Week 5, Session 1 — Oct 2026

Docker ke 5 core concepts pages padhe — What is a container, What is an image, What is Docker Compose, Understanding image layers, Persisting container data. Container ka mental model clear hua: isolated process hai, apna filesystem lekar chalta hai. Image = read-only blueprint, container = image ka running instance. Layers ka caching samjha — unchanged layers reuse hote hain, isliye `Docker.raw` 228 GB tak pohoncha tha (har build pe naye layers add hote rahe, purane delete nahi kiye).

Hands-on kiya: ubuntu container ke andar Node install kiya, `docker container commit` se naya image banaya, `docker image history` se layers dekhe — "Add node" aur "Add app" dono clearly dikhe. Bind mount (`./:/app`) aur named volume ka fark samjha — bind mount dev ke liye live sync, named volume data persist karne ke liye.

---

## Week 5 Complete — Oct 2026

TekPOS ke liye `docker-compose.yml` scratch se banaya — Postgres 16, named volume `tekpos_data`, correct environment variables. `docker compose up -d` se container start kiya, `pg_dumpall` se backup file banayi (`tekpos_backup.sql`, 3.6K). `docker compose down` ke baad dobara up kiya — data safe raha, volume persist hua. `psql` se verify kiya ki container chal raha hai. `tekpos_backup.sql` ko `.gitignore` mein add kiya. Declarative config ka fayda practically samjha — Compose khud figure out karta hai kya change hua, sirf diff apply karta hai.

---

## Week 6 Complete — Oct 2026

**SSH + Linux permissions + systemd + Security & Cryptography**

DigitalOcean tutorials padhe — SSH keys (Steps 1–4), Linux file ownership & permissions, systemd/systemctl. Teen key files ka role clear hua: `authorized_keys` (server pe allowed public keys), `known_hosts` (client pe trusted servers), `~/.ssh/config` (client pe per-host settings). File permissions ka `rwx` system solidly samjha — `chmod 700 ~/.ssh`, `chmod 600 id_ed25519` kyun hota hai ab crystal clear hai. systemd mein service lifecycle — start/stop/restart/reload, enable vs start ka fark (boot pe chahiye vs abhi chahiye), `systemctl status` se logs aur health ek jagah.

Railway pe Vionaut explore kiya — `railway logs`, `railway status`, build logs aur deploy logs live dekhe. Logs se samjha: har line mein timestamp, log level (`INFO`), requestId, method, route, status, durationMs hota hai — ye structured logging hai, unstructured `console.log` nahi. `/health` aur `/api/internal/generation-slo` har ~5 min mein `HEAD` method se hit ho rahi thi — ye Railway ka healthcheck hai (deploy config mein `/health` path, 120s timeout set tha). Real user requests `GET`/`POST` hote hain, `HEAD` nahi — isliye healthcheck traffic alag identify kiya ja sakta hai. Dashboard se: deploy `railway up` CLI se hota hai, GitHub auto-deploy nahi; builder Dockerfile se kaam karta hai (`apps/backend/Dockerfile`); restart policy `on failure` max 3 retries — exactly `systemd` ka `Restart=on-failure`; 17 env vars Railway dashboard mein set hain, `.env` file server pe kabhi nahi jaati. Build logs mein Docker layer caching practically dikhi — unchanged `package.json` wale steps `cached` the, sirf changed source code dobara build hua.

systemd vs Railway ek line mein: systemd ek actual Linux server pe process manage karta hai, Railway ek Docker container manage karta hai cloud pe — lekin dono ka kaam same hai: start karo, crash pe restart karo, logs collect karo.

Missing Semester 2020 L9 (Security & Cryptography) dekhi. Key concepts: entropy (password randomness bits mein), hash functions (deterministic, non-invertible, collision resistant), key derivation functions (deliberately slow — brute force rokne ke liye), symmetric vs asymmetric cryptography, signing & verification, hybrid encryption (asymmetric se symmetric key exchange, symmetric se actual data encrypt). Salt ka purpose samjha — same password ka same hash rainbow tables se map ho jaata, salt se har user ka hash unique hota hai. SSH ka key pair isi asymmetric cryptography pe based hai — jo Week 3 mein TLS mein padha tha, aur Week 6 mein SSH mein practically dekha.

---

## Week 7 Complete — Nov 2026

**Process vs Thread, Blocking vs Non-blocking, Concurrency vs Parallelism, UTF-8 + Crash Course CS**

Process aur thread ka fark finally samjha. Process ek running program hai — apni alag memory, apna alag space. Thread process ke andar ka worker hai — process ki memory share karta hai, isliye light weight hota hai. Ek process mein multiple threads ho sakte hain jo ek saath kaam karte hain. Ek thread mar jaaye toh poora process nahi marta zaruri, lekin agar memory corrupt ho toh ho sakta hai. Deadlock ka naam suna tha pehle — wo tab hota hai jab do threads ek doosre ka wait kar rahe hote hain, dono stuck.

Blocking vs non-blocking ek important shift tha. Blocking call matlab CPU wahan baitha rahega jab tak kaam khatam na ho — file read, network request, kuch bhi. Non-blocking matlab CPU request bhejta hai OS ko, aur waapis chhale jaata hai kaam karne — jab disk ya network ready ho toh notify karta hai. Key insight ye thi ki file actually disk read karta hai, CPU nahi — toh CPU ko block karna wasteful hai. Node.js isliye fast hai even ek thread mein — wo blocking I/O nahi karta.

Concurrency vs parallelism — Rob Pike ka talk dekha. Ye sabse clear ho gaya ek line mein: ek chef do dishes alternate karke banaye toh concurrency, do chefs ek saath alag alag dishes banayein toh parallelism. Concurrency structure hai — "main multiple kaam handle kar sakta hoon". Parallelism execution hai — "main multiple kaam ek hi waqt pe kar raha hoon". Concurrency se parallelism enable hota hai, lekin dono alag hain.

UTF-8 mein ek surprise tha. Pehle socha tha ki 'A' aur 'अ' dono ek character hain toh same bytes kyun nahi. Answer: Unicode har character ko ek number deta hai — 'A' ko 65, 'अ' ko 2309. UTF-8 un numbers ko bytes mein encode karta hai, aur encoding ka size depend karta hai number ke size pe. Chhota number = kam bits = kam bytes. 'A' = 1 byte, 'अ' = 3 bytes, emoji = 4 bytes. Character ka naam matter nahi karta — uska Unicode number matter karta hai.

Exercises bhi kiye — merge sort ko VS Code debugger se step-through kiya aur 4 bugs fix kiye (breakpoints, Variables panel, Call Stack sab use kiya). `python3 -m http.server 4444` chalaya, `lsof -i:4444` se PID dhundha, `kill` se band kiya. Linux "everything is a file" concept practically samjha — network socket bhi file hai, isliye `lsof` (list open files) usse dhundh leta hai.

Crash Course CS ke 7 episodes dekhe — Binary/Numbers, RAM, CPU, CPU Instructions, OS, Storage, aur Advanced CPU. Sabse kaam ki cheezein: RAM aur CPU ka connection (Fetch-Decode-Execute cycle, clock), OS ka kaam (multitasking, virtual memory, memory protection), aur pipelining (ek clock cycle mein ek instruction complete — Fetch/Decode/Execute parallel chalte hain alag instructions pe). Cache bhi samjha — CPU ke paas thoda fast RAM hota hai, cache hit = fast, cache miss = RAM jaao slow.

---

## Week 8, Session 1 — Nov 2026

**Debugging: Julia Evans posts + Real bug on TekPOS**

**Julia Evans ke posts padhe:** "A debugging manifesto", "Tips for analyzing logs". Key ideas jo yaad rahenge: (1) *Inspect, don't squash* — bug ko samjho pehle, fix karne mein mat daudo. (2) *It's probably your code* — 95% baar problem apne code mein hoti hai, library ya OS mein nahi. (3) *There's always a reason* — random nahi lagta, reason dhundhte raho. (4) Logs mein: request ID se filter karo, pehla error dhundho (baaki cascade hote hain), suspicious error purana bhi ho sakta hai. Ye cheezein is session ke bug mein directly kaam aayi — Claude Code ke galat assumptions (`port 3000`, `.id`, `/inventory` route) curl se pakde, aur "it's probably your code" wali baat yaad rahi jab timeout aaya.

**Bug:** TekPOS `purchaseReturns` controller mein planted bug debug kiya (Claude Code ne daala). `processPurchaseReturn` function, `apps/backend/src/controllers/purchaseReturns.controller.ts`, line 254 pe `tx.inventoryItem.updateMany()` ke `decrement` mein galat variable tha: `originalLine.quantity` (= 10, purchase ki original quantity) ki jagah `returnItem.quantity` (= 2) hona chahiye tha.

**Prediction (debugger se pehle):** 20 kg stock tha, 2 kg return karna tha — expected result 18. Socha tha ki decrement mein return wali quantity jaayegi. Galat assumption: code return quantity uthayega, asli mein `originalLine` (purchase line) ki quantity ja rahi thi.

**Debugger ne kya dikhaya:** Line 251 pe logpoint lagaya (line 254 wala `updateMany` ke upar, jo `$transaction` ke andar hai line 205 se). Logpoint ne Decimal objects chhaape — `originalLine.quantity` = `{s:1, e:1, d:[...]}` (= 10), `returnItem.quantity` = `{s:1, e:0, d:[...]}` (= 2). Wahan saaf dikha ki galat value ja rahi thi. `git diff main` se confirm hua: `decrement: originalLine.quantity` tha, `returnItem.quantity` hona chahiye tha.

**Tools used:** Breakpoint (line 188, transaction se pehle), F10 (step over), ▶ Continue, Variables panel (`originalLine`, `purchaseReturn.returnItems`, `alreadyReturned`, `eligible`), Call Stack, Debug Console, logpoint (line 251), `psql` se DB check, `curl` se requests.

**Stack trace padhna:** Error message do cheezein batata hai. "Kahan fata" = `purchaseReturns.controller.ts:251:32` (file, line, column). "Kyun fata" = `Transaction already closed... 5000 ms... 103494 ms`. Par is case mein "kyun" ki wajah code bug nahi thi — woh mera khud ka breakpoint tha. Main `$transaction` (line 205) ke andar line 251 wale breakpoint pe ruka tha, Prisma ka 5 sec timeout ho gaya, isliye transaction expire ho gayi. Asli bug alag tha (galat variable line 254 pe), timeout side effect tha debugger pause ka.

**$transaction aur debugger:** `prisma.$transaction` ke andar breakpoint lagao aur zyada der ruko — transaction timeout ho jaati hai (default 5000 ms), update chalta hi nahi. Isliye `$transaction` ke andar logpoint better hai — program ruke bina value print ho jaati hai. `console.log` code mein permanently rehta hai, production mein bhi chalega; logpoint VS Code ka feature hai, code touch nahi karta, sirf local session mein kaam karta hai.

**Minimal reproduction:** Bug trigger karne ke liye ye steps zaroori nikle: login → supplier banao → purchase banao → purchase process → return banao → return process → inventory check. Purchase process skip nahi ho sakta — `createPurchaseReturn` mein purchase ke `processed` hone ka check hai (code mein dekha), isliye return record tab hi banta hai. Final inventory check bhi zaroori hai — bug silent hai (`200 OK` return karta hai), galat deduction sirf DB check karne se dikha. Supplier wala step "setup" tha — shayad purana supplier reuse ho sakta tha, test nahi kiya.

**Logging levels:** Railway (production) logs mein `INFO` level dikhta hai; `debug` level aam taur pe production mein off rakhte hain kyunki noise bahut hoti hai. Levels ka fayda: filter karo — sirf `error` dekhna ho toh sirf woh dikhe, baaki noise nahi. `console.log` = koi level nahi, hamesha print hoga.

**Prisma Decimal:** Variables panel mein quantities Decimal objects dikhe — `{s:1, e:1, d:[...]}` format. Yeh Prisma ka apna type hai JavaScript floating point precision problems avoid karne ke liye (money aur quantities ke liye). Plain number se directly compare nahi kar sakte.

**Claude Code ke galat assumptions (curl se pakde):** Supplier response mein id `.supplier.id` mein tha, `.id` mein nahi. `/inventory/:id` route exist nahi karta (`Cannot GET`). Port 3000 bola tha, actual port 4000 tha. Lesson: response shape assume mat karo, actual response dekho.

**Vionaut + R21:** Clerk Development instance explore kiya — 3 webhook endpoints dikhe: production (Disabled), staging (Enabled), ngrok (Disabled). Claude Code ne is instance mein ek throwaway test user banaya tha. Staging webhook enabled tha — `user.created` event staging ko ja sakta tha, check nahi kiya. Revert ke waqt Clerk user delete nahi kiya gaya.

**Abhi bhi confusing:**
- Prisma Decimal ka `{s, e, d}` format — in fields ka actual matlab kya hai?
- Stack trace mein "kyun" ka fark — real code bug vs environment side effect (timeout) — dono error message mein kaafi similar lagte hain, alag kaise pakdein confidently?

**Cleanup ho gaya:** TekPOS debugging branch delete, `git checkout main`, `docker compose down` — sab kiya.

**Slip:** Phase Gate agle weekend pe. Is hafte infra setup, Vionaut revert, aur debugging session mein gaya.

---

## Week 8, Session 2 — Nov 2026

**Phase Gate: Code Reading**

30 lines ka TekPOS code padha — 6 chunks of 5 lines each, ek sitting mein, bina help ke. Har line "U" (understood) ya "N" (not understood) mark kiya. Self-score: 0 N — sab samajh aa gaya laga. Claude ne check kiya — actual score: 6 N / 30 (20%). Pass hai (threshold 9 N tha), lekin self-score aur actual score mein gap tha.

**Jo nahi samjha tha:**
- Optional chaining (`?.`) — `auth?.startsWith(...)` type syntax
- Non-null assertion (`!`) — TypeScript ka compile-time operator
- Transaction variable (`tx`) — `$transaction` ke andar special client
- Async in a Node server — event loop ka role, single thread mein concurrent requests
- Tenant-scoping wala Prisma wrapper — middleware jo har query mein filter inject karta hai
- Auth object — `getAuth(req)` kya return karta hai exactly

**Sabse bada lesson:** "U" likhna aur actually samajhna alag cheez hai. Familiar lagta hai matlab samjha — ye assumption galat hai. Aage se koi naya function mile toh F12 ya hover se definition dekho, guess mat karo.

---

## Week 9 Complete — Nov 2026

**Async/await review + minimal repro + uv/venv + ABS Ch. 1–3 + pehla Python commit**

**Spaced review (async/await):** Sprint chat ne pehla attempt reject kiya. Code mein `const user = await user.id(...)` tha, jo `ReferenceError` deta (variable ko usi line mein use kar raha tha jahan ban raha tha), aur explanation mein blocking aur thread pool ulta bola tha. Tutor chat mein `readFileSync` vs `readFile` ka order (`1`, result, `2` vs `1`, `2`, result) khud samjhaya, aur 50 users ke saath `readFileSync` ka scene bola ("baaki 49 ruk jaayenge"). Phir `await` ke experiment mein prediction galat nikli (socha `1, 2, 3`, aaya `1, 3, 2`) kyunki "function block hota hai" bola tha. Fix ye samajh ke hua ki `await` pe **function pause hota hai, Node nahi**, isliye bahar ka `console.log("3")` chal jaata hai. Ek aur galti pakdi: socha tha 1 sec event loop ginta hai. Asliyat mein timer background ko jaata hai, khatam hone pe signal queue mein aata hai, loop use uthata hai, aur `f` wahin se resume hota hai. `console.log` queue mein jaata hi nahi, seedha chalta hai. Fix kiya hua code (`const result = await ...` ke saath) chalaya, `3` pehle aur `done` baad mein aaya.

**Minimal reproduction (solo):** Week 8 wale TekPOS bug (`originalLine.quantity` vs `returnItem.quantity`) ko 10-line file mein utaara, bina Prisma, Express ya `tx` ke. Do galtiyan pakdi gayi: variable `decrement` ka naam galat tha (value naya stock thi, ghatane wali amount nahi), aur rename ke baad `console.log(decrement)` mein purana naam reh gaya tha. Phir 18 aaya.

**uv + venv:** Mental model Node se map kiya: venv = per-project `node_modules`, `pyproject.toml` = list, `uv.lock` = bill (exact versions + hashes), `.venv` commit nahi hota. Scratch folder mein `uv init` se sirf list bani, `uv add requests` se `.venv` aur lock ban gaya. `.venv` delete karke `uv run` chalaya toh khud wapas ban gaya. Dikha ki `requests` ke saath 4 sub-dependencies aati hain (certifi, idna, urllib3, charset-normalizer), jo lock mein exact versions ke saath bandh jaati hain. `pyproject.toml` mein `>=2.34.2` range hai, lock mein `2.34.2` exact.

**ABS Ch. 1–3:** Type along kiya. Python `'42' + 3` pe `TypeError` deta hai jabki JS chupke se `"423"` bana deta (TekPOS ke bill mein ye bug production tak jaata). `input()` hamesha string return karta hai. Python mein `//` operator hai aur `/` hamesha float deta hai (`16 / 4` = `4.0`). `{ }` nahi hote, indentation hi block hai. `if/elif/else`, `and/or/not`, `for ... in range()`, `while`, `break` pakde. Even numbers print karne wala loop khud likha.

**Deliverable (jarvis repo mein pehla Python commit):** `uv init` se `src/jarvis/`, `.python-version`, `pyproject.toml` bane, README touch nahi hua. `even.py` (khud ka loop) `uv run python even.py` se chalaya, 2 se 10 tak even numbers aaye aur `.venv` ban gaya. `.gitignore` mein `.venv` aur `__pycache__` jode, `git status` mein `.venv` nahi dikha, yaani ignore ho raha hai. Commit karne se pehle `git add .` nahi kiya, sirf Python ki files add kiye (`.gitignore`, `.python-version`, `even.py`, `pyproject.toml`, `uv.lock`, `src/`), taaki docs ke changes alag commit mein jaayein. `pyproject.toml` ka `authors` (naam + email) check kiya kyunki repo public hai. Commit ho gaya.

**Ek surprise (`.DS_Store`):** `git status` mein `.DS_Store` modified dikha, matlab wo repo mein pehle se tracked tha. Mac ka junk file hai, repo mein nahi hona chahiye. Alag commit mein `git rm --cached` se untrack kiya aur `.gitignore` mein jodha. Lesson: `git status` ko sirf apni files ke liye mat padho, poori list dekho, kuch ajeeb ho toh rukkar pucho.

**Abhi bhi confusing:**
- `[build-system]` section (`uv_build`) ka matlab. Abhi zaroori nahi, par samajh nahi aaya.
- `[project.scripts]` bas surface level pe: command ka naam function se jodta hai.
- Event loop ko timer gintne wala maan lena ek baar galti hui thi. Recall pe dobara check karna hai.
- Python mein indentation sirf chhote examples mein try ki hai, kisi badi file mein nahi.

**Week 8 se connection:** Week 8 mein "Async in a Node server" wali confusion (event loop ka role, concurrent requests) ab kaafi close hui. 50 users + `readFileSync` ka example wahi cheez TekPOS ke server pe dikhata hai.

---

## Week 10 Complete — Dec 2026

**ABS Ch. 6–8 + Ch. 10 + `plan_counts.py` + pehla PR**

**Spaced review:** Week 9 ka timer/Promise wala sawal bina hint ke sahi bola: timer OS/background ginta hai, `r` resolve hai, aur `r("done")` call hone pe `await` ko `"done"` milta hai aur function wahin se aage chalta hai.

**ABS numbering:** Plan ke docs mein chapter numbers ABS ke 2nd edition ke the, aur main 3rd edition padh raha hu. Isliye "Ch. 4–6 (lists, dicts, strings)" 3rd edition mein Ch. 6–8 nikla, aur Ch. 4 (Functions) pehle hi ho gaya tha. Files padhna Ch. 10 mein hai, Ch. 9 (regex) mein nahi.

**Kya padha:** Strings (Ch. 8) se sirf wahi jo script ko chahiye tha: `startswith`, `strip`, `in`, slices, f-strings, `split`. Ch. 10 se `open()`, `with`, `read()` vs `readlines()`, aur ye ki har line ke end mein `\n` hota hai. Dicts (Ch. 7) se counts ka dict. Baaki (regex, pyperclip, Pig Latin, `shelve`, etc.) jaan-bujhke skip kiya.

**`FileNotFoundError`:** Book ka example chalaya toh `FileNotFoundError: '/Users/dakshgoel/hello.txt'` aaya. Traceback ne path sahi dikhaya, par maine file `home.txt` naam se banayi thi, `hello.txt` nahi. Lesson: error mein file ka naam aur path pehle dekho, aur `ls` se match karo.

**`plan_counts.py`:** `docs/06_EXECUTION_PLAN.md` padhke `[x] [~] [ ] [!] [-]` ke counts print karti hai. Pehle version mein `with open`, `for line in f`, `startswith('- [')`, `marker = stripped[2:5]` aur dict mein count tha. Review mein do kamzoriyan pakdi gayi, jo mujhe khud nahi dikhi thi: (1) `rstrip()` sirf right se hatata hai, toh indented marker lines chhoot jaati (`strip()` se fix hua), (2) `counts[marker] += 1` unknown marker pe `KeyError` se crash karta, aur chupchaap skip karna bhi galat hota kyunki count kam aata. Isliye `if marker in counts`, warna `WARNING` print hota hai. Variable ka naam `newline` bhi galat tha (wo stripped line hai), badal ke `stripped` kiya.

**Verify:** Real file pe `grep -c` se har marker alag nikala: 54 / 5 / 58 / 0 / 2, script ka output wahi. Scratch file pe (normal, indented, `- [text](url)`): `[x]: 2` aur `WARNING: unknown marker [te in line: - [text](url) link`. Prediction mein sirf "warning aayega" bola tha, `[x]: 2` aur marker `[te` ka exact guess nahi kiya tha.

**Git/PR:** Pehli baar `feat/plan-counts` branch, 2 commits, PR #1, squash merge (a922ad5). Surprise: `git pull` ne "Already up to date" bola aur `git branch -d` ne warning di ki branch main mein merge nahi hai, tab pata chala ki PR abhi merge nahi hua tha. Commits remote branch pe safe the. Lesson: merge ke baad `git log origin/main` ya `ls` se verify karo.

**Abhi bhi confusing:** Koi specific confusion nahi. Ek cheez test nahi hui: script `docs/06_EXECUTION_PLAN.md` relative path use karti hai, toh alag folder se chalane pe kya hota hai dekha nahi.

**Slip:** Week 9 ke baad ~3 hafte laga (23 Nov → 14 Dec). Wajah: Zooro-app.

---

## Week 11 Complete — Dec 2026

**Python Tutorial skim + Pydantic + mypy + httpx + `list_prs.py` (PR #2)**

**Tutorial skim (time-boxed):** Did Ch. 4 (functions), Ch. 8 (exceptions) and Ch. 9 (classes) selectively, typing every example in the REPL after predicting the output. Skipped Ch. 5 and the rest (Next bucket). Main things: a default argument is evaluated once, so a mutable default like `L=[]` is shared between calls (fix: `L=None` and `if L is None`); a name is a label on a box: `x.append()` changes the box, `x = ...` moves the label (call by object reference); `*args` is a tuple and `**kwargs` is a dict; a loop `else` runs when there was no `break`; `try/except/else/finally`, specific `except` first, and `with` as a shortcut for `try/finally`; classes: `self`, `x.f()` is `Class.f(x)`, class variable vs instance variable, `@dataclass`, and `class User(BaseModel)` is plain inheritance.

**Wrong guesses along the way:** the output of a mutable-default call, whether `[]` counts as false, thinking a class variable is created fresh for each instance, and mixing up `str | None` (the value may be None) with `= None` (the key may be missing).

**Type hints and mypy:** Python ignores hints at runtime (`f("hello")` ran fine, `f.__annotations__` just shows them). mypy checks the hints before the code runs. Experiment on a copy of `plan_counts.py`: untyped gave `Success: no issues found`; a wrong hint `dict[str, str]` gave 5 `dict-item` errors and one `operator` error at `+= 1`. Learned: top-level code is checked and types are inferred, while the body of a function with no annotations is skipped. mypy saying `Success` did not catch a bug where `r` was created inside an `if` (`UnboundLocalError` at runtime): mypy checks types, not whether a variable is assigned on every path.

**httpx and Pydantic:** `httpx.get`, `params=`, `r.json()`, `headers=`, and `raise_for_status()` has to be called explicitly (404 raises `HTTPStatusError`). `/pulls` with no PRs returns `[]` with 200, which is not an error. Pydantic: `BaseModel`, `model_validate`, `model_dump`, extra keys are ignored, `"true"` becomes `True`, `ValidationError` messages, nested models, `Field(gt=0)`.

**GitHub token:** fine-grained, only `vionaut-app`, `Pull requests: Read`, with an expiry, kept in `.env`. Checked it is ignored with `git status` and `git check-ignore -v .env`. Found by running it: without a token a private repo gives 404 (not 401), and with a wrong token even the public repo gives 401. The token is read with `os.environ.get("GITHUB_TOKEN")`, which returns `str | None`, the same type as the `token` parameter of `fetch_prs`.

**`list_prs.py`:** `fetch_prs(repo: str, token: str | None) -> list[PullRequest]`, a loop over both repos, per-repo 404/401 messages, `0 open PRs`, and one line per PR. Mistakes in my first versions: no `return`, `repo` used as a URL, `fetch_prs()` called without arguments, no `raise_for_status()`, and the whole request inside `if token is not None:`, so `r` did not exist without a token. I also printed and re-raised inside the function, so the loop never got to continue with the next repo. Fixed by building the `headers` dict first, making one request outside the `if`, and handling the error in the loop.

**Verified by running:** mypy clean. Valid token: `jarvis` lists PR #2 and `vionaut-app` prints `0 open PRs`. Wrong token: 401 on both. No token: `jarvis` lists PR #2 and `vionaut-app` gives 404. After the squash merge (669c892) `jarvis` shows `0 open PRs`, as expected.

**Still confusing:** nothing specific right now. The shaky items from above feel clear, but I have not re-tested them. Not covered by the script: more than one page of PRs (pagination), network errors, a `ValidationError` on unexpected JSON, and the exit code stays 0 when a repo fails.

**Slip:** ~2.5 weeks after Week 10 (14 Dec → 31 Dec). Reason: busy at work.
