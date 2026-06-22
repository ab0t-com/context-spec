# Skill: `.context` Files

## What is a `.context` file?

A `.context` file is a structured knowledge document designed to be loaded into
an LLM's instruction set (system prompt, conversation context, or tool context)
before asking the LLM to perform a specific task. It is not documentation for
humans. It is not a README. It is a machine-readable knowledge artifact
optimized for LLM consumption during agentic workflows.

The `.context` file bridges the gap between human institutional knowledge and
LLM task execution. Humans know things — pricing strategy, competitive
positioning, buyer psychology, technical architecture — that an LLM cannot
derive from the codebase alone. The `.context` file captures this knowledge
in a format the LLM can immediately act on.

**In one sentence:** A `.context` file is a portable, domain-specific knowledge
module that you inject into an LLM's context window to give it the expertise
it needs to produce high-quality output for a specific domain.

---

## Why `.context` files exist

### The problem

LLMs are general-purpose. When you ask an LLM to "write a sales one-pager for
our product," it doesn't know:
- What the product actually does (beyond what's in the codebase)
- How it's priced and why
- Who the buyers are and what they care about
- What competitors exist and how to position against them
- What tone and language to use
- What claims are true and which would be fabricated

The LLM will produce something plausible but generic. It'll hallucinate pricing.
It'll invent competitors. It'll use the wrong tone. The output requires so much
human correction that the LLM provided negative value.

### The solution

Load the right `.context` files before the task. Now the LLM has:
- Exact pricing with rationale
- Real competitor profiles with verified facts
- Buyer personas with actual language patterns
- Messaging guidelines with words to use and avoid
- Technical architecture grounded in the real system
- ROI math with cited assumptions

The output is immediately usable or requires only light editing. The LLM went
from "general-purpose writer" to "domain expert writer" because you gave it the
domain expertise it needed.

---

## Anatomy of a `.context` file

### File naming

```
{domain_topic}.context           # populated, ready to use
{domain_topic}.context.example   # template with instructions for how to populate
```

Examples:
```
pricing_and_packaging.context
competitive_intelligence.context
buyer_personas.context.example
technical_architecture.context.example
```

### File structure

A `.context` file has two sections:

**1. Header block (in the `.example` template version only)**

The header is a comment block that tells the HUMAN how to populate the file.
It includes:

```
# {filename}.context
# TEMPLATE — Replace this content with real data before using in generation.

# ═══════════════════════════════════════════════════════════════════════════
# HOW TO CREATE THIS FILE
# ═══════════════════════════════════════════════════════════════════════════
#
# PRIMARY HAT: [who owns this knowledge]
# SECONDARY HATS: [who contributes]
# SOURCES TO COLLECT FROM: [where the data lives]
# THINKING FRAMEWORK: [how to reason about the content]
# ANTI-PATTERNS: [common mistakes to avoid]
# QUALITY CHECKS: [how to verify completeness and accuracy]
# ═══════════════════════════════════════════════════════════════════════════
```

This header is stripped or ignored when the populated `.context` file is loaded
into an LLM. It exists solely to guide the human author.

**2. Body (the actual knowledge)**

The body is structured Markdown containing the domain knowledge. It uses:
- **Headings** for topic organization (the LLM uses these to locate relevant sections)
- **Tables** for structured data (pricing, features, comparisons — LLMs parse tables well)
- **Bullet lists** for enumerated facts
- **Narrative paragraphs** for reasoning, strategy, and nuance that can't be tabulated
- **Explicit labels** like "What they say:" / "What they mean:" / "How to respond:" for structured reasoning patterns

The body is written in a voice the LLM can directly channel. If the file
describes how to talk to a VP Eng, the content is written in the voice and
vocabulary a VP Eng would expect to hear. The LLM mirrors the voice it reads.

### Metadata line

Every `.context` file starts with:
```
# {filename}.context
# {one line description of what this file contains}
# Sources: {where the data came from}
# Last updated: {date}
```

This helps the LLM understand what it's reading, the provenance of the data,
and how fresh the information is.

---

## The "Hat" System

Every `.context` file has a PRIMARY HAT and SECONDARY HATS. A "hat" is the
professional perspective that should dominate the thinking when creating and
reviewing the file.

### Why hats matter

Different people see the same product differently:
- The **PMM** sees positioning, messaging, competitive landscape, buyer psychology
- The **AE** sees objections, deal mechanics, what makes prospects lean in or tune out
- The **SE** sees architecture, integration complexity, what breaks in demos
- The **CISO** sees attack surface, blast radius, compliance gaps
- The **CFO** sees ROI, payback period, budget justification
- The **VC** sees TAM, defensibility, unit economics, GTM scalability
- The **CEO** sees narrative, vision, company trajectory

A `.context` file written by the wrong hat will have the wrong emphasis. A
pricing file written by an engineer will focus on cost structure. A pricing
file written by a PMM will focus on value perception and buyer psychology. A
pricing file written by a CRO will focus on deal mechanics and sales motion
economics. The best pricing file is written by the PMM with CRO and Finance
as secondary hats.

### Hat list (used across this framework)

| Hat | Abbreviation | Perspective |
|-----|-------------|-------------|
| Product Marketing Manager | PMM | Market positioning, buyer psychology, messaging, competitive framing |
| Chief Revenue Officer | CRO | Sales economics, deal structure, quota, pipeline, sales team capacity |
| Account Executive | AE | What prospects actually say, objection patterns, deal-stage mechanics |
| Solutions Engineer | SE | Technical truth, demo capability, architecture credibility, what breaks |
| Customer Success Manager | CSM | Post-sale reality, what customers actually use, expansion triggers |
| Chief Information Security Officer | CISO | Threat model, compliance, risk assessment, security controls |
| Chief Financial Officer | CFO | Unit economics, ROI, budget justification, cost predictability |
| Venture Capitalist | VC | TAM, defensibility, GTM scalability, services-vs-software ratio |
| Founder / CEO | CEO | Vision, narrative, company positioning, fundraising story |
| Forward-Deployed Engineer | FDE | Customer integration reality, what takes longer than expected, switching costs |
| Product Engineer | ENG | Implementation truth, what exists vs what's planned, architectural constraints |
| Legal | LEGAL | Contract terms, liability, IP ownership, regulatory compliance |
| Security Engineer | SEC | Specific controls, encryption details, isolation mechanisms, pen test results |
| Copywriter | COPY | Language craft, tone, readability, emotional resonance |

---

## How `.context` files are used in LLM prompts

### The injection pattern

When an LLM agent is tasked with generating a collateral piece, the `.context`
files are loaded into the conversation context BEFORE the generation instruction.
The pattern is:

```
[System prompt / base instructions]

[Context injection — one or more .context files loaded here]

---
CONTEXT: pricing_and_packaging.context
{full file contents}
---

---
CONTEXT: narrative_and_messaging.context
{full file contents}
---

[Task instruction]
Generate a 1-page PDF sales one-pager for Sandbox Platform targeting VP
Engineering at $20M ARR SaaS companies. Use the pricing from the Team and
Business tiers. Lead with VP1 (Complete AI Workstation). Include the ROI
summary table. Match the tone and language guidelines from the messaging
context.
```

### Context selection logic

Not every `.context` file is loaded for every task. Loading too much context
wastes tokens, dilutes focus, and can confuse the LLM. The agent (or human)
must select the RIGHT context files for each task.

**Selection rules:**

1. `product_summary.context` is ALWAYS loaded. It's the foundation. Every task
   needs to know what the product is.

2. Load ONLY the context files listed in the collateral piece's "Context Files
   Needed" column from the inventory. These were curated by a human who
   understood what knowledge each piece requires.

3. If a task requires information that might exist across multiple context files,
   load the most specific one. Don't load `product_summary.context` AND
   `technical_architecture.context` AND `compliance_and_security.context` for a
   simple FAQ — load `product_summary` and the one most relevant to the question.

4. For creative tasks (messaging, copy, narratives), always load
   `narrative_and_messaging.context`. Without it, the LLM defaults to generic
   B2B SaaS voice instead of the specific voice and language rules defined for
   this product.

### Token budget management

`.context` files are substantial (200-400 lines each, ~4,000-8,000 tokens).
Loading 3-4 files consumes 15,000-30,000 tokens of context window. This is
intentional — the depth is what makes the output good. But it requires models
with large context windows (100K+ tokens recommended).

**If token-constrained:**
- Load only the sections of a `.context` file relevant to the task (e.g., only
  the "Team tier" section of pricing, not all 6 tiers)
- Use the section headings to navigate — they're designed for selective loading
- Prioritize: `product_summary` > task-specific context > `narrative_and_messaging`

---

## How to create a `.context` file

### Step 1: Start from the `.context.example` template

Every `.context.example` file contains:
- The primary and secondary hats (who should create this)
- Sources to collect from (where the data lives)
- A thinking framework (how to reason about the content)
- Anti-patterns (common mistakes)
- Quality checks (how to verify completeness)
- The structured template (sections to fill in)

Read the header block thoroughly. It's the recipe for creating a good file.

### Step 2: Wear the right hat

The primary hat determines the PERSPECTIVE of the content. If the primary hat
is PMM, the file should read like it was written by a world-class product
marketing manager. If the primary hat is SE, it should read like it was written
by a senior solutions engineer who's given 200 demos.

The secondary hats contribute DATA but not perspective. The PMM writes the
competitive intelligence file, but the AE provides the call recordings, the SE
provides the bake-off results, and the customer provides the win/loss story.

### Step 3: Collect from the listed sources

Each `.context.example` lists specific sources:
- Internal documents (pricing strategy, architecture docs, CLAUDE.md)
- People to interview (AEs, SEs, customers, executives)
- External sources (competitor websites, industry reports, salary data)
- Data systems (CRM, call recordings, analytics, billing data)

Don't skip sources. The quality of the `.context` file is proportional to the
breadth of sources consulted. A competitive intelligence file based only on
competitor websites is shallow. One that also includes AE call recordings,
lost deal post-mortems, and customer feedback is deep and actionable.

### Step 4: Apply the thinking framework

Each `.context.example` includes a thinking framework specific to its domain.

Examples:
- **Pricing:** "For each tier, ask: who is the buyer? What's their budget
  authority? What's the purchase process? What are they comparing us to?"
- **Competitive:** "For each competitor, answer: when do prospects mention them?
  What's their real strength? What question can we plant that they can't answer?"
- **Personas:** "For each persona, you need: identity, goal, pain, fear, trigger,
  evaluation process, language, objection."
- **Security:** "The CISO has three concerns: blast radius, visibility, control.
  Answer all three convincingly."

The framework prevents the file from being a data dump. It structures the
knowledge around the questions that matter.

### Step 5: Write for LLM consumption

**Writing rules:**

1. **Be specific, not vague.** "$0.15/hr for browser containers, 7.5x markup"
   not "competitive pricing for containers." The LLM needs exact numbers to
   produce exact output.

2. **State assumptions explicitly.** "Assumes 50-person engineering team, 50
   PRs/week, senior engineer at $130/hr fully loaded." If the LLM doesn't
   know the assumptions, it will invent different ones.

3. **Use structured formats.** Tables for data. Bullet lists for enumeration.
   Headings for navigation. The LLM parses structured content more reliably
   than prose paragraphs.

4. **Include the reasoning, not just the conclusion.** Don't just say "Team
   tier is $2,990/month." Say "Team tier is $2,990/month because at this ACV
   ($36K/year), a VP Eng can sign without procurement, it funds the inside
   sales team, and for a $20M ARR company it's 0.18% of revenue." The LLM
   uses the reasoning to generate contextually appropriate messaging.

5. **Write in the voice the LLM should channel.** If the file will inform
   customer-facing content, write it in the tone and vocabulary the customer
   should hear. The LLM mirrors the voice of its input.

6. **Label what's verified vs estimated.** "SOC 2 Type II: in progress (target
   Q3 2026)" not "SOC 2 Type II: yes." The LLM must not make claims that
   aren't true. Explicit labels prevent hallucinated compliance.

