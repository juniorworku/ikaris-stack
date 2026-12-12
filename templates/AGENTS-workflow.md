## Workflow (ikaris stack)

For a task that touches more than one file, needs a design choice, chases a bug of unknown cause or a perf issue, or is a long or multi-part ask: use `$ikaris:mode` (or read `<ikaris folder>/skills/mode/SKILL.md` in full and follow it). Smaller tasks: work directly and verify on the real artifact. Guide: https://github.com/juniorworku/ikaris-stack/blob/main/docs/USAGE.md

- **Checks:** `<one command that runs tests, lint, format and types>`
- **Verify skills:** `<project skill that runs and drives the app>` for `<surface>`.
- **Languages:** `<python | kotlin | typescript>` (ikaris picks the matching best-practices skill).
- **Ask first (in addition to the ikaris guardrails):** `<project-specific paid or outward commands>`
- **Trunk:** `main`. PR title `type(scope): subject`.
