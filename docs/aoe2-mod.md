# 帝国时代 II 决定版 · EcoPartner 经济盟友

供 **本地单人遭遇战** 使用的可选 AI 脚本。玩家 1 发出固定数字口令，电脑盟友调整自己的村民采集目标，并在游戏内向玩家 1 回复当前偏好。无需联网、读取进程内存或打开作弊选项。

## 安装和验证

1. 在游戏模组管理界面打开本地模组目录。Windows 下通常为 `%USERPROFILE%\Games\Age of Empires 2 DE\<账号编号>\mods\local\`。把本项目里的 **EcoPartner 文件夹** 整体复制到这里。不要覆盖已有的同名模组。
2. 确认 `local\EcoPartner\resources\_common\ai\` 下有 `EcoPartner.ai` 和 `EcoPartner.per`。前者是空的识别文件，后者是规则脚本。在模组管理界面启用，再重进单人遭遇战大厅。若未列出，重启游戏，检查是否多套了一层目录或多了 `.txt` 扩展名。
3. 选择标准陆地随机地图和普通开局。建议先用不列颠人作为盟友文明。玩家 1 为你自己，玩家 2 为 **EcoPartner** 电脑盟友，两者同队且锁定队伍。可以加入一个不同队的普通电脑作为对手。不要加入其他人类或其他电脑盟友。确认游戏内聊天接收者为盟友。
4. 进入地图并解除暂停。预期能看到 `EcoPartner BALANCED`。先手动按 **Enter → 4 → Enter**，等待 `EcoPartner WOOD`，再用 **Enter → 1 → Enter** 恢复均衡。若没有回复，先查同队设置、玩家编号、模组启用状态和游戏聊天设置。不要连续重试。

## 口令

下表各列为目标百分比。它们是这个自定义盟友的策略约定。标准电脑对同一数字的行为可能不同。

| 数字 | 游戏内回复 | 食物 | 木材 | 黄金 | 石料 |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | EcoPartner BALANCED | 45 | 35 | 15 | 5 |
| 3 | EcoPartner FOOD | 65 | 25 | 5 | 5 |
| 4 | EcoPartner WOOD | 30 | 60 | 5 | 5 |
| 5 | EcoPartner GOLD | 30 | 25 | 40 | 5 |
| 6 | EcoPartner STONE | 30 | 25 | 5 | 40 |

回复表示脚本处理了口令。村民转岗有延迟，实际人数受资源可达性、现有工作和取整影响。脚本不会赠送资源。它最多训练到 24 名村民，尝试建设住房、伐木场、磨坊、采矿营地和农田。未设计完整的时代升级与对抗策略，部分特殊文明缺少这些建筑。

## 接入边界与测试

- 游戏内规则通过 `taunt-detected` 接收数字，并用 `acknowledge-taunt` 消费事件。只响应仍在游戏中且互为盟友的人类玩家 1。脚本带有排除多人、排除自定义剧情、限制 DE 二代模式和要求有人类盟友的加载条件。
- MCP 的游戏输入由外部程序发送。**脚本的加载条件无法拦截外部键盘输入**。只在已确认的本地单人对局使用数字口令。不在联机、观战、输入框已有文字或界面不明时发送。每次先确认上次的游戏内回复。
- 运行 `python -m unittest discover -s tests -p "test_aoe2_mod.py" -v`。测试读取实际脚本，检查目录、条件加载、命令范围，并模拟五种口令和重复检测。未在游戏引擎中编译或实机验收。

## 参考资料

[AI 文件结构和本地安装目录](https://steamcommunity.com/app/813780/discussions/0/4208119548515497753/) · [AoE2 AI Reference 加载条件](https://airef.github.io/tables/load-if.html) · [指令表](https://airef.github.io/commands/commands-index.html) · [开发者社区的数字侦测示例](https://forums.ageofempires.com/t/creating-simple-ai-scripts-for-your-custom-campaigns/210881) · [原版数字口令表](https://steamcommunity.com/sharedfiles/filedetails/?id=1912881515)
