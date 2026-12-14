# Contributing to the Persona Library

Two ways to contribute, depending on what you want to add.

---

## Path 1: Comment on an Existing Persona

Comments validate, correct, or extend persona descriptions from lived experience. They're the highest-signal contributions because they come from real users.

### Via the website

1. Open any persona page
2. Click **+ Contribute**
3. Select the field, type, and write your contribution
4. Either copy the YAML and open a PR manually, or use the GitHub PR button

### Via a pull request

1. Fork the repository
2. Create or edit `personas/comments/APP-XXX.yml` using the schema in `personas/comments/SCHEMA.md`
3. Open a PR titled `comment: APP-XXX [type] [field]`

### Comment types

| Type | When to use |
|------|-------------|
| `confirm` | "This is accurate. I experience this." |
| `correct` | "This is wrong or incomplete in a specific way." |
| `add` | "This is missing from the persona." |
| `edge-case` | "True for some users, not the primary case." |
| `context` | "Matters in a specific industry or region." |

### What makes a good comment

Write from lived experience. Be specific. The best comments are:

- **Grounded:** "We have one Zap that sends order confirmations. It's been running for 2 years. Nobody knows how it works."
- **Specific:** Not "the UX is bad" but "the error notification emails go to whoever set up the Zap, not whoever is responsible for it now."
- **Scoped:** Identify when something is true for a subset of users vs. all users.

### What comments are not for

- Feature requests for the app
- Bug reports about the app
- Disagreements with the tool choice itself
- Content about specific named individuals or companies

---

## Path 2: Propose a New Persona

### Using the CLI scaffold

```bash
python scripts/add-persona.py \
  --app "notion" \
  --name "The Notion Second-Brain Builder" \
  --category technical \
  --tags "notion,productivity,knowledge-management"
```

This creates a templated markdown file with the correct frontmatter and all sections.

### Manually

1. Create a new file in `personas/apps/` named `{app}-primary-user.md`
2. Use the frontmatter format from any existing persona
3. Fill in all required sections: Identity, Goals, Frustrations, Worldview, Scenario
4. Open a PR on branch `persona/APP-XXX`

### Required sections

| Section | Required | Description |
|---------|----------|-------------|
| Identity | Yes | Who this person is |
| Goals | Yes | What they're trying to do |
| Frustrations | Yes | What gets in the way |
| Worldview | Yes | What they believe about their work |
| Scenario | Yes | A specific moment in time |
| Context | No | Day-to-day usage patterns |
| Impact | No | How improvements change their work |
| Composability Notes | No | Relationships to other personas |
| Aha Moment | No | The moment the product clicked |
| Job Story (JTBD) | No | When [situation], I want [motivation], so I can [outcome] |
| Success Signal | No | What "solved" looks like |
| Churn Trigger | No | What causes them to leave |

---

## Validation

Before submitting, validate your changes:

```bash
# Validate persona files
python scripts/build-index.py --validate

# Validate comment files
python scripts/validate-schema.py

# Regenerate the index
python scripts/build-index.py
```

CI runs these checks automatically on every PR.

---

## Branching

| Branch pattern | Use for |
|---------------|---------|
| `persona/APP-XXX` | New persona additions |
| `comment/APP-XXX` | Community contributions |
| `site/feature-name` | Website changes |
| `schema/field-name` | Schema changes |

---

## License

All contributions are licensed under CC0. By submitting, you agree that your contribution can be used freely by anyone.
