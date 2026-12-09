# TokenLedger — Product Requirements Document (PRD)

> Read this first. It explains **what TokenLedger is, why it exists, how it works and how someone uses it**.
> No programming knowledge needed. New words are in **bold** and explained in the Glossary at the end.

---

## 1. The one-sentence summary

**TokenLedger reads a diary of every AI request an app made, and tells you how much money was spent, where it went, how fast the AI answered, and whether you are over budget.**

---

## 2. The problem (why this exists)

### 2.1 Apps now "talk" to AI, and every message costs money
Many apps today have AI features: a chatbot, a "summarize this email" button, an "AI writes the reply" button.
Behind each button, the app sends a message to an AI company (OpenAI, Anthropic, Google) and gets an answer back.
This is called an **AI request** (or **API call**).

Each AI request costs a tiny amount of money — often less than one cent.
But an app with 10,000 users can make **millions** of requests per month. Tiny costs add up to big bills.

### 2.2 How the AI company charges: tokens
AI companies don't charge per message. They charge per **token**.
A token is a small piece of text — roughly ¾ of an English word.

- "Hello, how are you?" ≈ 6 tokens
- A one-page document ≈ 500 tokens

You pay for two things:
- **Input tokens** — the text you send to the AI (your question)
- **Output tokens** — the text the AI sends back (its answer). Usually more expensive.

Different AI **models** (versions of the AI) have different prices. A smart, big model might cost 20× more than a small, fast one.

### 2.3 The pain
At the end of the month the company gets a bill: **"You owe $14,000."**
The boss asks questions the bill cannot answer:

| Question | Why the bill can't answer it |
|---|---|
| Which feature costs the most — chatbot or summarize? | The AI company doesn't know what your features are |
| Did costs suddenly jump on one day? | The bill is one monthly number |
| Are we using an expensive model where a cheap one would do? | Needs cost-per-model **and** per-feature together |
| Is the AI getting slow for our users? | Bills don't track speed |
| How often does the AI fail? | Bills don't track errors |
| Will we go over our $10,000 budget? | You only find out after the bill arrives |

**TokenLedger answers all of these.**

---

## 3. Real-life example

**Company:** "HelpDesk Pro" — a customer-support app.
**AI features:**
1. `chatbot` — answers customer questions
2. `summarize` — turns long support tickets into 3 lines
3. `reply-draft` — writes a suggested reply for the support agent

Every time one of these features uses AI, HelpDesk Pro writes **one line** in a diary file, like this:

```
{"timestamp":"2026-12-01T10:15:02Z","provider":"openai","model":"gpt-4o","feature":"chatbot","input_tokens":1200,"output_tokens":350,"latency_ms":1840,"status":"ok"}
```

Read in plain English:
> On 1 Dec 2026 at 10:15, the **chatbot** feature asked **OpenAI**'s **gpt-4o** model a question.
> The question was 1,200 tokens, the answer 350 tokens. It took 1.84 seconds. It worked.

After one month, the diary has **1 million lines**. Nobody can read that.
The founder runs TokenLedger, and in about one second gets:

```
COST BY FEATURE
  chatbot        $9,410.22   (67%)
  summarize      $3,102.90   (22%)
  reply-draft    $1,486.88   (11%)

COST BY MODEL
  gpt-4o         $11,900.10
  claude-haiku    $2,099.90

SPEED
  Typical answer (p50):   1.2 seconds
  Slowest 5% (p95):       4.9 seconds
  Failed requests:        2.3%

⚠ BUDGET EXCEEDED: $14,000.00 spent of $10,000.00 (140%)
```

**Decision the founder can now make:** "The chatbot is 67% of our cost. Let's switch it to the cheaper model."
That one insight could save thousands per month. That is the value.

---

## 4. What TokenLedger does (features)

| # | Feature | Plain explanation |
|---|---|---|
| F1 | **Cost per model** | How much each AI model cost in total |
| F2 | **Cost per feature** | How much each part of your app cost |
| F3 | **Cost per day** | Cost for each day — spot sudden jumps |
| F4 | **Prices from a settings file** | AI prices change often. Prices live in an editable file, not inside the program, so updating a price never needs a programmer |
| F5 | **Speed report (p50 / p95)** | p50 = typical speed (half of requests are faster). p95 = the slow cases (95% are faster than this) |
| F6 | **Error rate** | What % of AI requests failed |
| F7 | **Budget warning** | A clear warning if this month's spending is over the limit you set |
| F8 | **Two output styles** | A neat table for humans to read, or **JSON** (computer-readable data) for other programs/dashboards |
| F9 | **Handles bad lines safely** | If a diary line is broken, it reports "line 5,203 is broken" instead of crashing |
| F10 | **Fast** | 100,000 lines in under 2 seconds |
| F11 | **Fake data maker** | A helper that creates 100,000 realistic fake diary lines, so we can test speed without a real company's data |

### What it does NOT do (out of scope)
- It does not call AI itself.
- It does not write the diary — the user's app does that.
- No website or buttons (no GUI). It runs in the terminal.
- No user accounts, no database, no internet needed.

---

