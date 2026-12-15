# Persona Library

An open-source library of deep persona profiles for the tools that run modern work. Community-validated. Exportable. Open for contribution.

**353 personas** (200 app personas + 153 domain and agent-team personas) across 20 categories, with a community comment system for real-user validation.

---

## What This Is

Each persona is a structured markdown file describing a specific type of user for a specific product. Not demographics. Not marketing segments. The actual person — their goals, frustrations, worldview, the moment the product clicked, and what would make them leave.

These personas are designed to be consumed by:
- **Product teams** — as input to design decisions, PRDs, and user stories
- **AI systems** — as context primers for MCP servers, system prompts, and product-aware agents
- **Researchers** — as starting points that real users can validate and extend

## Use as an AI Primer (MCP / System Prompt)

Personas are designed to be loaded into AI tools as **context primers** — structured user empathy that makes AI product-aware.

When an AI agent reads a persona before handling a task, it stops giving generic answers. It understands *who* the user is, what they're trying to do, what frustrates them, and what success looks like. The result: AI that speaks the user's language and anticipates their needs.

### How it works

1. **Add persona files to your MCP server** as resources your AI can read
2. **AI loads the relevant persona** before responding to a user interaction
3. **Responses are now grounded** in real user research — goals, frustrations, worldview, jobs-to-be-done

### Example: MCP Resource

```typescript
// In your MCP server
server.resource("persona-notion-user", async () => ({
  contents: [{
    uri: "persona://notion-primary-user",
    mimeType: "text/markdown",
    text: fs.readFileSync("personas/apps/notion-primary-user.md", "utf-8")
  }]
}));
```

### Example: System Prompt Injection

```text
You are a support agent for Notion. Before responding, consider this user persona:

[contents of notion-primary-user.md]

Use this context to tailor your tone, anticipate frustrations,
and speak to what this user actually cares about.
```

### What the AI gains

| Persona Field | What it gives the AI |
|---|---|
| **Identity** | Who this person is — role, mindset, experience level |
| **Intention** | What they're trying to accomplish right now |
| **Outcome** | The result they expect to produce |
| **Goals** | What drives their product usage |
| **Frustrations** | What to avoid saying or doing |
| **Worldview** | How they think — language, mental models, values |
| **Aha Moment** | The experience that made the product click |
| **Success Signal** | How they define "this is working" |
| **Churn Trigger** | What would make them leave |
| **Job Story (JTBD)** | The underlying job they hired the product for |

The structured format means AI can parse and reason about each dimension independently. No ambiguity. No hallucinated user profiles. Real research, community-validated.

### Why this matters

Most AI tools today respond generically because they have no user context. Personas close that gap. Instead of building custom prompts for every interaction, you load a persona file and the AI *already knows* how your users think.

This is the difference between:
- ❌ "Here's how to use the feature..."
- ✅ "Since you're building a second brain, here's how this fits your workflow..."

---

## Quick Start

```bash
# Clone the repo
git clone https://github.com/AriyaSrfZ/haross-persona-library.git
cd haross-persona-library

# Browse personas
ls personas/apps/

# Read a persona
cat personas/apps/notion-primary-user.md

# Machine-readable index
cat personas/index.json
```

## Website

The website is a Next.js app in `/site/` that renders all personas with search, filtering, and a contribution form.

```bash
cd site
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Project Structure

```
persona-library/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       ├── validate-comments.yml
│       ├── build-index.yml
│       └── preview-deploy.yml
├── personas/
│   ├── apps/              # 200 app personas
│   ├── comments/           # Community contributions
│   ├── index.json          # Generated — do not edit
│   ├── INDEX.md            # Generated — do not edit
│   └── SCHEMA.md
├── site/                   # Next.js website
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   └── lib/
│   └── package.json
├── scripts/
│   ├── build-index.py
│   ├── validate-schema.py
│   └── add-persona.py
├── CONTRIBUTING.md
└── README.md
```

## Persona Format

Each persona is a markdown file with YAML frontmatter:

```yaml
---
name: "The Notion Second-Brain Builder"
pid: APP-055
id: notion-primary-user
version: 1.0
author: "@jonathan-trustOS"
type: ux
category: technical
app: notion
tags: [notion, productivity, knowledge-management]
license: CC0
---
```

Followed by 14 structured sections: Identity, Intention, Outcome, Goals, Frustrations, Worldview, Scenario, Context, Impact, Composability, Aha Moment, Job Story (JTBD), Success Signal, and Churn Trigger.

## Comment System

Real users can validate, correct, and extend persona descriptions. Comments are stored in `personas/comments/APP-XXX.yml` and rendered alongside the persona on the website.

Five comment types: `confirm`, `correct`, `add`, `edge-case`, `context`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to submit.

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/build-index.py` | Regenerate index.json and INDEX.md |
| `scripts/build-index.py --validate` | Validate all persona files |
| `scripts/build-index.py --check` | CI check if index is current |
| `scripts/validate-schema.py` | Validate comment YAML files |
| `scripts/add-persona.py` | Scaffold a new persona file |

## CI/CD

Three GitHub Actions:

1. **validate-comments.yml** — On PRs touching `comments/*.yml`, validates YAML schema
2. **build-index.yml** — On merge to main, regenerates index.json and INDEX.md
3. **preview-deploy.yml** — On any PR, deploys a Vercel preview

## License

MIT License for repository tooling and scripts (see [LICENSE](LICENSE)); individual persona profiles are CC0 (public domain).
