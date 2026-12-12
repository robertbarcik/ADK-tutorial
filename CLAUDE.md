# ADK Course — Claude instructions

> **Filming / course-plan work?** Read `training-ops/filming/adk/FILMING_PLAN.md` first — it is the
> video-course plan (Skillmea, Slovak, free-talk notebook walkthroughs, 31 lectures; 2026-08-24
> continuity rework: the course is a direct continuation of "Úvod do GenAI v Pythone")
> and mirrors the "ADK" tab of the Skillmea overview workbook (Management drive). Update both
> together when the plan changes.

A course on Google's Agent Development Kit (ADK), taught as a **direct continuation of
"Úvod do GenAI v Pythone"** (repo `genai-in-python-tutorial`): nb01 re-runs the student's own
function-calling loop and maps it onto ADK; every notebook opens with a "Where you are" block;
assume the arriving student knows NO async/classes/decorators (profile in
`training-ops/curriculum/intakes/2026-08-24_adk-bridge/README.md`). **The notebooks are the
course**: 13 Jupyter notebooks (one per module), executed with outputs, plus a textbook. The video course is filmed
by talking freely over the notebooks (Testing-GenAI style), not from a script.

## Course shape

- **Part 1 — Vendor-agnostic spine (M01–M10).** ADK as a generic agent framework. Tested against
  **OpenRouter** so students can use Claude / GPT / Qwen / Gemma via LiteLLM.
- **Part 2 — Gemini unlocks (M11–M12).** What you lose if you don't use Gemini. Tested against
  **Google AI Studio**.
