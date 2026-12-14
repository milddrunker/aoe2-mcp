# 帝国时代 2 决定版

**玩家席位走视觉操控。** 服务只识别 Windows Steam 版的 AoE2DE_s.exe。外部智能体根据游戏画面选动作。可选的 [EcoPartner 单人经济盟友](aoe2-mod.md) 是另一名电脑玩家，不替你操作主城，也不读取对手数据。

## 试跑一轮

1. 在本机创建单机遭遇战，选默认决定版键位，推荐无边框窗口。先只读运行，游戏放在前台，不要打开聊天、商店或登录窗口。
2. 调用 capabilities 和 observe，确认图像确实来自自己的对局。打开输入后，每一步都用最新截图给出的 frame_id。
3. 用 command 的 town_center 查看城镇中心，核实选择框和食物，再用 queue_villager。观察队列。没有空位或食物时不要重复按。
4. 用 idle_villager 找空闲村民。再次观察，如果选中的是村民，可用 build_house 进入放置模式，根据新画面点选有效格。用 click 的右键让已选村民采集。拖框使用 drag。
5. 默认不开放聊天指令。只有玩家 1 在离线单机局中与 EcoPartner 结盟，且局中没有其他真人，才可同时传入 --solo-ally 与 --enable-input，发送固定数字信号。不要在大厅或文本框内使用。

## 工具语义

- town_center_train 连按 H、Q。默认逐步操作更容易核对选择。
- research_loom、advance_age 要求已选城镇中心。build_house、build_mill、build_lumber_camp 等要求已选合适的村民。
- assign_group_1 到 assign_group_9 会改变编组。select_group_1 到 select_group_9 选取已有编组。
- toggle_pause 切换暂停，不能保证一定处于暂停。自定义键位或输入法会影响结果。
- 离线测试覆盖输入约束、坐标、插件规则和协议，不含游戏实测。

键位参考 [官方教学](https://www.ageofempires.com/learn-to-play/match-goals-aoe2/) 与 [决定版默认快捷键表](https://rutaaimperial.com/en/hotkeys/)。以实际游戏设置为准。
