---
name: "SKILL-CREATOR"
description: "Guide for creating and updating effective Claude skills with best practices."
---

# Skill Creator

Guidance for creating effective Claude skills.

## Core Structure
A skill requires:
- `SKILL.md` with YAML frontmatter:
  - `name`: kebab-case identifier
  - `description`: clear trigger phrase describing when to activate
- Actionable steps, guidelines, tool usage instructions, and examples.
- Supporting scripts or templates in subdirectories where relevant.

## Best Practices
- Focus on specific workflows.
- Provide concrete input and output examples.
- Avoid duplicate dependencies or overly complex abstractions.
