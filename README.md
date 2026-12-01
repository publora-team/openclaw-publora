# Publora for OpenClaw

Draft, schedule and publish social posts from OpenClaw to LinkedIn, X, Instagram, Threads, TikTok, YouTube, Facebook, Bluesky, Mastodon and Telegram.

This plugin connects OpenClaw to the hosted [Publora](https://publora.com) MCP server at `https://mcp.publora.com/mcp`. It contains no code: only the connection settings, this README and an icon. Publora runs the server.

## Install and connect

```bash
openclaw plugins install clawhub:@publora/publora
```

Enable the plugin, then sign in to Publora when OpenClaw asks. Sign-in uses OAuth in the browser, so there is no API key to paste. You can also ask the agent to connect Publora in a direct chat.

## Requirements

- A Publora account with at least one social account connected in the [dashboard](https://app.publora.com).
- The free Starter plan includes MCP access: 15 posts a month and 3 connected social accounts, with up to 3 scheduled posts at a time, up to 7 days ahead. Every network except X is supported on Starter.
- Pro is priced per connected account, from $5.99 per account a month. Agency starts at $59 a month. Details: [publora.com/pricing](https://publora.com/pricing)

## What the agent can do

The server has 73 tools. 29 of them only read data.

Personal accounts:

- List connected accounts, plan limits and posts
- Create drafts, schedule posts, publish right away, edit and delete posts
- Upload media and attach it to a post
- Read post and profile statistics where the network provides them
- On LinkedIn: react, comment, reshare and @mention people or companies

Agency accounts (`company_*` tools):

- Work in client workspaces, manage members, invitations and access
- Create, schedule and approve posts per workspace. Agency posts go to LinkedIn, X, Threads, Bluesky and Mastodon; other networks are skipped
- Generate links that let a client connect their own social accounts
- Manage webhooks and read the audit log

The agent writes the post text. Publora schedules and publishes it. Pinterest can be connected but not published to.

## Actions that change things

Some tools act outside the chat: they publish posts publicly, delete posts and media, disconnect social accounts, email invitations, change workspace access, transfer account ownership and create, change or revoke webhooks. Ask for these actions explicitly and check the target account or workspace before you confirm. The server tells the agent to confirm such steps with you first.

## Data and network

- Network: `https://mcp.publora.com/mcp` only
- Publora stores your posts, media and connected accounts as described in its [privacy policy](https://publora.com/privacy)

## Links

- Setup guide for MCP clients: [docs.publora.com/mcp/client-setup](https://docs.publora.com/mcp/client-setup)
- Agent Skills: [github.com/publora/skills](https://github.com/publora/skills)
- Support: <support@publora.com>

## License

MIT for the files in this repository. The Publora name and logo belong to Publora.
