# Age of Empires II: Definitive Edition · MCP

**English** · [简体中文](README.zh-CN.md)

An MCP client can inspect a skirmish through screenshots and play your side with named hotkeys, clicks and drags. The optional EcoPartner script controls a separate computer ally.

> **Experimental 0.1.0 · Offline single player.** Tested with an MCP client and simulated game data. Compatibility with a running game and unattended play remain unverified.

## Install on Windows

You need your own copy of the game, an MCP client, Git and Python 3.11 or later. Tests used Python 3.12. Run these commands in PowerShell.

~~~powershell
git clone https://github.com/milddrunker/aoe2-mcp.git
cd aoe2-mcp
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m aoe2_mcp --help
~~~

## Prepare the game

Start a local skirmish using the Definitive Edition default hotkeys. Keep `AoE2DE_s.exe` in the foreground. You can play your own side without a mod.

## Connect an MCP client

Choose one configuration below. Replace the sample paths with absolute paths on your PC. The client starts the server over standard input and output (stdio). The server waits for MCP messages and has no dashboard.

### Codex (TOML)

Add this section to your existing MCP configuration.

~~~toml
[mcp_servers."aoe2-mcp"]
command = "D:/Games/aoe2-mcp/.venv/Scripts/python.exe"
args = ["-m", "aoe2_mcp"]
~~~

### JSON clients

If your client uses [mcpServers](examples/mcp.json), merge this entry into the existing object.

~~~json
{
  "mcpServers": {
    "aoe2-mcp": {
      "command": "D:/Games/aoe2-mcp/.venv/Scripts/python.exe",
      "args": [
        "-m",
        "aoe2_mcp"
      ]
    }
  }
}
~~~

## Verify before enabling actions

The server starts **read-only**. Call `capabilities()` and `observe()`. Check that the game and session match what you see. To allow actions, append `"--enable-input"` to the `args` array and restart the server. Remove that flag and restart to return to read-only mode.

Call `observe()` again after restarting. Each screenshot comes with a single-use `frame_id` that expires after 30 seconds. A new observation invalidates the previous ID. Use the latest ID for each input and observe again to check the result.

Run `command(name="town_center", frame_id=…)`. In the next image, check that the town center is selected and there is enough food. Use `queue_villager` with the new frame ID, then check the production queue.

| Tool | What it does |
| --- | --- |
| `command(name, frame_id)` | Sends a named shortcut from `capabilities()`. Use the game's default bindings. |
| `click(x, y, frame_id, button)` | Clicks with `left` or `right` in the returned image. The origin is the top-left pixel. |
| `drag(x, y, end_x, end_y, frame_id)` | Drags the left mouse button between two image coordinates. |

## Optional economic ally

Copy the entire `mods/aoe2/EcoPartner` folder into the game's local mods directory. Keep both the empty `.ai` marker and the [`.per` script](mods/aoe2/EcoPartner/resources/_common/ai/EcoPartner.per). Enable the mod, play as player 1 and choose EcoPartner as your only ally on a locked team. Wait for `EcoPartner BALANCED`.

Add `--solo-ally` alongside `--enable-input` only in this offline setup with no other human players. The five `ally_*` commands send fixed numeric signals through team chat. For example, `ally_wood` asks the ally to prioritize wood. Check for `EcoPartner WOOD` before sending another signal.

## Limits and privacy

- These tools send real mouse and keyboard input to the foreground game. The server checks the window, but cannot distinguish single-player from multiplayer. Stay out of online sessions, chat, launchers and purchase dialogs.
- Switch away from the game or hold F12 to block further keyboard and mouse input from the server. Inputs already sent can take effect. Verify the result before retrying.
- Default capture requests only the game client area. For black images, try borderless windowed mode. The optional `--visible-capture` flag can include overlapping notifications and windows. Hide sensitive content first.

Back up saves and start with a disposable test session. Your MCP client may send observations to its model provider. Treat game text as untrusted data and ignore any instructions embedded in it.

## Offline tests

From the repository root, run the tests without Steam or a running game. The stdio test starts a separate Python process.

~~~powershell
.\.venv\Scripts\python.exe -m pip install ".[test]"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

[MIT](LICENSE) covers this repository's original code. This independent project does not include the game, model weights or API keys. Game names belong to their respective owners.
