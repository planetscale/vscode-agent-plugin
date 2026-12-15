# Agent Plugin for VS Code and Copilot CLI

Agent plugin that bundles the [PlanetScale MCP server](https://planetscale.com/docs/connect/mcp), [Database Skills](https://db-skills.com/) and [PlanetScale Skills](https://github.com/planetscale/skills) for GitHub Copilot. Works with both **VS Code** and the **Copilot CLI**.

## What's included

**MCP Server** — Authenticated access to your PlanetScale organizations, databases, branches, schema, and Insights data. No local setup required.

**Database Skills** — Expert knowledge for MySQL, PostgreSQL, Vitess, and Postgres sharding (Neki), loaded on-demand into Copilot's context.

**PlanetScale Skills** — Guidance for operating PlanetScale itself: safety reviews, approval rules, the `pscale` CLI, Query Insights and the MCP server.

## Install

This plugin is being submitted to the [copilot-plugins](https://github.com/github/copilot-plugins) and [awesome-copilot](https://github.com/github/awesome-copilot) marketplaces. Once accepted, it will be discoverable via `@agentPlugins` in VS Code and `copilot plugin marketplace browse` in the CLI.

Until then, you can install it directly from this repo.

### Copilot CLI

```bash
copilot plugin install planetscale/vscode-agent-plugin
```

See [Installing plugins](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing) for more details.

### VS Code

1. Clone the repo:

   ```bash
   git clone https://github.com/planetscale/vscode-agent-plugin.git
   ```

2. Register the plugin path in your VS Code settings (`Cmd+,` / `Ctrl+,`, search for `chat.plugins.paths`):

   ```jsonc
   // settings.json
   "chat.plugins.paths": {
     "/path/to/vscode-agent-plugin": true
   }
   ```

3. Reload VS Code.

> Agent plugins require the `chat.plugins.enabled` setting to be enabled (on by default in VS Code 1.100+). See [Agent plugins in VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-plugins) for more details.

### Verify it loaded

- **Skills**: Open the Chat view and select the gear icon > **Configure Skills** — you should see `mysql`, `postgres`, `vitess`, and `neki` listed, along with the `planetscale-*` skills
- **MCP**: Check the MCP server list to confirm the `planetscale` server is connected

## Skills source and sync

Skills are sourced from the [planetscale/database-skills](https://github.com/planetscale/database-skills) and [planetscale/skills](https://github.com/planetscale/skills) repositories. A copy lives in `skills/` for install compatibility, and Git submodules at `database-skills/` and `planetscale-skills/` track the upstreams.

[Update Skills](.github/workflows/update-skills.yml) runs Mondays at 09:00 UTC and can also run manually on `main`. If the upstream commits and bundled skills are unchanged, it does nothing.

When skills change, the workflow opens or updates one patch release PR with the submodule pins, bundled skills, both plugin manifests, Release Please manifest and changelog. If another release is pending, finish it first and rerun Update Skills.

Keep the generated release title, notes and `autorelease: pending` label intact. On merge, [Release](.github/workflows/release.yml) uses Release Please to tag the merge commit and publish the plugin archive from that tag. Other plugin changes still use the regular Release Please flow.
