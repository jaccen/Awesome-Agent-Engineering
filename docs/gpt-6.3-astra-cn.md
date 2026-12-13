# GPT-6.3 Astra 专栏

[返回首页](../README_CN.md) · [English](gpt-6.3-astra.md) · [案例数据](../data/specials/gpt-6.3-astra.json) · [投稿](../CONTRIBUTING.md#gpt-63-astra-showcase)

从[《湖上晚归》](#hushang-wangui)开始，或直接看[案例画廊](#gallery)。点封面打开作品或视频，点作品名看解析。文中的试做提示词由本站编写，作者公开的原提示词另附链接。

选题参考 [Flowith 的 Astra 作品集](https://github.com/flowith-ai/awesome-gpt-6.3-astra)。模型分工和成绩依据作者说明、项目文档或评测规则，本站未独立复跑。日期为原帖或项目的发布日期（UTC）。

<!-- astra:gallery -->
<!-- Generated from data/specials/gpt-6.3-astra.json by scripts/sync_carriers.py -->

<a name="hushang-wangui"></a>

## 湖上晚归 · 沿着林逋的诗泛舟

[![湖上晚归 · 沿着林逋的诗泛舟](https://raw.githubusercontent.com/jaccen/hushang-wangui/d75a4a0c04e187b32c2a1ed8d1c720cc2563da31/docs/preview.jpg)](https://github.com/jaccen/hushang-wangui)

[贾伯斯 · @jaccen](https://github.com/jaccen/hushang-wangui) · 2026-12-13 · [下载离线版 ZIP](https://github.com/jaccen/hushang-wangui/archive/refs/heads/main.zip) · [水面着色器](https://github.com/jaccen/hushang-wangui/blob/d75a4a0c04e187b32c2a1ed8d1c720cc2563da31/src/world.js#L109-L127) · [点水与惊鸟](https://github.com/jaccen/hushang-wangui/blob/d75a4a0c04e187b32c2a1ed8d1c720cc2563da31/src/world.js#L615-L622) · [性能实测](https://github.com/jaccen/hushang-wangui/blob/main/docs/performance.md) · [原图未修改 · 自有美术 CC BY 4.0](https://github.com/jaccen/hushang-wangui/blob/main/CREDITS.md)

林逋的四联诗化成了四处停靠点。枕舟时轻叩船舷，到秋桥摇落树叶，穿过红蕖惊起翠鸟，最后沿栈桥走到茅庐前，听见远处的鸡犬声。

远山和岸林用分层图像铺开，石桥、荷花和翠鸟则用 Three.js 实时绘制。镜像相机先画出倒影，水面着色器再按深度调整波纹对倒影的影响。荷茎贴近水面的地方偏移很小，远处天空的倒影却会随波晃动。

作者推荐收录。公开仓库记录了实现与测试，未列明 GPT-6.3 Astra 的具体分工。运行时使用内嵌素材，可离线体验。

**动手验证**　解压后用开启图形加速的 Chrome 或 Edge 打开根目录的 index.html，点击「泛舟入境」并跳到「红蕖」。等翠鸟飞过几秒，再点荷茎旁的水面。观察翠鸟是否再次起飞，比较荷茎根部和远处天空的倒影如何变化。

<a name="gallery"></a>

## 案例画廊 (9)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131334357331972096/vid/avc1/2560x1072/mf2bXjkInB9FdycM.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131334357331972096/img/yQlHhgNUkP7xpqKK.jpg" width="260" alt="墨落成山"></a><br>
<strong><a href="#openshanshui">墨落成山</a></strong> <a href="https://video.twimg.com/amplify_video/2131334357331972096/vid/avc1/2560x1072/mf2bXjkInB9FdycM.mp4">▶</a><br>
<sub>镜头穿入水墨群山，观众也能接管相机，飞到画面之外。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131296453607690240/vid/avc1/3840x1800/kr6atGJPJoUCX6xQ.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131296453607690240/img/5d1q9G9L0mdOLcHX.jpg" width="260" alt="巴黎地铁"></a><br>
<strong><a href="#paris-metro">巴黎地铁</a></strong> <a href="https://video.twimg.com/amplify_video/2131296453607690240/vid/avc1/3840x1800/kr6atGJPJoUCX6xQ.mp4">▶</a><br>
<sub>在同一条地铁线上，既能乘车看站台，也能切换到驾驶室开列车。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/1280x720/bM-X78jdlu1xZMiz.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131471142825144320/img/evMx2tttBChvf_z0.jpg" width="260" alt="Mossmere"></a><br>
<strong><a href="#mossmere">Mossmere</a></strong> <a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/1280x720/bM-X78jdlu1xZMiz.mp4">▶</a><br>
<sub>一座会自行演变的小镇，居民有各自的关系和任务。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131518199103451136/vid/avc1/1920x1080/LFS2mJauH4Aa9KXk.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131518199103451136/img/KhHOlQ2kkEcanWNc.jpg" width="260" alt="Aetheria 交互壁纸"></a><br>
<strong><a href="#aetheria">Aetheria 交互壁纸</a></strong> <a href="https://video.twimg.com/amplify_video/2131518199103451136/vid/avc1/1920x1080/LFS2mJauH4Aa9KXk.mp4">▶</a><br>
<sub>指针带动鸟群转向，点击水面会荡起波纹，点击月亮能触发月食。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131530638335295488/vid/avc1/1920x1080/11wgKwyiU51QbgQh.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131530638335295488/img/RTsHmj_Kk6rrZ8Mz.jpg" width="260" alt="像素跑车"></a><br>
<strong><a href="#sprite-stacking">像素跑车</a></strong> <a href="https://video.twimg.com/amplify_video/2131530638335295488/vid/avc1/1920x1080/11wgKwyiU51QbgQh.mp4">▶</a><br>
<sub>一辆由平面像素切片叠出的跑车，转动时能看到车身厚度。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131525020782383104/vid/avc1/1080x1080/i4s43TusclmN49GX.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131525020782383104/img/49AoCiwzfHLonWMw.jpg" width="260" alt="推箱子评测"></a><br>
<strong><a href="#sokoban">推箱子评测</a></strong> <a href="https://video.twimg.com/amplify_video/2131525020782383104/vid/avc1/1080x1080/i4s43TusclmN49GX.mp4">▶</a><br>
<sub>Astra 在只允许按键操作的组别中通过 66 关，评测页记录用时 2 小时 49 分 49 秒。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131505367381114880/vid/avc1/1080x1350/2yf-HRI5RXzduqLv.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131505367381114880/img/BKY3EQBpCwQb4mnB.jpg" width="260" alt="Rose Window"></a><br>
<strong><a href="#rose-window">Rose Window</a></strong> <a href="https://video.twimg.com/amplify_video/2131505367381114880/vid/avc1/1080x1350/2yf-HRI5RXzduqLv.mp4">▶</a><br>
<sub>教堂地面上，微缩城镇随着彩窗投下的光斑逐街显现。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131536406421889024/vid/avc1/1080x1350/f7X2j1Ev3CZVyOpA.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131536406421889024/img/mlWfr-DduAQp4VCH.jpg" width="260" alt="Lanternfall"></a><br>
<strong><a href="#lanternfall">Lanternfall</a></strong> <a href="https://video.twimg.com/amplify_video/2131536406421889024/vid/avc1/1080x1350/f7X2j1Ev3CZVyOpA.mp4">▶</a><br>
<sub>多个智能体合做一段 48 秒的太空追逐，镜头从行星环穿过风暴，再返回轨道。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131553389553074176/vid/avc1/1080x1350/SJJHT1BS8so3A-m4.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131553389553074176/img/5kBuxe-2-JQazlx2.jpg" width="260" alt="两个词之间响了几声？"></a><br>
<strong><a href="#audio">两个词之间响了几声？</a></strong> <a href="https://video.twimg.com/amplify_video/2131553389553074176/vid/avc1/1080x1350/SJJHT1BS8so3A-m4.mp4">▶</a><br>
<sub>说出两个词，在中间插入几声响动，让模型只数这个区间内的声音。</sub>
</td>
</tr>
</table>

<a name="openshanshui"></a>

## 墨落成山

[@DerekNee](https://x.com/DerekNee/status/2131346725185175783) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131334357331972096/vid/avc1/2560x1072/mf2bXjkInB9FdycM.mp4) · [自由飞行](https://flowith-ai.github.io/OpenShanshui/examples/web/) · [场景与合成代码](https://github.com/flowith-ai/OpenShanshui) · [场景数据](https://github.com/flowith-ai/OpenShanshui/tree/main/layout)

镜头穿入水墨群山，观众也能接管相机，飞到画面之外。

团队在 Blender 中搭建场景并渲染短片，再把 570 座山峰的位置、尺寸、出场时机和相机轨迹导出为 JSON。网页版用 Three.js 读取这些数据，观众就能沿原路线观看或自行探索。作者称 Astra 与 Claude Code 参与了制作，山体画稿来自 Nano Banana 3。

**动手验证**　按 F 接管相机，绕到山侧，再按 1–4 切换画风。观察哪些层次来自视差，哪些细节只画在贴图上。

**试做提示词（本站编写）**

> 用我提供的三张透明山峰图搭一个小场景。把每座山的位置、缩放和相机路径存入 JSON。网页提供自动漫游和自由飞行两种模式，切换时保持相机位置和朝向。交付能直接打开的网页，并说明怎样替换山峰图。

[↑ 案例画廊](#gallery)

<a name="paris-metro"></a>

## 巴黎地铁

[@Dimillian](https://x.com/Dimillian/status/2131480908460957867) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131296453607690240/vid/avc1/3840x1800/kr6atGJPJoUCX6xQ.mp4) · [地铁模拟器](https://metro-paris-simulator.openai.chatgpt.site/)

在同一条地铁线上，既能乘车看站台，也能切换到驾驶室开列车。

作者称使用了 Astra 的持续模式和实时数据。两种视角提供了一个检查模拟是否自洽的办法。站名、行驶方向与下一站应当指向同一段行程。原帖没有给出数据的刷新延迟。

**动手验证**　选一段相邻两站的路程，记下方向和到站顺序，再从驾驶视角核对。要验证实时性，还需要同一时刻的运营方记录。

[↑ 案例画廊](#gallery)

<a name="mossmere"></a>

## Mossmere

[@emollick](https://x.com/emollick/status/2131471744556802165) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/1280x720/bM-X78jdlu1xZMiz.mp4) · [试玩](https://emollick.github.io/mossmere/) · [当前源码](https://github.com/emollick/mossmere) · [分支回放说明](https://github.com/emollick/mossmere#two-fates-of-willow-house)

一座会自行演变的小镇，居民有各自的关系和任务。

原帖展示早期版本。后来公开的 Willow House 回放把相同随机种子生成的两座小镇并排放置，其中一边在袭击前启用保护。这样可以追踪一个选择如何改变建筑和居民的后续经历。

**动手验证**　打开 Moments → Sagas → Two fates of Willow House，拖动分隔线，找出两边最早出现差异的日期。把房屋受损和居民后续行动分开记录。

[↑ 案例画廊](#gallery)

<a name="aetheria"></a>

## Aetheria 交互壁纸

[@theadnaankhan](https://x.com/theadnaankhan/status/2131524364034056318) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131518199103451136/vid/avc1/1920x1080/LFS2mJauH4Aa9KXk.mp4) · [应用源码与运行要求](https://github.com/adukhan98/aetheria-mac)

指针带动鸟群转向，点击水面会荡起波纹，点击月亮能触发月食。

项目用 Swift 和 Metal 实时绘制，也能按预设动作导出演示片。桌面运行时，窗口遮挡会影响自适应帧率。视频流畅度只反映导出结果。

**动手验证**　在 Apple 芯片、macOS 14 以上的 Mac 上退出自动演示，连续两次点击月亮，检查第二次能否逆转过程。再比较窗口遮挡前后的帧率。

[↑ 案例画廊](#gallery)

<a name="sprite-stacking"></a>

## 像素跑车

[@dwhitedesign](https://x.com/dwhitedesign/status/2131530777359700018) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131530638335295488/vid/avc1/1920x1080/11wgKwyiU51QbgQh.mp4) · [通用切片工具](https://github.com/danielwh2/sprite-stacking) · [切片脚本](https://github.com/danielwh2/sprite-stacking/blob/main/skills/sprite-stacking/scripts/views_to_slices.py)

一辆由平面像素切片叠出的跑车，转动时能看到车身厚度。

原帖链接的是通用工具。它保留俯视、侧视、前视和后视轮廓共同允许的体素，再按高度切片。四个方向都看不到的凹陷，单靠这些轮廓无法确定。

**动手验证**　用同一组四视图分别生成 16 层和 36 层，固定俯角比较车顶台阶与轮拱。增加层数能改善哪些边缘？哪些形状仍需补画？

[↑ 案例画廊](#gallery)

<a name="sokoban"></a>

## 推箱子评测

[@banteg](https://x.com/banteg/status/2131525062448853061) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131525020782383104/vid/avc1/1080x1080/i4s43TusclmN49GX.mp4) · [评测规则与成绩](https://soko.banteg.xyz/) · [逐关回放](https://soko.banteg.xyz/watch/)

Astra 在只允许按键操作的组别中通过 66 关，评测页记录用时 2 小时 49 分 49 秒。

原帖简写为截图和按键。评测规则还列出文本棋盘，允许批量提交按键、撤销和重开。每个模型只计一次成绩，66 关全通仍可能包含大量试错。

**动手验证**　回放倒数第二关，分开统计移动、撤销和重开。作者报告这一关有 321 次撤销。比较模型时应固定工具权限，分开看通关率与操作效率。

[↑ 案例画廊](#gallery)

<a name="rose-window"></a>

## Rose Window

[@RezAIT00](https://x.com/RezAIT00/status/2131505461593792514) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131505367381114880/vid/avc1/1080x1350/2yf-HRI5RXzduqLv.mp4) · [提示词](https://github.com/RezAIT00/agent-demos/blob/main/prompts/rose-window/prompt.md) · [成品与限制](https://github.com/RezAIT00/agent-demos/tree/main/prompts/rose-window) · [玻璃着色笔记](https://github.com/RezAIT00/agent-demos/blob/main/prompts/rose-window/generations/gpt-6.3-astra-codex/light/glass.md)

教堂地面上，微缩城镇随着彩窗投下的光斑逐街显现。

玻璃与接收光线的表面共用一套透光颜色贴图，方便核对窗格和地面的颜色。制作笔记把颜色标为近似值，项目还指出开场光线来自下方的尖拱窗。

**动手验证**　暂停在镜头飞入街道前后，追踪同一片彩光的边界。看建筑是否在光斑扫过时显现，再检查开场投影对应哪扇窗。

[↑ 案例画廊](#gallery)

<a name="lanternfall"></a>

## Lanternfall

[@RezAIT00](https://x.com/RezAIT00/status/2131537596882825381) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131536406421889024/vid/avc1/1080x1350/f7X2j1Ev3CZVyOpA.mp4) · [分工约定](https://github.com/RezAIT00/agent-demos/blob/main/prompts/lanternfall/CONTRACT.md) · [各角色提示词](https://github.com/RezAIT00/agent-demos/blob/main/prompts/lanternfall/prompt.md) · [成片与工程记录](https://github.com/RezAIT00/agent-demos/tree/main/prompts/lanternfall)

多个智能体合做一段 48 秒的太空追逐，镜头从行星环穿过风暴，再返回轨道。

团队先约定模块接口和随机种子，并要求每帧只由时间 t 决定。这样，负责场景与镜头的智能体就能独立检查同一帧。仓库披露首版被弃用，第二版同时改了提示词和分工，无法单独归因于智能体数量。

**动手验证**　固定种子和画质，先直接渲染第 14.433 秒，再从头顺序渲染到同一帧。比较风暴中的相机位置与云层边缘，检查是否依赖前一帧状态。

**试做提示词（本站编写）**

> 做一个 10 秒的海上日出镜头。先约定相机、海面和天空共用的时间单位与随机种子，再分模块实现。所有模块都接收同一时间参数。分别跳转和顺序播放到第 5 秒，保存两张截图并报告差异。

[↑ 案例画廊](#gallery)

<a name="audio"></a>

## 两个词之间响了几声？

[@tianren](https://x.com/tianren/status/2131554486267126240) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131553389553074176/vid/avc1/1080x1350/SJJHT1BS8so3A-m4.mp4) · [官方音频输入指南](https://developers.openai.com/api/docs/guides/audio-understanding/)

说出两个词，在中间插入几声响动，让模型只数这个区间内的声音。

这个任务同时考查声音识别和时间定位。即使转写完全正确，文字也可能遗漏非语音事件。原帖展示了样例，未提供足以估计稳定准确率的重复试验。

**动手验证**　录两段话，词序与拍手总数保持不变。第一段在两个词之间拍两次，第二段把一次拍手移到第二个词之后。打乱顺序，检查答案能否从 2 变成 1。

**试做提示词（本站编写）**

> 听附件原声，只统计说完“开始”到说出“结束”之前的拍手声。先列出两个词的时间边界和每次拍手的时间，再给出区间内的总数。听不清的地方单独标记。

[↑ 案例画廊](#gallery)
