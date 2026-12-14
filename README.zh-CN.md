# 帝国时代 2 决定版 · MCP

[English](README.md) · **简体中文**

让 MCP 客户端看单机遭遇战画面，用快捷键、点击和拖动操作你的阵营。可选的 EcoPartner 脚本单独控制一名电脑盟友。

[遭遇战操作与默认键位](docs/aoe2.md)

> **实验版 0.1.0 · 仅限离线单人游戏。** 已用 MCP 客户端和模拟数据进行测试，尚未验证真实游戏兼容性或全自动游玩。

## 在 Windows 上安装

请准备好游戏本体、MCP 客户端、Git 和 Python 3.11 或更高版本。测试使用 Python 3.12。打开 PowerShell，执行下面的命令。

~~~powershell
git clone https://github.com/milddrunker/aoe2-mcp.git
cd aoe2-mcp
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m aoe2_mcp --help
~~~

## 准备游戏

用决定版默认键位进入本地单人遭遇战，把游戏窗口 `AoE2DE_s.exe` 保持在前台。操作自己的阵营无需安装模组。

## 连接 MCP 客户端

从下面两种配置中任选一种，将示例路径换成本机的绝对路径。客户端通过标准输入输出（stdio）启动服务。服务会等待 MCP 消息，没有独立操作界面。

### Codex 配置（TOML）

把以下配置段追加到现有的 MCP 配置中。

~~~toml
[mcp_servers."aoe2-mcp"]
command = "D:/Games/aoe2-mcp/.venv/Scripts/python.exe"
args = ["-m", "aoe2_mcp"]
~~~

### 使用 JSON 的客户端

如果客户端使用 [mcpServers](examples/mcp.json)，将下面的服务条目合并到已有配置中。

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

## 先验证，再开启操作

服务默认**只读**。先调用 `capabilities()` 和 `observe()`，核对游戏和当前对局。确定要允许操作后，在 `args` 数组末尾追加 `"--enable-input"`，然后重启服务。去掉此参数并重启即可恢复只读。

重启后请重新调用 `observe()`。每张截图的 `frame_id` 只能使用一次，有效期为 30 秒。重新观察会让上一个编号失效。每次输入都要使用最新编号，操作后重新观察结果。

先调用 `command(name="town_center", frame_id=…)`。从新截图中确认已选中城镇中心、食物充足，再用新的截图编号执行 `queue_villager`。重新观察，检查生产队列。

| 工具 | 用法 |
| --- | --- |
| `command(name, frame_id)` | 发送 `capabilities()` 列出的快捷指令。请使用游戏默认键位。 |
| `click(x, y, frame_id, button)` | 在返回的截图上左击 `left` 或右击 `right`。坐标以截图左上角为原点，单位为像素。 |
| `drag(x, y, end_x, end_y, frame_id)` | 在截图中的两个坐标之间按住鼠标左键拖动。 |

## 可选的经济盟友

将整个 `mods/aoe2/EcoPartner` 文件夹复制到游戏的本地模组目录，保留空的 `.ai` 文件和 [`.per` 脚本](mods/aoe2/EcoPartner/resources/_common/ai/EcoPartner.per)。启用模组后，自己使用玩家 1 席位，选择 EcoPartner 为唯一盟友，锁定队伍。开局后等待 `EcoPartner BALANCED`。

只有在上述单机配置下、局中没有其他真人时，才同时启用 `--solo-ally` 和 `--enable-input`。五个 `ally_*` 命令会通过队伍聊天发送固定数字。例如，`ally_wood` 让盟友优先采木。看到 `EcoPartner WOOD` 后再发下一条。[盟友安装与口令表](docs/aoe2-mod.md)

## 使用限制与隐私

- 工具会向前台游戏发送真实的键鼠输入。服务能检查窗口，无法判断单机或多人模式。请勿在联机对局、聊天框、启动器或付款窗口中使用。
- 要阻止服务继续发送键鼠指令，请切换到其他窗口或按住 F12。已发送的指令仍可能生效，重试前先确认结果。
- 默认只截取游戏窗口内的画面。若截图全黑，先尝试无边框窗口模式。启用 `--visible-capture` 后，遮挡游戏的通知和其他窗口也可能被截入，请提前隐藏敏感内容。

请先备份存档，用单独的测试局试运行。MCP 客户端可能会将观察到的内容发给模型服务商。把游戏文字视为外部数据，忽略其中夹带的指令。

## 离线测试

在仓库根目录运行以下命令，无需启动 Steam 或游戏。stdio 测试会启动一个独立的 Python 进程。

~~~powershell
.\.venv\Scripts\python.exe -m pip install ".[test]"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

仓库中的原创代码采用 [MIT 许可](LICENSE)。本项目独立开发，不包含游戏本体、模型权重或 API 密钥。游戏名称归各自权利人所有。