### Step 6: Quality check

Every `.context.example` includes a quality checklist. Run through it before
declaring the file complete. Common checks:

- [ ] Every claim is verifiable (source cited or derivable)
- [ ] No internal-only information that shouldn't be exposed (account IDs, credentials)
- [ ] Numbers are internally consistent (pricing in one section matches pricing in another)
- [ ] The file is self-contained — an LLM reading ONLY this file (plus product_summary)
      has enough context to produce useful output
- [ ] Updated within the last 90 days (stale context produces stale output)

---

## The agentic process: how `.context` files fit into context management

### The problem of context management in agentic workflows

An agentic workflow is a multi-step process where an LLM (the agent) performs
a complex task by breaking it into sub-tasks, using tools, and managing its
own reasoning. The agent's effectiveness is bounded by what's in its context
window at each step.

The context window is finite. Even at 200K tokens, you can't load everything.
The agent must decide WHAT to load, WHEN to load it, and HOW MUCH to load.
This is context management — the most critical and least understood aspect of
agentic AI systems.

### Three layers of context

```
┌──────────────────────────────────────────────────┐
│  Layer 1: SYSTEM INSTRUCTIONS                    │
│  Always present. Defines the agent's identity,   │
│  capabilities, constraints, and tools.           │
│  Size: 2,000-10,000 tokens                       │
├──────────────────────────────────────────────────┤
│  Layer 2: DOMAIN CONTEXT (.context files)        │
│  Loaded per-task. Provides the domain expertise  │
│  the agent needs for the current task.           │
│  Size: 10,000-50,000 tokens                      │
├──────────────────────────────────────────────────┤
│  Layer 3: TASK CONTEXT (conversation, tool       │
│  results, prior outputs, user instructions)      │
│  Accumulates during the workflow. Grows over     │
│  time. May be compressed or summarized.          │
│  Size: 5,000-100,000+ tokens                     │
└──────────────────────────────────────────────────┘
```

