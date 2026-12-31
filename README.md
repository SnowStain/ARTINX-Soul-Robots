# ARTINX-Soul 机体仓库

[模拟器](https://github.com/SnowStain/Simulator) · [新建机体分支](https://github.com/SnowStain/ARTINX-Soul-Robots/issues/new?template=robot.yml) · [查看处理进度](https://github.com/SnowStain/ARTINX-Soul-Robots/actions/workflows/submit.yml)

共 19 套地面机体和 2 台无人机库。每个分支独立保存模型和配置。游戏内从「导入机体 → 机体仓库」选择机体。原装配置使用当前游戏配套的模型和控制器。带 .soulrig 的分支还可导入私人副本，修改名称、动作和按键，在车库试驾。

## 公开投稿

1. 登录 GitHub 后点「新建机体分支」。保留标题前缀，填写机体名。
2. 上传一个英文文件名的 ZIP。内含单个 .soulrig，或一个 URDF 和它引用的 STL、OBJ。请移除个人资料、保密图纸和未获授权的文件。附件和分支均公开。
3. 确认公开授权后提交。工作流只检查文件封装，不执行投稿内容。成功后生成独立分支 `community/投稿编号`。例如第 8 号投稿生成 `community/8`。游戏内在社区分支输入编号即可读取。失败请查看处理进度，修正后新建投稿。
4. 每次提交均创建新分支，已有机体分支禁止修改、强推和删除。上传新版本请再投稿。装甲和参数由游戏导入时复核，仓库收录不代表通过正式比赛检录。

## 机体目录

| 分支 | 机体 | 文件 |
| --- | --- | --- |
| [305](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/305) | 南方科技大学ARTINX 27 平衡步兵 | 原装 · URDF · .soulrig |
| [2711](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2711) | 南方科技大学ARTINX 27 六轴快换重装 | 原装 |
| [2712](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2712) | 华农26双臂魔改 | 原装 |
| [2733](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2733) | 南方科技大学ARTINX 27 过洞步兵 | 原装 · URDF · .soulrig |
| [2734](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2734) | 南京理工主动悬挂步兵 | 原装 |
| [2734-urdf](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2734-urdf) | 南京理工国赛主动悬挂步兵 | 原装 · URDF · .soulrig · K 键联动 |
| [2735](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2735) | 华东理工 ORIGIN 串联腿平衡步兵 | 原装 |
| [2736](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2736) | 华农 Taurus 过洞步兵 | 原装 |
| [2737](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2737) | 嘉庚 TCR 折叠全向步兵 | 原装 |
| [2738](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2738) | 嘉庚 TCR 四腿压缩步兵 | 原装 |
| [2761](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2761) | 南方科技大学ARTINX 27 四机机库 | 原装 |
| [2764](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2764) | ARTINX 云隼 AS-4 四机机库 | 原装 |
| [2771](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2771) | 南方科技大学ARTINX 27 狗腿哨兵 | 原装 · URDF · .soulrig |
| [2773](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2773) | 南方科技大学ARTINX 27 过洞大小 yaw 哨兵 | 原装 · URDF · .soulrig |
| [2774](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2774) | 东北大学 TDT 四轴越隧哨兵 | 原装 · URDF · .soulrig |
| [2775](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2775) | 华农 Taurus 过洞哨兵 | 原装 |
| [2776](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/2776) | 北理工追梦变形哨兵 | 原装 |
| [taurus-national](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/taurus-national) | 华农 Taurus 过洞步兵 · 国赛 · 大小 Yaw | 原装 |
| [njust-provincial](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/njust-provincial) | 南京理工主动悬挂步兵 · 省赛 · 丝杆舵轮 | 原装 |
| [njust-regional](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/njust-regional) | 南京理工主动悬挂步兵 · 分区赛 · 直驱全向轮 | 原装 |
| [dogleg-three](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/dogleg-three) | 南方科技大学ARTINX 27 狗腿哨兵 · 三摩擦 | 原装 |
| [balance-three](https://github.com/SnowStain/ARTINX-Soul-Robots/tree/balance-three) | 南方科技大学ARTINX 27 平衡步兵 · 三摩擦 | 原装 |

## 文件说明

- `robots.json` 固定首批分支和提交，`robot.json` 记录各文件的字节数与 SHA-256。社区分支按投稿编号直接读取，不改动主目录。
- 游戏导入文件最大 32 MB，ZIP 解压后最大 64 MB。URDF 最多 200 万字符。联机包压缩编码后每台不超过 2.8 MB，房间总计不超过 6 MB。在准备前共享并等待同步。
- 原装模型保留原项目的来源说明和权利归属。学校和战队名称只用于标明设计来源。详见[第三方声明](https://github.com/SnowStain/Simulator/blob/main/THIRD_PARTY_NOTICES.md)。
