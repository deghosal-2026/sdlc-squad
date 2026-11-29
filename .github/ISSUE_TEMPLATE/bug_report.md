---
name: Bug report
about: A skill produced a wrong or malformed artifact
title: "[bug] <skill-name>: <what the artifact got wrong>"
labels: bug
---

**Skill (role/name)**

**What the input was** (redact personal data before pasting)

**What the artifact got wrong**

**Which output-schema rule it broke** (see `shared/output-schemas/`)

- [ ] A `[CONFIRM]` was invented instead of marked
- [ ] A table did not match its schema columns
- [ ] An ID prefix was wrong or unregistered (see `shared/system-conventions.md` §ID prefixes —
      e.g. REQ-n / US-n / MS-n / DEP-n / T-n / FM-n / TC-n; always hyphenated)
- [ ] A non-ISO date appeared
- [ ] An owner/date/ticket key was fabricated
- [ ] The Import target block was missing or wrong
- [ ] A failure mode's Detection cell was `—` (or only a test)
- [ ] A non-story row (an Epic, a task) appeared in the stories table
- [ ] A story or sub-task's Serves cell was missing
- [ ] A `DEP-n` was minted locally instead of taken from the TPM roadmap

**Expected artifact shape**