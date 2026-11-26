明白！您需要的是一个学术项目主页（Project Webpage / GitHub Pages）的设计编排，通常基于 HTML/CSS（如学术界常用的 Nerfies 或 Academic Project Page 模板），它的核心是视觉冲击力、流媒体展示（视频/动图为主）和清晰的故事线。
对于一个具身智能（Embodied AI）和真实机器人（Real-world Robot）的项目，项目主页的设计必须以“看”为主，“读”为辅。以下是为您定制的 REAL 项目主页 (Project Webpage) 结构与素材编排方案：
🌐 页面顶部：Hero Section（核心吸引区）
【UI 布局】 居中排版，大标题，作者列表，以及跳转按钮。

标题 (Title): REAL: Exploratory, Communicative, and Deployable Vision-Driven Embodied Agents for Open-World Mobile Manipulation

作者 (Authors): Anonymous ECCV 2026 Submission

动作按钮 (Call-to-Action Buttons):  
📄 [Paper (PDF)]

💻 [Code (MCP Server & Agent)]

🗄️ [REAL-Bench Dataset]

▶️ [YouTube Video]



【核心视觉 (Teaser Video/Carousel)】

强烈建议： 不要放静态图。将 main_副本.pdf 图4中，机器人真实部署的连续帧（Ark LIFT2 移动、打开微波炉、抓取面包）制作成一个 10-15 秒的精华视频或高质量 GIF 放在这里。

画面配文 (Caption): Zero-shot sim-to-real deployment of the REAL agent on an Ark LIFT2 dual-arm mobile manipulator, executing long-horizon tasks via predictive planning and dynamic intent alignment.

📖 摘要与动机：Abstract & Motivation
【UI 布局】 占据页面 2/3 宽度的文本块，配合左右对比的示意图。

文本： 简述现有环境过度依赖“上帝视角（Oracle APIs）”和“完美指令”，导致难以在物理世界部署。我们提出 REAL 框架，通过禁止特权信息、引入模拟用户沟通，并基于 Qwen3-VL-8B 进行双阶段训练，实现强大的具身智能体。

视觉素材： 提取 head.pdf / main_副本.pdf 中的对比图（Fig. 1 左侧的 Prior Limitations vs. 右侧的 Our Solution）。 

排版建议： 使用两列布局，左侧展示“过去：直接透视冰箱里的面包”，右侧展示“现在：遇到两个不同的甜甜圈时，机器人头上冒出 ❓ 并主动向用户提问”。



🌟 亮点 1：统一的基础设施 —— MCP Server 架构 (The MCP Architecture)
这是本网页向开发者推销开源生态的核心卖点。
【UI 布局】 居中的架构图，配合下方三列式 (Three-column) 的特性说明。

视觉素材： 放入 supp_arch.jpg (MCP 路由架构图)。

特性说明 (列在图下方)：  
Unified Interface: 智能体发出统一的 TOOL CALL。

Intelligent Router: 路由机制将纯对话请求（如与用户沟通）与物理仿真请求（如 Isaac Sim 动作）解耦。

Seamless Sim-to-Real: 物理机器可以直接作为后端的替代品接入，实现真正的零代码修改迁移。



🛠️ 亮点 2：闭环探索与动态沟通 (Exploration & Intent Alignment)
【UI 布局】 大型系统流程图，配合可切换的 Tab 选项卡展示不同工具。

视觉素材 1 (系统大图)： 放置 env_design.jpg (Fig. 2)，展示从探索、记忆到基于大模型（Gemini 3 Flash）模拟用户交互的完整闭环。

视觉素材 2 (工具集展示)：  
使用网页前端组件（如视频 Carousel 或 Tab），展示四种无特权探索工具 (Privilege-Free Toolchain) 的动图或界面截图： 

nav_to: 跨容器导航

walk_around: 绕行扫描发现物品

detect: 目标检测并分配 Visual ID

gaze_at: 凝视对齐





🤖 亮点 3：第一人称视角的真机部署 (Real-World Deployment First-Person View)
【UI 布局】 沉浸式的宽屏展示。

视觉素材： 高清展示 real_world.pdf 中的 EMBODIED AGENT CONSOLE 界面截图。

网页交互建议： 建议将这个 Console 界面做成一个带局部放大的图片，或者录制一段真实运行时的屏幕录制视频。

配文： 重点指出在真实部署中，VLA 大模型如何通过 MCP Server 实时获取 ROBOT_CAM_01 的 RGB 图像，绘制 2D Bounding Box 并分配 ID（如微波炉和桌子），同时左侧展示任务进度条 (Planning Schedule) 和大模型的内部推理日志 (LLM Reasoning Engine)。

📊 评测基准与高保真环境 (REAL-Bench & Environments)
【UI 布局】 图库网格 (Image Grid) + 数据表格。

视觉素材 1 (高保真场景)： 将 train_scene_1.png、test_scene.png (户型俯视图) 以及 demo_layout.png (高渲染质量的桌面物品图：包含菠萝、面包、甜甜圈等) 排列成一个漂亮的 Image Gallery，展示基于 GRUtopia 的高保真物理环境。

视觉素材 2 (失败模式分析 Sankey 图)： 放置 main_副本.pdf 中的 Sankey 图 (Fig. 3)，展示任务成功率与错误归因（如 Object Confusion, Lost Memory）的流向，体现学术严谨性。

文本： 简述 REAL-Bench 包含 241 个任务（FDP, FODP, FDO, SUL 四大类），并强调经过 RL 优化的模型（SFT+RL）在解决交互歧义（SUL）上达到了 56.9% 的成功率，远超零样本基座模型。

📜 引用与致谢 (Citation & Acknowledgements)
【UI 布局】 灰色背景代码块。
@inproceedings{real2026,
  title={Exploratory, Communicative, and Deployable: Vision-Driven Embodied Agents for Open-World Mobile Manipulation},
  author={Anonymous ECCV 2026 Submission},
  booktitle={ECCV},
  year={2026}
}
👨‍💻 给前端开发的实现建议 (Implementation Tips):

模板选择：直接 clone GitHub 上的 Nerfies (nerfies.github.io) 或 Academic Project Page Template (eliahuhorwitz.github.io/Academic-project-page-template/)，这两个模板内置了响应式视频网格和轮播图，非常适合具身智能项目。

动图优先级：页面上所有的静态流程图（除了架构图 supp_arch.jpg）最好都替换为有数据流动的视频。比如 real_world.pdf 中的控制台，如果能录屏体现代码一行行输出、检测框实时移动的效果，会让网页看起来非常“硬核”且专业。

颜色主题：建议提取 env_design.jpg 中的主色调（淡紫色代表 Simulated User，淡绿色代表 Exploration Toolchain，深蓝色代表 MCP Router），作为网页各个版块的背景强调色。