`.context` files operate at Layer 2. They are:
- Loaded BEFORE the task begins (not discovered mid-task)
- Selected based on the task type (not loaded randomly)
- Stable across the task duration (not modified during execution)
- Removed after the task completes (not persisted into the next task)

This is different from Layer 1 (permanent) and Layer 3 (dynamic). `.context`
files are task-scoped domain expertise modules.

### Context selection in agentic workflows

When an agent receives a task like "Generate the Platform One-Pager," the
context management process is:

**1. Task classification**
The agent (or orchestrator) identifies what type of output is needed:
- Format: PDF, 1 page
- Audience: VP Eng, CTO
- Purpose: leave-behind after first meeting

**2. Context dependency resolution**
The agent looks up the task in the inventory and identifies required context:
- `product_summary.context` (always)
- `pricing_and_packaging.context` (pricing is on the one-pager)
- `narrative_and_messaging.context` (tone, language, value props)

**3. Context loading**
The agent loads the identified `.context` files into its working context.
Loading order matters — `product_summary` first (establishes the product),
then domain-specific files.

**4. Context verification**
Before generating, the agent confirms it has what it needs:
- Can I answer "what does the product do?" → product_summary: yes
- Can I answer "what does it cost?" → pricing_and_packaging: yes
- Can I answer "what tone to use?" → narrative_and_messaging: yes
- Anything missing? → No, proceed.