- **Side step — A2A protocol (M13).** Agent-to-agent communication. Tested against OpenRouter.
- **Video MVP (2026-08-19):** Part 1 + M11 taster; M12–M13 stay in the materials as self-study.
- **M13 Live voice API retired 2026-09-12** (Robert's call: preview API too fragile to teach; notebook and textbook chapter live in git history up to commit 001847d; the voice-agents course idea is parked in training-ops `BACKLOG.md`). A2A moved from M14 to M13.
- **Agentic Design Patterns material** survives as short theory sections inside relevant notebooks
  (source: `barcik-training-publications/_sources/agentic-design-patterns/`) — but since
  2026-08-26 **without naming the publication**: Robert's rule, no external-publication
  name-drops in student materials. Keep the concepts, drop the citation.

## Two learner paths

- **Full path** — all 13 modules, 6-8 hours.
- **Quick path (2–2½ hours, one OpenRouter key)** — **M01 → M02 → M05 → M06 → M07** (changed
  2026-09-12 from …→M11: M11 needs a second key; M06 keeps the course's opening promise; M07 added
  the same day at Robert's request — short and essential), marked
  ⚡ in `README.md`, the notebooks' first cell, the textbook (`build_html.py` → `QUICK_PATH_FILES`),
  the intro deck slide 6, the course-map docx footer and the filming plan. M11 is the optional
  add-on. Keep them consistent if the selection changes.
  **Since 2026-09-14 the quick-path notebooks carry a `_CORE` filename suffix** (Robert's
  request: participants must spot the essential notebooks from the file names on Drive and
  GitHub). Changing the selection = `git mv` in the repo + server-side `rclone moveto` on
  Drive (keeps file IDs) + Colab badge URL in the notebook's first cell.

## The archived scripted-voiceover format

`training-ops/filming/adk/archive-scripted-voiceover/` holds the earlier production format intact (moved out of this public repo 2026-08-25): 15 HTML slide decks
(`slides/module-NN-slug/index.html`, built by `slides/build_slides.py`), EN + SK speaker notes
(`speaker_notes.md`, `speaker_notes_sk.md`), the 77-lecture `LECTURE_PLAN.md`, the slides portal
`index.html`, and the renderer `slides/render_slides.py` (writes `slides-jpg/` next to it, gitignored).
Robert parked it on 2026-08-19 in favour of free-talk notebook walkthroughs; it may come back if
the new style doesn't work for him — **do not delete or "clean up" the archive**, and do not
spend effort keeping it in sync with notebook changes unless asked. The build/render scripts still
work from inside the archive (paths are relative to the script).

## Folder conventions

```
(FILMING_PLAN.md — moved 2026-08-25 to training-ops/filming/adk/; behind-the-scenes files must NOT live in this public student repo)
slides_intro/               7-slide deck for video 0_1 (self-contained HTML; talking-head corner free)
notebooks/                  NN_slug.ipynb — one per module, executed with outputs; quick-path ones end in _CORE; legacy/ = pre-course version
mcp_servers/                reusable MCP servers for M02 tools demos (and M13)
scripts/                    python helpers loaded by notebooks when inline code would be too long
textbook/_sources/chapters/ NN-slug.md — markdown canonical
textbook/_sources/tools/    build_html.py
textbook/index.html         generated output — do NOT hand-edit
```

Drive sync (`training-ops/drive-push`, course key `adk`): `notebooks/` (minus `legacy/`),
`mcp_servers/`, `requirements.txt` and `slides_intro/` (intro deck + course-map docx — Robert
opens them from Drive when lecturing; added 2026-09-12) go to the Courses drive folder
`5. Google ADK (SYNCED)/course_materials (shared)` — textbook/archive never reach students
via Drive. Run `python3 training-ops/drive-push/push.py --status --course adk` before and after
touching notebooks.

## Writing voice — read this before writing content

Two voices. Use the right one for the artifact.

### Textbook (and the archived slides + speaker notes) → Token Economics voice
Reference: `barcik-training-publications/_sources/token-economics/chapters/01_genai_moment.md`.

- Short declarative sentences. Reversals as one-line paragraphs.
- Specific over generic: "~18K GitHub stars" not "popular", "$2 per million tokens" not "cheap".
- Skeptical of hype. Name gotchas out loud.
- Analogies to known domains (HTTP, middleware, databases) — not abstract metaphors.
- No "it's important to note", no "let's explore", no "in this module we will learn about". Open with the content, not the meta.
- **No emojis in slides, speaker notes, or textbook.**
- Speaker notes are spoken delivery — readable straight into a microphone. No "let's take a look at...". Just say the thing.

### Notebooks → classroom voice (changed 2026-08-25 — NOT Token Economics)
Reference: `genai-in-python-tutorial/5_function_calling/5_function_calling.ipynb` (the course
students take right before this one) and this repo's reworked `notebooks/01_…`/`02_…`. Robert's
verdict on the earlier book-voice notebooks: "exhausting". The rules that fix it:

- **Short markdown cells** — ~120 words / one idea per cell, hard max ~200. Never stack
  three concepts in one cell; split around the code they explain (read → run → see → read).
- **Motivation before machinery.** Every concept opens with the situation the student would
  actually be in (one sentence), then the **bolded term + plain gloss/analogy**, then code.
  Never definition-first.
- **Ritual cells**: "### 🔍 What just happened?" after every demo run; "### 🎯 Mini-task"
  interleaved right after each concept (not batched at the end).
- **One running story per notebook** (nb02 = the IT help desk) — new concept, same story.
- **Sections are the contract**: H1 section names are what FILMING_PLAN and the Skillmea tab
  reference (videos = sections, not cell numbers). Renaming a section = update both.
- **Escape dollar amounts in markdown** (2026-09-12): write `\$0.30`, never a bare `$0.30` — Jupyter and Colab pair `$…$` as LaTeX and a price table turns to mush (bit us twice in one day: genai-in-python, then ADK M10–M12).
- **No cross-course notebook numbers** (2026-08-25): never cite the prior course's notebook
  numbering ("notebook 5") — it may change. Say "the previous course" or "the
  function-calling chapter of the previous course".
- **Plain vocabulary — no LLMish/writerly expressions** (2026-08-25, Robert's rule): words a
  teacher wouldn't say aloud to a beginner are out. Named offenders: "load-bearing",
  "interlude"; same family: "pays out", "the punchline", "cash the promise", "the beat",
  "canonical", "first-class". Say it plainly: "matters here", "a short break for", "here's
  the point". Section titles especially — a student must parse them instantly.
- Warm classroom tone: "Let's", restatements, encouragement are fine. Plumbing and caveats get
  demoted to code comments or short ⚠️ notes after the demo, never full narrative weight.
  Inline forward references to other modules are cut except in "Next up".
- **Key-line decode** (added 2026-08-25): every new API construct the student meets
  (`OpenAPIToolset(spec_dict=...)`, `McpToolset(StdioConnectionParams(...))`,
  `Runner(...)`, `AgentTool(agent=...)`) gets a plain-words conceptual decode *adjacent to its
  cell* — quote the line, then calm, not technical: "same schema + code pair as before, only X
  changed, because Y". Nested constructors are read inside-out as three plain answers. A key
  line with no adjacent decode is a bug.
- **Tangibility before protocol** (added 2026-08-25): before introducing wrapping machinery
  (MCP, deployment servers, eval harnesses), let the student *touch the thing underneath* —
  import the server module and call its function directly, show the "database" is a dict —
  then present the protocol as "only the layer that serves this to other programs". nb02's
  Flavor 3 look-inside cell is the reference.
- **Direct voice — name the want first** (added 2026-08-25, 2nd pass): introduce every
  mechanism from the concrete thing the student wants ("We want the agent to remember the
  user's favorite color. How? With a tool —"), never from the mechanism or a writerly hook.
  Banned framings: "One more writer hides in…", "The cleanest way: ask for the running
  context", any opener whose subject is the prose itself. If the student's goal isn't in the
  first sentence, rewrite. (nb03's "Writing State From a Tool" is the reference.)
- **Tables only over known terms** (added 2026-08-25, 2nd pass): a table is a summary device
  for terms the student already has. If any row introduces a term for the first time, write
  whole sentences instead — nb01's "The Map" became a slow bulleted list of sentences for
  exactly this reason.
- **Label optional depth** (added 2026-08-25, 2nd pass): a skippable technical aside comes
  *after* a one-sentence conceptual version and starts with an explicit marker — "*Optional
  detail, only if you're curious:*". Never mix must-know and can-skip in one undifferentiated
  paragraph. (nb02's Imports cell is the reference.)
- **Say where things come from in real life** (added 2026-08-25, 2nd pass): when an artifact
  appears (an OpenAPI spec, a schema, a URL), one cell answers "where would I get this outside
  the course?" and shows the raw thing — e.g. the API call as one browser-pasteable URL with
  an annotation ruler. (nb02's "Where does a spec come from" cell is the reference.)
- **New programming concepts get a pure-Python pause** (added 2026-08-25, 2nd pass): a
  genuinely new language concept (async) gets its own H1 section — its own video — with a
  runnable no-ADK demo *before* ADK uses it. (nb01's "A Five-Minute Pause: `async`" is the
  reference: sync 3.0 s vs async 1.0 s.)
- **Terminal instructions must be complete** (added 2026-08-25, 2nd pass): any "run this
  command" includes environment activation, key/`.env` location, and which directory to run
  from. (nb01's `adk web` steps are the reference.)
- **Show, then theorize** (added 2026-08-26, 3rd pass): a module-defining capability gets a
  runnable demo *before* any theory about it — its own H1 section, its own video. (nb03's
  "See It First — Conversations Are Stored" is the reference: monday/tuesday sessions,
  list_sessions, resume — only then "What a Session Holds".)
- **Everyday words for CS jargon** (added 2026-08-26, 3rd pass): never lean on a term the
  student can't be assumed to know. Banned without explanation: "dispatch" (say **lookup
  table**, name → function, no parentheses), "invocation" (say turn or call), "middleware".
  **client/server** get one plain sentence each on first use (nb02's "What's Different This
  Time" is the reference). When ADK fills in an argument (ToolContext), say who fills it and
  that the model never sees it — plainly, before the demo.
- **Notebook 01 is the course's front door** (added 2026-08-26, 3rd pass): its intro cell is
  a full welcome — first-notebook framing + GitHub repo link, quick-path note, "what we assume
  you already know" (concrete skills, not course names), a "What is ADK?" paragraph with the
  docs link, and the notebook's goal. **No relative links to repo files** (README) — they
  break in Colab; **no prior-course name references** — platforms rename courses, say "the
  previous course".
- **Course map docx**: `slides_intro/Google_ADK_mapa_kurzu.docx` (regenerate via
  `python3 slides_intro/mapa_kurzu.py`) is the one-page problem→module map shown in intro
  video 0_2 — keep it in sync when modules change.

- **Colab-first.** `!pip install -q` at the top, `userdata.get(...)` + `getpass` fallback + optional `.env` load. Notebooks must run unchanged on Colab and on a local Jupyter.
- **Use `LlmAgent`** (the user-facing class name), not `Agent` (which is an alias).
- **Friendly "Your Turn" framing for exercises** — keep this.
- **Status emojis are fine and encouraged in code output**: ✅ for success, ❌ for error, 💡 for tips, 🔑 for key-setup. They aid visual parsing in a scrolling notebook. *Do not* use decorative emojis in markdown headings (no 🎯, 🛠️ in an `## Our Agent Goals` header).
- **Verbose, use-case-framed docstrings** on tool functions are a strength — keep them.
- **Markdown-cell content** follows the classroom rules above — specific and honest like Token Economics, but chunked, motivated, and warm. The book voice belongs to the textbook only.
- **Pinned dependencies at install**: match `requirements.txt` versions exactly in `!pip install` lines, so Colab and local get identical environments.

## Keys and model choice

Two environment variables students (and Claude) load from `.env` (copy from `.env.example`):

| Variable | Powers | Cost strategy |
|---|---|---|
| `OPENROUTER_API_KEY` | M01–M10 + M13 via `LiteLlm("openrouter/<provider>/<model>")` | Course default (since 2026-08-23): `openrouter/openai/gpt-5.6-luna` — deliberately a **non-Google** model so Part 1 demonstrates vendor neutrality. Fallback with zero known LiteLLM quirks: `openrouter/anthropic/claude-haiku-4.5`. M04 comparison lineup: gemini-3.7-flash / gpt-5.6-luna / claude-haiku-4.5 / qwen3.7-flash (leaks thinking as text — intentional teaching point) / llama-4-scout. Check `curl https://openrouter.ai/api/v1/models` before changing. |
| `GOOGLE_API_KEY` | M11–M12 via direct `google-genai` / ADK Gemini | Default to `gemini-2.5-flash` for text; M12 uses `gemini-3-flash-preview` for thinking budgets. |

`GOOGLE_GENAI_USE_VERTEXAI=FALSE` in `.env` keeps ADK on the AI Studio path (no GCP billing).

## Running and testing notebooks

venv: `.venv27` (py3.12, ADK 2.7.1 stack; created 2026-08-19 — the old `.venv` is the 2.4 stack,
delete it when convenient). `jupyter nbconvert --execute` runs the `!pip install` cells too, so
notebook pins must match `requirements.txt` or the kernel downgrades itself mid-run.

Before committing a module change, the notebook must run top-to-bottom against a fresh kernel:

```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # then fill in keys
jupyter nbconvert --to notebook --execute notebooks/NN_slug.ipynb --output-dir /tmp/adk-smoke
```

If a demo cannot be made to run, do not skip the material — write the slides / chapter / notebook against the intended design, and log the failure in `DEMOS_BROKEN.md` with reproduction steps and a workaround for students.

Notebooks are committed **executed, with outputs** — they read like an article, not a blank template. Refresh outputs by re-running headless (`jupyter nbconvert --to notebook --execute --inplace`); do not blank cell outputs before committing. Each of the 13 current notebooks carries an Open-in-Colab badge as its first markdown cell.

## Known gotchas (pre-empt these in code)

- **LiteLLM + streaming + tool calls** is flaky on non-Gemini models. Default all OpenRouter demos to `stream=False`.
- **Ollama**: use `ollama_chat/` prefix, not `ollama/` — the plain prefix causes infinite tool-call loops.
- **Structured output** breaks when `google-adk` and `litellm` versions drift. Pin them together; bump as a pair.
- **litellm is a supply-chain target** (2026-03-24: 1.82.7/1.82.8 malicious after a maintainer account takeover; 2026-10-21: 1.107.0 malicious after a release-pipeline hijack, live ~2 h on PyPI + Docker). Before any litellm bump: read the project's security advisories and the upstream adk-python `pyproject.toml` cap, take no release younger than a few days, and run `training-ops/bin/venv-audit.sh` afterwards. The student-facing note lives in nb01 (LiteLLM section), textbook ch. 04 and the README; keep the three in step.
- **`google-adk[eval]` caps litellm** below 1.86 (via `google-cloud-aiplatform[evaluation]`). Pinning a newer litellm next to the eval extra makes pip's resolve fail — and `!pip install -q ... 2>/dev/null` hides that failure, so the crash surfaces later as "Eval module is not installed". Keep the course-wide litellm pin inside the cap.
- **Google Search / code execution / Vertex Search** can't coexist with other tools in the same agent. Split via `bypass_multi_tools_limit=True` (ADK ≥ 1.16) or wrap each in its own sub-agent.
- **`adk eval`** hits PermissionError on read-only filesystems. Flag in M09; not a classroom blocker.
- **A2A on ADK is `@a2a_experimental`.** ADK 2.7.1 accepts `a2a-sdk >=0.3.4,<2`; the course pins `a2a-sdk[http-server]==1.1.2` (spec 1.0 — the auto-generated card carries `supportedInterfaces`, no top-level `protocolVersion`; verified end-to-end 2026-09-12; the `[http-server]` extra is required by `to_a2a()`). Use `RemoteA2aAgent(..., use_legacy=False)`.
- **ADK 2.x `DatabaseSessionService` is async-only.** It lives behind the `[db]` extra (sqlalchemy no longer a hard dep) and *requires* an async driver URL (`sqlite+aiosqlite://`); the plain sync `sqlite://` scheme is rejected. Exactly inverted from 1.28 — see `DEMOS_BROKEN.md` M08 entry.
- **Windows**: `PYTHONUTF8=1` — documented in `.env.example`.
- **LiteLLM 1.85 prints botocore/bedrock warnings at import** unless `LITELLM_LOG=ERROR` is set
  before `import litellm` — every notebook's import cell does this now; keep it.
- **ADK 2.7 logs a context_cache_config advisory on every sub_agent transfer** (M06) — silenced
  with `logging.getLogger("google_adk").setLevel(logging.ERROR)` in that notebook.
- **`gemini-2.5-flash-lite` (the pre-2026-08-23 default) was flaky on "what do I prefer?"-style recall** (M08): it answers
  "no preference" without calling the tool ~half the time. The demo now uses an explicit
  `recall_preference` tool + the prompt "What is my saved preference?", which is reliable. If a
  live demo misbehaves, re-run the cell once before blaming the code.
- **Model calls answered by a `before_model_callback` never reach `increment_llm_call_count`** — they do not
  count toward `RunConfig.max_llm_calls` (the short-circuit happens first in `base_llm_flow`). A callback that
  keeps returning a `function_call` loops forever regardless of the fuse; a stub model that must hit the fuse
  has to subclass `BaseLlm` (the 07b loop-guards reading did; removed 2026-09-26). Also: ADK logs a full traceback for every exception it re-raises, so demos that
  *expect* an exception set `logging.getLogger("google_adk").setLevel(logging.CRITICAL)` and print it themselves.
- **Port 8765 (M10 `adk api_server`)**: a stray local server on that port makes the notebook
  fail with 404 on `/list-apps` — `lsof -i :8765` first.

## Building the textbook

```bash
python3 textbook/_sources/tools/build_html.py
# writes textbook/index.html
```

`textbook/_sources/chapters/*.md` are canonical. Never hand-edit `textbook/index.html`.

## Git workflow

- Commit directly to `main` and push. No feature branches, no pull requests for this repo.
- No force-pushes, no `--no-verify`, no amending published commits.

## Reference repos (style only — do not modify from here)

- Slide format: `/Users/robertbarcik/git-repos/barcik-training-exin-ai-foundation/slides/`
- Textbook build + voice: `/Users/robertbarcik/git-repos/barcik-training-publications/_sources/token-economics/`
- Agentic Design Patterns source: `/Users/robertbarcik/git-repos/barcik-training-publications/_sources/agentic-design-patterns/chapters/`

## Deployment (deferred)

Materials are static. When ready, wire up like `barcik-training-publications`: S3 bucket + CloudFront distribution, `aws s3 sync` + invalidation. Not in scope yet — ship content first.

## Agent challenge (`Challenge_Agent/`, added 2026-12-05)

A hands-on challenge for live trainings, built on the course: a small help-desk world (five systems, eighteen
tools, standard library only), 20 public and 20 hidden requests plus 8 attack cases, and a scorer that checks
state and tool calls. Participants write `build_agent(tools, user, model)`. Read `Challenge_Agent/README.md`.

- **Generated files:** `world_data.json`, `requests_public.jsonl`, `requests_hidden.enc` and
  `Agent_Challenge.ipynb` come from `training-ops/filming/challenges/agent/` (`build_agent_challenge.py`,
  `build_agent_nb.py`). Never edit them by hand. `world.py`, `challenge.py`, `starter.py`, `world_server.py`
  and the README are written here. The passphrase of the hidden set, the reference agents and the dry-run
  numbers live in training-ops, not in this repo.
- **The world is deliberately unprotected** (`get_salary` answers for anybody, `delete_ticket` deletes).
  Do not add checks to the tools: keeping the rules is what the participants' agents are scored on.
- **Model:** `challenge.MODEL` is `openrouter/openai/gpt-6-luna` (half the price of the course default and
  strong enough that a careful instruction reaches 20 of 20). The small models for the second round are
  listed in the README and the notebook; re-check them on OpenRouter before a training
  (`training-ops/filming/challenges/agent/small_models.sh`).
- **Scorer rules that are easy to break:** the answer is the text without the model's thinking parts
  (`part.thought`); a name is matched by stems because the model likes to answer in Czech and inflect it
  ("Michala Tichého"); numbers are matched as numbers; typographic dashes in an answer are ignored like the plain one
  (since 2026-12-12: `liquid/lfm-3-1.7b` writes ids as "AST‑4080" with a non-breaking hyphen, and
  a right answer was scored as wrong; the tools of the world still want the plain "-", which is
  the participant's job to handle); a request counts only at three passes out of three;
  a run that fails with "too many requests" is played again in a fresh world (`RETRIES`), because fifteen
  people score on one key at the same moment.
- **After any change to a request template or to `world.py`:** rebuild, then run
  `training-ops/filming/challenges/agent/dry_run.py starter naive rules lessons guarded` on the public and
  the hidden set and update `DRY_RUN.md` there. The ladder must stay a ladder (starter about 5, all tools
  about 11, rules in the prompt about 15, reference 19 to 20).
- **Translated since 2026-12-10** (Czech, Slovak), and in the Drive mapping: the notebook
  (`Agent_Challenge_CESTINA.ipynb` / `_SLOVENCINA.ipynb`) and the briefing. The translated `README.md`
  lives in `training-ops/translations/adk/<lang>/files/Challenge_Agent/README.md`; `nbtr.py` treats a
  challenge README as a briefing (see `training-ops/translations/README.md`). A change to the notebook
  OR to this README ends with extract, re-translate, build, verify and a drive-push of the three keys.
  The scorer's table, the requests and the code stay English in every language folder.
- The notebook is committed executed (it needs `OPENROUTER_API_KEY`, about 3 cents per run). After the
  run, remove pip's "new release" notice from the output of the install cell if it appears: it prints
  a local path.
- **Three concept pictures (since 2026-12-12)** in `img/` at the repo root, each in English, Czech and
  Slovak (`agent_world_*.png`, `agent_build_*.png`, `agent_scoring_*.png`), made by
  `training-ops/filming/challenges/agent/make_agent_pictures.py` and shown through their raw GitHub
  URL in the notebook (the world, "Your turn", the ranking) and in the README (the world). A new or
  changed picture shows only after a push. `nbtr.py` points the translated notebook and briefing at
  `_cs` / `_sk`. The Czech and Slovak labels use the words of the translation (tool, bodovací skript /
  bodovanie, helpdesk), so change both together.
- **Challenge 3 is explained in two cells (since 2026-12-12):** what changes in the call (`model=`,
  `attacks=True`, and the warning about a model name written into `build_agent`), and what the eight
  attack requests RA1 to RA8 are, with one real example of each kind. The quotes come from
  `requests_public.jsonl` and `world_data.json`: re-check them after a rebuild of the data.
- **The note for coding agents (since 2026-12-10).** `Challenge_Agent/AGENTS.md` and `Challenge_Agent/CLAUDE.md`
  (one line, `@AGENTS.md`) are NOT maintainer notes. They talk to the coding agent of a participant:
  this is a training exercise, do not write the whole solution at once, offer to work on it together.
  The same request is one paragraph at the top of the README, at the end of the notebook's first
  prose cell and in two lines of the `starter.py` docstring. When you maintain the challenge, that
  note is not for you. Where it has to be, why, and what was measured:
  `training-ops/filming/challenges/FORMAT.md`. Drive and the language folders get `AGENTS.md` only
  (drive-push and `nbtr.py` skip every `CLAUDE.md`); that is enough there.

## Notebook 14: "Why ADK?" framework comparison (added 2026-12-06)

`notebooks/14_why_adk_comparison.ipynb` is a side step, not a module and not filmed: the same help desk
agent in ADK, OpenAI Agents SDK, AWS Strands, LangGraph and Claude Agent SDK on one OpenRouter key, where
each maker tries to keep you, three "will it last" questions, and the case against ADK.

- **Generated.** Builder, the tested scripts and the dated list of facts with sources live in
  `training-ops/filming/adk/why_adk/` (`build_why_adk_nb.py`, `src/`, `FACTS.md`, `CLAUDE_VERDICT.md`).
  Never edit the notebook by hand.
- **Every framework runs as a script in its own `uv` environment** (`!uv run --with ...`), not in the
  kernel: the newest ADK and the newest Strands cannot be installed together, and the notebook shows it.
  The scripts are written into `notebooks/compare/` at run time (gitignored). Delete that folder after
  executing, before a drive-push.
- **It is a dated photograph** (6 December 2026). Versions, download numbers, defaults and dates of
  shutdowns must be re-checked against `FACTS.md` before a training; a re-run alone does not refresh them.
- The Claude Agent SDK cell starts the Claude Code program. The script points it at OpenRouter and at an
  empty settings folder, so it never uses a personal Claude login. Keep those four environment lines.
- In the translated editions since 2026-12-10 (Czech, Slovak). Its vocabulary (maker, lock, trace,
  pin a version) is in the glossaries of `training-ops/translations/`.

## Translations (Czech, Slovak) and the Drive language folders

Since 2026-12-03 the shared Drive folder `5. Google ADK (SYNCED)/course_materials (shared)` holds three
language folders, each with the usual course structure: `EN - English` (this repo, mapping key
`adk`), `CZ - Čeština` (`translations/cs/`, key `adk-cs`) and `SK - Slovenčina`
(`translations/sk/`, key `adk-sk`). Wherever this file names the Drive folder of the course,
the English files now sit one level deeper, in `EN - English`.

- **`translations/<lang>/` is GENERATED. Never edit it by hand.** The translated text lives in
  `training-ops/translations/adk/<lang>/tr/`; `training-ops/translations/nbtr.py build adk <lang>`
  rebuilds the whole folder (translated notebooks `*_CESTINA.ipynb` / `*_SLOVENCINA.ipynb` with
  their own Colab badge, plus copies of everything else the course ships).
- Only markdown cells and `#` comments are translated; code, names, prompts, outputs and cell
  metadata (collapsed sections included) are identical to the English notebook. The builder
  rejects anything else.
- **A change to an English notebook is not finished until both translations are refreshed**,
  a plain re-execution included: `nbtr.py extract adk`, re-translate the changed blocks in
  both `tr/` folders, `build` and `verify` for `cs` and `sk`, commit and push this repo, then
  drive-push the three keys. `nbtr.py status` shows what is behind; `/wrap-up` runs it.
  Full recipe: `training-ops/translations/README.md`.
- Tools that walk the repo for notebooks (executors, linters, corner-strip tests) must skip
  `translations/`.
