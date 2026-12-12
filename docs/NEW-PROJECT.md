# Set up the ikaris stack in a project

About ten minutes per project.

## 1. Install the plugin (once per machine)

In Claude Code:

```text
/plugin marketplace add juniorworku/ikaris-stack
/plugin install ikaris@ikaris-stack
```

To work from a local checkout instead: `/plugin marketplace add ~/Documents/Code-bases/ikaris-stack`.

Third-party marketplaces don't auto-update. To update: `claude plugin update ikaris@ikaris-stack`, or turn on auto-update in `/plugin` → Marketplaces.

In Codex:

```shell
codex plugin marketplace add juniorworku/ikaris-stack
codex plugin add ikaris@ikaris-stack
```

Trust the routing hook once with `/hooks`. To update: `codex plugin marketplace upgrade`.

## 2. Turn it on for everyone in the project (optional)

Commit this to the project's `.claude/settings.json`, so teammates are offered the plugin when they trust the folder:

```json
{
  "extraKnownMarketplaces": {
    "ikaris-stack": { "source": { "source": "github", "repo": "juniorworku/ikaris-stack" } }
  },
  "enabledPlugins": { "ikaris@ikaris-stack": true }
}
```

## 3. Tell the agents how this project works

Copy [`templates/CLAUDE-workflow.md`](../templates/CLAUDE-workflow.md) into the project's `CLAUDE.md` and fill in each `<...>`. For Codex, copy [`templates/AGENTS-workflow.md`](../templates/AGENTS-workflow.md) into `AGENTS.md`; it also carries the routing rule, for installs without the hook. Ikaris mode and its workers read `CLAUDE.md` first, and its rules win over the stack's defaults. The block needs:

- the one command that runs every check
- the skills that run and drive the app (the "verify skills")
- any paid or outward commands that need a go-ahead

## 4. Give agents a way to prove behavior

If the project has no skill that launches and drives the app, run `/ikaris:create-verification-skill`. It writes `.claude/skills/verify-<app>/` with a feature map. Commit it. Without one, agents fall back to unit tests and the built-in `run` skill, which proves less.

## 5. Pick a model budget (once per person)

Run `/ikaris:setup-models` and pick `lean`, `standard` or `deep`. Skip it to keep `standard`.

## 6. First task

```text
/ikaris:mode <a small real bug>. repro first, then fix and verify.
```

Check that the reply names the playbook it chose, shows the failing repro and then the passing one, and cites the principles it applied.