**5. Generation**
The agent produces the output with full domain context available.

**6. Context release**
After the task, the task-specific `.context` files are released from the
working context. The next task will load its own set.

### Why not just load everything?

Loading all 10 `.context` files (~3,500 lines, ~40,000 tokens) for every task
wastes tokens and introduces noise. An agent writing a security datasheet
doesn't need buyer personas or competitive intelligence. Loading them:
- Consumes context window capacity that could be used for deeper reasoning
- Introduces potentially conflicting guidance (messaging file says "lead with
  value," security file says "lead with controls" — which wins?)
- Makes the agent's attention more diffuse, reducing output quality

Selective loading is a feature, not a limitation. It mirrors how human experts
work: the SE preparing a security review doesn't re-read the sales deck. They
pull out the security documentation and focus.

### Context freshness and versioning

`.context` files become stale. Pricing changes. Competitors launch features.
New use cases emerge. Customer quotes are replaced by better ones.

**Freshness rules:**
- Every `.context` file has a "Last updated" date
- Files older than 90 days should be reviewed and refreshed
- After any major product change (new tier, new feature, new competitor),
  update affected `.context` files BEFORE generating new collateral
- The agent should check the "Last updated" date and flag stale context to
  the human operator

**Versioning:**
- `.context` files live in version control (git)
- Major changes (pricing restructure, new competitor) are committed with
  descriptive messages
- The `.context.example` template is never overwritten — it serves as the
  permanent reference for how to create and refresh the populated version

---

## The `.context` file lifecycle

```
1. DESIGN
   ├── Identify the knowledge domain
   ├── Choose the primary hat
   ├── List sources and secondary hats
   └── Write the .context.example template

2. POPULATE
   ├── Wear the primary hat
   ├── Collect from listed sources
   ├── Apply the thinking framework
   ├── Write the .context file
   └── Run quality checks

3. USE
   ├── Agent receives task
   ├── Agent selects relevant .context files
   ├── Agent loads files into context window
   ├── Agent generates output
   └── Agent releases context

4. MAINTAIN
   ├── Review freshness every 90 days
   ├── Update after major changes
   ├── Version in git
   └── Re-run quality checks after updates

5. EXTEND
   ├── Identify new knowledge domains not covered
   ├── Create new .context.example template
   ├── Populate new .context file
   └── Add to dependency graph in INVENTORY.md
```

---

## Design principles for `.context` files

### 1. One domain per file
A `.context` file covers ONE knowledge domain. Don't combine pricing and
competitive intelligence in one file — they serve different tasks, are
maintained by different hats, and change at different rates. Separation
enables selective loading.

### 2. Self-contained with one dependency
Each `.context` file should be usable with ONLY `product_summary.context`
as a companion. It should not require loading three other `.context` files
to make sense. Cross-references ("see pricing_and_packaging.context for
rates") are fine, but the file should still be useful without them.

### 3. Facts over opinions
"Our browser containers cost $0.15/hr" is a fact. "Our browser containers
are reasonably priced" is an opinion. The `.context` file should contain
facts. The LLM forms opinions (and messaging) from the facts. This
separation means the same facts can produce different messaging for
different audiences — the VP Eng hears "browser automation at scale"
while the CFO hears "$1.88 for 50 websites researched."

### 4. The template is the recipe
The `.context.example` template is not just a blank form. It's a detailed
recipe that tells a human (or future LLM) exactly how to create the
populated version. The header block should be thorough enough that someone
with no prior context can produce a quality `.context` file by following
the instructions.

### 5. Optimize for LLM parsing
- Use Markdown headings (LLMs use these for section navigation)
- Use tables for structured data (LLMs parse tables more reliably than prose)
- Use consistent formatting (same patterns across all files)
- Keep lines under 80 characters where possible (some context loaders truncate)
- Avoid deeply nested structures (flatten to 2 levels max)

### 6. Include reasoning, not just data
"Team tier is $2,990/month" is data. "Team tier is $2,990/month because a
VP Eng can sign at this ACV without procurement, it funds the inside sales
team, and for a $20M ARR company it's 0.18% of revenue — invisible in
the budget" is reasoning. The LLM uses reasoning to generate contextually
appropriate output. Data alone produces generic output.

---

## Relationship to other knowledge systems

| System | Scope | Audience | Freshness | Relationship to .context |
|--------|-------|----------|-----------|------------------------|
| CLAUDE.md | Codebase conventions and architecture | LLM coding assistant | Changes with code | `.context` files reference CLAUDE.md for technical truth but add business/market knowledge CLAUDE.md doesn't contain |
| README.md | Project overview for humans | Developers | Low-frequency updates | `.context` files may overlap with README content but are structured for LLM consumption, not human browsing |
| Documentation (docs/) | API reference, deployment guides | Developers, ops | Changes with releases | `.context` files cite docs but contain strategic/business knowledge docs don't cover |
| Memory (MEMORY.md) | Persistent cross-session knowledge | LLM assistant | Per-session updates | Memory is personal/project-specific. `.context` files are domain knowledge modules that any agent can use. |
| Tickets (tickets/) | Work-in-progress tasks | Team | Per-sprint | Tickets are temporal. `.context` files are reference knowledge that persists across sprints. |
| Guides (templates/guides/) | Customer-facing educational content | Prospects, customers | Per-release | Guides are outputs. `.context` files are inputs. The same `.context` files used to generate sales collateral can be used to generate guides. |

---

## Summary

`.context` files are the knowledge layer between human institutional expertise
and LLM task execution. They are:

- **Structured:** Markdown with headings, tables, and consistent formatting
- **Domain-specific:** One file per knowledge domain
- **Hat-aware:** Created by the right expert perspective
- **Selectively loaded:** Only the relevant files for each task
- **Maintained:** Reviewed every 90 days, updated on major changes
- **Versioned:** In git, with descriptive commits
- **Templated:** Every populated file has a `.context.example` counterpart
  that documents how to create and refresh it

They transform an LLM from a generic writer into a domain expert. The
difference between a hallucinated sales deck and an accurate, on-brand,
buyer-persona-targeted one-pager is whether the right `.context` files
were loaded before generation.
