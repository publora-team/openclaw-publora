"""Build the ClawHub edition of a Publora skill from the claude-code-publora output."""
import re, sys, shutil, pathlib, yaml
src = pathlib.Path(sys.argv[1])            # e.g. ~/publora-tos/skills/linkedin-analytics
dst = pathlib.Path(sys.argv[2])            # e.g. clawhub-skills/publora-linkedin-analytics
version = sys.argv[3]
if dst.exists(): shutil.rmtree(dst)
shutil.copytree(src, dst)
raw = (dst / "SKILL.md").read_text()
_, fm, body = raw.split("---", 2)
fm = yaml.safe_load(fm)
new = {
    "name": dst.name,
    "description": fm["description"].replace("(use linkedin-post)", "(use the publora-linkedin skill)"),
    "version": version,
    "metadata": {"openclaw": {
        "requires": {"env": ["PUBLORA_API_KEY"], "bins": ["curl"]},
        "primaryEnv": "PUBLORA_API_KEY",
        "envVars": [{"name": "PUBLORA_API_KEY", "required": True,
                     "description": "Publora API key (sk_...) from app.publora.com/dashboard/api. LinkedIn statistics are only available over the REST API, which needs this key."}],
        "homepage": "https://publora.com",
    }},
}
body = body.replace("- The Publora MCP server (`https://mcp.publora.com/mcp`) connected to your agent; it signs in with OAuth.",
    "- `PUBLORA_API_KEY` set to a Publora API key from [app.publora.com/dashboard/api](https://app.publora.com/dashboard/api) (statistics use the REST API).\n"
    "- For reactions, comments and reshares: the Publora MCP server (`https://mcp.publora.com/mcp`) connected to your agent, see [setup](references/setup.md).")
body = body.replace("what content resonates with my audience", "what content works best with my audience")
(dst / "SKILL.md").write_text("---\n" + yaml.safe_dump(new, sort_keys=False, allow_unicode=True, width=1000) + "---" + body)
setup = dst / "references" / "setup.md"
s = setup.read_text()
s = s.rstrip("\n") + (
    "\n\n## OpenClaw\n\nConnect the MCP server with your API key, kept in `PUBLORA_API_KEY`:\n\n"
    "```bash\nopenclaw mcp set publora '{\"url\":\"https://mcp.publora.com/mcp\",\"transport\":\"streamable-http\",\"headers\":{\"Authorization\":\"Bearer ${PUBLORA_API_KEY}\"}}'\n```\n\n"
    "Then check it with `openclaw mcp probe publora`.\n")
setup.write_text(s)
print("built", dst)