## 5. How it works (the inside, simply)

Think of a factory line with 5 stations:

```
 diary file ──► 1. READ ──► 2. CHECK ──► 3. PRICE ──► 4. ADD UP ──► 5. SHOW
                 one line    is this line   tokens ×      totals per     table or
                 at a time   valid?         price = cost  model/feature/ JSON
                                                          day, speed,
                                                          budget
```

1. **Read** — opens the diary and reads **one line at a time** (not the whole file at once), so even huge files don't fill up the computer's memory.
2. **Check** — makes sure each line has every field and sensible values (e.g. tokens can't be negative). Broken lines are reported, not trusted.
3. **Price** — looks up the model's price in the settings file and calculates cost = input tokens × input price + output tokens × output price. Money is calculated **exactly** (no rounding errors — see §9).
4. **Add up** — keeps running totals per model, per feature, per day; collects speeds; counts failures; compares the month's total to the budget.
5. **Show** — prints a table, or JSON if asked.


### 5.1 Speed explained: p50 and p95
Example: 20 AI requests, times in seconds, sorted fastest → slowest:
```
1 1 1 1 1 1 1 1 1 1 | 2 2 2 2 2 2 2 3 3 20
                    ↑                ↑
              p50 = 1 s        p95 = 3 s
```
- **p50 (median)** — the middle request. Half were faster, half slower. = what a **typical user** feels.
- **p95** — 95% of requests were faster than this. = how bad it gets for **unlucky users**.
- **Why not the average?** The average here is 2.5 s — pulled up by one 20 s disaster, so it describes nobody.
- **Why companies care:** with 1,000,000 requests/day, a p95 of 10 s means 50,000 people waited 10 s or more.
  Teams set goals like "p95 under 3 seconds". Tools like Datadog, Grafana and Vercel Analytics show the same numbers.

---

## 6. Where does the diary come from?

**TokenLedger does NOT create the diary. It only reads it.**
Apps don't log AI requests automatically — the **developer** of the app writes a few lines of code that save one diary line after every AI request.

### 6.1 Why it's easy
When an app asks the AI something, the AI company's answer already contains the **token counts**. The developer just saves them, plus a stopwatch time.

### 6.2 Example (JavaScript / Node.js backend)
```ts
import OpenAI from "openai";              // AI company's package
import fs from "node:fs";

const openai = new OpenAI();

async function askChatbot(question: string) {
  const start = Date.now();               // start stopwatch

  const res = await openai.chat.completions.create({
    model: "gpt-4o",
    messages: [{ role: "user", content: question }],
  });

  const line = {
    timestamp: new Date().toISOString(),
    provider: "openai",
    model: "gpt-4o",
    feature: "chatbot",                          // developer names the feature
    input_tokens: res.usage?.prompt_tokens,      // sent back by the AI company
    output_tokens: res.usage?.completion_tokens, // sent back by the AI company
    latency_ms: Date.now() - start,              // stop stopwatch
    status: "ok",
  };
  fs.appendFileSync("calls.jsonl", JSON.stringify(line) + "\n"); // add one line

  return res.choices[0].message.content;
}
```
In a real app the developer also writes a line with `"status": "error"` when the request fails.

### 6.3 Packages involved
A **package** is ready-made code someone else wrote, installed with one command (like `npm install openai`).

| Package type | Examples | Job |
|---|---|---|
| AI company package | `openai`, `@anthropic-ai/sdk` | Sends the question, returns answer + token counts |
| Logging package | `pino`, `winston` (JS), `logging` (Python) | Neater way to write diary lines |
| Observability package | Langfuse, Helicone, OpenTelemetry | Logs automatically and sends to a paid dashboard |

TokenLedger is the free, simple alternative to the third row: **you write the diary, TokenLedger reads it.**

### 6.4 The full picture
```
 YOUR APP (developer writes this)          TOKENLEDGER (we build this)
 ┌────────────────────────────────┐        ┌───────────────────────────┐
 │ 1. user clicks "Ask chatbot"   │        │                           │
 │ 2. app asks the AI             │        │  read diary               │
 │ 3. AI answers + token counts   │        │  check each line          │
 │ 4. app writes 1 line to diary ─┼──file─►│  calculate cost & speed   │
 │ 5. app shows answer to user    │        │  print report / JSON      │
 └────────────────────────────────┘        └───────────────────────────┘
```

### 6.5 The diary line format (our "contract")
Every line must have these 8 fields. If a field is missing or wrong, TokenLedger reports that line as broken.

| Field | Example | Meaning | Rule |
|---|---|---|---|
| `timestamp` | `2026-12-01T10:15:02Z` | When the request happened (UTC) | Valid date-time |
| `provider` | `openai` | AI company | Text, not empty |
| `model` | `gpt-4o` | AI model | Must exist in the price file |
| `feature` | `chatbot` | Part of your app | Text, not empty |
| `input_tokens` | `1200` | Size of the question | Whole number ≥ 0 |
| `output_tokens` | `350` | Size of the answer | Whole number ≥ 0 |
| `latency_ms` | `1840` | Time taken, in milliseconds | Whole number ≥ 0 |
| `status` | `ok` | Worked or failed | `ok` or `error` |

### 6.6 What we do in this project
We won't build an app that talks to real AI. In Lesson 8 we build a **fake data maker** that writes a realistic diary with 100,000 lines — so we can test everything without a real company or real money.

---

## 7. How someone uses it (step by step)

**Who uses it:** a developer, founder, or engineering manager at a company with AI features.
**Where:** in the **terminal** — the text window where you type commands (on Windows: PowerShell or Ubuntu/WSL).

### Step 1 — Install once
```bash
uv tool install git+https://github.com/arguszee11/TokenLedger
```
This downloads TokenLedger and makes the `tokenledger` command available.
(Like installing an app from an app store — but by typing.)

### Step 2 — Write the settings file once (`pricing.toml`)
```toml
monthly_budget_usd = "10000"

[models.gpt-4o]
input_per_million = "2.50"     # $2.50 per 1 million input tokens
output_per_million = "10.00"   # $10.00 per 1 million output tokens

[models.claude-haiku]
input_per_million = "0.80"
output_per_million = "4.00"
```
When the AI company changes prices, edit this file. Done.

### Step 3 — Run the report whenever you want
```bash
tokenledger report calls.jsonl --config pricing.toml
```
→ prints the table shown in §3.

### Step 4 (optional) — Get computer-readable output
```bash
tokenledger report calls.jsonl --config pricing.toml --json
```
→ prints JSON. Another program can use this, e.g. a nightly job that posts to Slack: "Budget exceeded!"

---

## 8. Business model & market

**TokenLedger itself is a learning project** — project 1 of 5 that prepares the founder to build **LOOMIS AI**. It is free and open on GitHub. It is not meant to be sold.

**But the problem is real, and companies pay to solve it.** Real products in this market ("LLM observability"):

| Product | What it does | How it makes money |
|---|---|---|
| Helicone | Logs AI requests, shows cost dashboards | Free tier + monthly subscription by usage |
| Langfuse | AI request tracking + cost + quality | Open-source + paid cloud hosting |
| LangSmith | Tracking & testing for AI apps | Per-user subscription |
| OpenAI / Anthropic usage pages | Cost per model | Free, but **no per-feature view** |

TokenLedger is a small, honest version of the core of these products. If it were a business, the path would be:
CLI tool (free) → hosted dashboard (paid subscription) → team alerts & budgets (higher tier).

### Why it matters for LOOMIS AI
LOOMIS will be an AI teammate. It will make many AI requests every day. LOOMIS must know:
what each task cost, stay inside a budget, and notice when the AI gets slow or fails.
**TokenLedger is that "money and health meter", built small first.**

---

## 9. Quality rules (how we know it's good)

| Rule | Plain meaning |
|---|---|
| All tests pass | We write small programs that check our program gives correct answers |
| Exact money | Computers make tiny errors with normal decimal numbers (0.1 + 0.2 = 0.30000000000000004). For money we use an exact number type, so cents are never lost |
| Code style clean | An automatic checker confirms the code is tidy and consistent |
| Type check clean | An automatic checker confirms we never mix up kinds of data (e.g. text vs number) |
| Fast | 100,000 lines processed in under 2 seconds |
| README | A short user guide explains install & use |

**Project is DONE when all six are true.**

---

## 10. Glossary

| Word | Meaning |
|---|---|
| **AI request / API call** | One message sent from an app to an AI company, and the answer back |
| **API** | A "door" one program uses to talk to another |
| **Token** | A small chunk of text (~¾ word). What AI companies charge by |
| **Model** | A specific version of an AI (e.g. gpt-4o, claude-haiku). Each has its own price |
| **Provider** | The AI company (OpenAI, Anthropic, Google) |
| **Feature** | A part of *your* app that uses AI (chatbot, summarize…) |
| **Latency** | How long the AI took to answer, in milliseconds (ms). 1000 ms = 1 second |
| **p50 / p95** | Typical speed / slow-case speed (see §5.1) |
| **Percentile** | Sort all values; the Nth percentile is the value N% of the way along |
| **Median** | Another name for p50 — the middle value |
| **Error rate** | % of requests that failed |
| **Log / diary file** | A file where the app writes one line per event |
| **JSONL** | The diary's format: one **JSON** record per line |
| **Logging** | Writing down events (like AI requests) into a file as they happen |
| **SDK** | A package from a company that makes using their service easy (e.g. the `openai` package) |
| **Backend** | The server part of an app — the code users don't see |
| **JSON** | A standard text format for data that both humans and programs can read |
| **TOML** | A simple text format for settings files |
| **CLI** | Command-Line Interface — a program you use by typing commands, not clicking |
| **GUI** | Graphical User Interface — windows and buttons |
| **Terminal** | The text window where you type commands |
| **Package** | A ready-made bundle of code you can install |
| **Python** | The programming language we build TokenLedger in |
| **uv** | The tool that installs Python, packages, and TokenLedger itself |
| **GitHub** | A website that stores code online |
| **WSL2** | A way to run Linux (Ubuntu) inside Windows. Programmers' tools work best there |
