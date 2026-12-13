# GPT-6.3 Astra 专栏

[返回首页](../README_CN.md) · [English](gpt-6.3-astra.md) · [案例数据](../data/specials/gpt-6.3-astra.json) · [在线浏览 Astra Lab](https://jaccen.github.io/Awesome-Agent-Engineering/) · [构建说明](../astra/README.md) · [作品投稿](https://github.com/jaccen/Awesome-Agent-Engineering/issues/new?template=astra.yml) · [待审投稿](https://github.com/jaccen/Awesome-Agent-Engineering/issues?q=is%3Aissue%20is%3Aopen%20in%3Atitle%20Astra)

投稿会公开显示在 GitHub Issues 中。请附上创作者署名、原始链接和 Astra 的具体分工，经 @jaccen 审核通过后收录。

从[《湖上晚归》](#hushang-wangui)开始，或直接看[案例画廊](#gallery)。点封面打开作品或视频，点作品名看解析。文中的试做提示词由本站编写，作者公开的原提示词另附链接。

**12 月 13 日新增 18 例** · [风中的枫树](#living-trees) · [单手操作评审](#thumbsim) · [天文数据处理迁移](#astro-tree-rs) · [音画同步盲测](#sync-click)

选题参考 [Flowith 作品集](https://github.com/flowith-ai/awesome-gpt-6.3-astra)和 [Coolbat 案例索引](https://github.com/coolbat/awesome-gpt-6-3-astra)。模型分工和成绩依据作者说明、项目文档或评测规则，本站未独立复跑。日期为原帖发布或仓库创建日期（UTC）。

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

## 案例画廊 (57)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131543827337150464/vid/avc1/1920x1080/_o1t3ZjQX7x80kZI.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131543827337150464/img/8vqQ1jGBarC4bj8A.jpg" width="260" alt="Living Trees · 风中的枫树"></a><br>
<strong><a href="#living-trees">Living Trees · 风中的枫树</a></strong> <a href="https://video.twimg.com/amplify_video/2131543827337150464/vid/avc1/1920x1080/_o1t3ZjQX7x80kZI.mp4">▶</a><br>
<sub>两棵结构相同的枫树迎着不同强度的风，隐藏树叶就能看到枝干的弯曲应力。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131646226911358976/vid/avc1/1280x720/G--PTy_0rlufGqp4.mp4?tag=14"><img src="https://pbs.twimg.com/amplify_video_thumb/2131646226911358976/img/nZPCAn9DetDyRsSo.jpg" width="260" alt="九龙城寨 · 雨夜"></a><br>
<strong><a href="#kowloon-rain">九龙城寨 · 雨夜</a></strong> <a href="https://video.twimg.com/amplify_video/2131646226911358976/vid/avc1/1280x720/G--PTy_0rlufGqp4.mp4?tag=14">▶</a><br>
<sub>从掠过屋顶的镜头切到步行视角，沿着霓虹招牌和雨巷进入天井。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131749430747713536/vid/avc1/1920x1080/UPr_TG5rwpayjkn3.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131749430747713536/img/tXPMme5OAL4Sp5AJ.jpg" width="260" alt="方壶胜境 · 从古画到园林漫游"></a><br>
<strong><a href="#fanghu">方壶胜境 · 从古画到园林漫游</a></strong> <a href="https://video.twimg.com/amplify_video/2131749430747713536/vid/avc1/1920x1080/UPr_TG5rwpayjkn3.mp4">▶</a><br>
<sub>镜头沿水面进入圆明园，依次掠过石阶、亭台与琉璃屋顶。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://jaydev-27.github.io/india-follow-the-sun/film.mp4"><img src="https://raw.githubusercontent.com/JayDev-27/india-follow-the-sun/main/assets/hero.jpg" width="260" alt="Follow the Sun · 指尖旅行"></a><br>
<strong><a href="#follow-the-sun">Follow the Sun · 指尖旅行</a></strong> <a href="https://jaydev-27.github.io/india-follow-the-sun/film.mp4">▶</a><br>
<sub>在印度六地的插画间滑动，点击画面，花瓣就沿水波向外展开。</sub>
</td>
<td width="33%" valign="top">
<a href="https://github.com/StarKnightt/storm-run"><img src="https://raw.githubusercontent.com/StarKnightt/storm-run/master/checks/round-4/hero.jpg" width="260" alt="Storm Run · 风暴夜航"></a><br>
<strong><a href="#storm-run">Storm Run · 风暴夜航</a></strong> <a href="https://github.com/StarKnightt/storm-run">↗</a><br>
<sub>驾驶木船穿过夜间风浪，在驾驶舱与船后跟随视角之间切换，寻找灯塔和港口。</sub>
</td>
<td width="33%" valign="top">
<a href="https://github.com/cyanheads/pelagia"><img src="https://raw.githubusercontent.com/cyanheads/pelagia/main/preview.png" width="260" alt="Pelagia · 水母乐器"></a><br>
<strong><a href="#pelagia">Pelagia · 水母乐器</a></strong> <a href="https://github.com/cyanheads/pelagia">↗</a><br>
<sub>让发光的水母在海中游动，拖动和长按会改变音高、声像与和弦。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131682848595660800/vid/avc1/960x720/cA3o4i52h4mbtdO_.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131682848595660800/img/A0WulM6KN192sCst.jpg" width="260" alt="astro-tree-rs · 天文数据处理迁移"></a><br>
<strong><a href="#astro-tree-rs">astro-tree-rs · 天文数据处理迁移</a></strong> <a href="https://video.twimg.com/amplify_video/2131682848595660800/vid/avc1/960x720/cA3o4i52h4mbtdO_.mp4">▶</a><br>
<sub>将天文观测中的气体团块组织成层次树，对比 Rust 与 Python 实现的输出和耗时。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131728230638059521/vid/avc1/1564x1080/_gqzVRTRwgyIiQvr.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131728230638059521/img/RbQgBsgRXboKgUzV.jpg" width="260" alt="Thumbsim · 拇指挡住了什么？"></a><br>
<strong><a href="#thumbsim">Thumbsim · 拇指挡住了什么？</a></strong> <a href="https://video.twimg.com/amplify_video/2131728230638059521/vid/avc1/1564x1080/_gqzVRTRwgyIiQvr.mp4">▶</a><br>
<sub>从使用者视角回放单手操作，检查拇指能否够到按钮，以及触碰时是否挡住反馈。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131607945502740480/vid/avc1/1920x1080/HfzoaIv76jI-qIqs.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131607945502740480/img/AmPeuiCLbnritdE0.jpg" width="260" alt="Aether · 两百万粒子的编舞"></a><br>
<strong><a href="#aether-metal">Aether · 两百万粒子的编舞</a></strong> <a href="https://video.twimg.com/amplify_video/2131607945502740480/vid/avc1/1920x1080/HfzoaIv76jI-qIqs.mp4">▶</a><br>
<sub>拖动打散粒子，松开后粒子重新汇入原来的运动轨迹。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131684906703192064/vid/avc1/1920x1080/mXSbC29vB_VSMQfN.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131684906703192064/img/RcM5mh0DUWyeaduO.jpg" width="260" alt="一朵云的诞生"></a><br>
<strong><a href="#birth-of-a-cloud">一朵云的诞生</a></strong> <a href="https://video.twimg.com/amplify_video/2131684906703192064/vid/avc1/1920x1080/mXSbC29vB_VSMQfN.mp4">▶</a><br>
<sub>一分钟的儿童科普动画从云的形态讲到一滴雨落在叶尖。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131700524433178624/vid/avc1/1280x960/oXCJiDAkuEqmyr42.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131700524433178624/img/A1Uu8XDuUgqxb3FE.jpg" width="260" alt="鸢尾花 · 从标本到散点图"></a><br>
<strong><a href="#iris-film">鸢尾花 · 从标本到散点图</a></strong> <a href="https://video.twimg.com/amplify_video/2131700524433178624/vid/avc1/1280x960/oXCJiDAkuEqmyr42.mp4">▶</a><br>
<sub>在 24 秒内，拆开的花朵、游标卡尺和散点图把一朵花变成可比较的测量值。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131745009124978689/vid/avc1/1280x720/RtUEq5M8yZL8jfXi.mp4?tag=14"><img src="https://pbs.twimg.com/amplify_video_thumb/2131745009124978689/img/-M8FQbY4fDGvM81Z.jpg" width="260" alt="只听声音还原乒乓球回合"></a><br>
<strong><a href="#audio-table-tennis">只听声音还原乒乓球回合</a></strong> <a href="https://video.twimg.com/amplify_video/2131745009124978689/vid/avc1/1280x720/RtUEq5M8yZL8jfXi.mp4?tag=14">▶</a><br>
<sub>把只听比赛录音生成的动画与原始录像并排播放，逐次对照击球。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131742072390508544/vid/avc1/1920x1080/ZPJBwCF1iaQlByo8.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131742072390508544/img/Yinmv97ivZCyMkli.jpg" width="260" alt="Neural Atlas · 为三维知识地图拍导览"></a><br>
<strong><a href="#neural-atlas-demo">Neural Atlas · 为三维知识地图拍导览</a></strong> <a href="https://video.twimg.com/amplify_video/2131742072390508544/vid/avc1/1920x1080/ZPJBwCF1iaQlByo8.mp4">▶</a><br>
<sub>把可交互的机器学习知识地图剪成一段有观看顺序的导览视频。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131723090543431680/vid/avc1/1440x720/U7m_sSAiEx3dgEj3.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131723090543431680/img/8X4V7shwqa6WGk2Z.jpg" width="260" alt="日内瓦湖 · 像素地图作品集"></a><br>
<strong><a href="#leman-map">日内瓦湖 · 像素地图作品集</a></strong> <a href="https://video.twimg.com/amplify_video/2131723090543431680/vid/avc1/1440x720/U7m_sSAiEx3dgEj3.mp4">▶</a><br>
<sub>个人主页的页眉是一张可以点选地点的像素湖区地图。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131632099627286528/vid/avc1/1920x1080/SW4gWoywT8kc1OLf.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131632099627286528/img/TXFTtnVcLcFjyIu8.jpg" width="260" alt="机电竞赛模拟器 · 供料与输送"></a><br>
<strong><a href="#feed-transfer">机电竞赛模拟器 · 供料与输送</a></strong> <a href="https://video.twimg.com/amplify_video/2131632099627286528/vid/avc1/1920x1080/SW4gWoywT8kc1OLf.mp4">▶</a><br>
<sub>在浏览器里模拟供料工位，观察推料、回缩和传送带输送的次序。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131728520376209408/vid/avc1/1080x1920/cat6Tshp1qTMfRu0.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131728520376209408/img/ht7o_5QPCSjhm0Kg.jpg" width="260" alt="Trace · 视频变点云"></a><br>
<strong><a href="#trace-point-cloud">Trace · 视频变点云</a></strong> <a href="https://video.twimg.com/amplify_video/2131728520376209408/vid/avc1/1080x1920/cat6Tshp1qTMfRu0.mp4">▶</a><br>
<sub>载入视频后可以绕点云旋转、调整纵深，再导出无声片段。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131683282094071808/vid/avc1/1080x1350/CXXx0EaEevr2j3k4.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131683282094071808/img/EMF38rf8Qv7jmT0L.jpg" width="260" alt="哪一声点击和按钮变色同步？"></a><br>
<strong><a href="#sync-click">哪一声点击和按钮变色同步？</a></strong> <a href="https://video.twimg.com/amplify_video/2131683282094071808/vid/avc1/1080x1350/CXXx0EaEevr2j3k4.mp4">▶</a><br>
<sub>三段视频里，点击声分别提前、同步或滞后。作者报告 Astra 判断对了其中两段。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131678279841304577/vid/avc1/864x1080/bleF-2ynFUuqZ1sT.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131678279841304577/img/f3eWlmXWqJaSD7Wd.jpg" width="260" alt="Hyde · 用 WebAssembly 滚一颗球"></a><br>
<strong><a href="#hyde-wasm">Hyde · 用 WebAssembly 滚一颗球</a></strong> <a href="https://video.twimg.com/amplify_video/2131678279841304577/vid/avc1/864x1080/bleF-2ynFUuqZ1sT.mp4">▶</a><br>
<sub>一颗球沿旧金山的陡坡滚动，浏览器同步绘制街道并播放声音。</sub>
</td>
</tr>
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
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131461993253273600/vid/avc1/1920x1080/1-DO9Bta6hp_8Dem.mp4"><img src="https://pbs.twimg.com/media/HZSqUCta8AA8gsE.jpg" width="260" alt="Astra 发布短片"></a><br>
<strong><a href="#astra-film">Astra 发布短片</a></strong> <a href="https://video.twimg.com/amplify_video/2131461993253273600/vid/avc1/1920x1080/1-DO9Bta6hp_8Dem.mp4">▶</a><br>
<sub>跑车驶过夜色，镜头落到模型名称，成片把产品介绍做成了动态演示。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/2160x1080/LLbJheHKu5Jqv2dP.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131468514510901248/img/SsBqMYfjz5F1Xj1O.jpg" width="260" alt="进球回放与战术解说"></a><br>
<strong><a href="#goal-review">进球回放与战术解说</a></strong> <a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/2160x1080/LLbJheHKu5Jqv2dP.mp4">▶</a><br>
<sub>同一段进球录像叠上球员高亮、方向箭头和配音，逐步拆开防守失位的过程。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/3840x2160/vb9_BpydymmBVX1I.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131468268355637248/img/okEkGGGRp1eaJiaX.jpg" width="260" alt="苏特罗浴场 · 历史建筑重建"></a><br>
<strong><a href="#sutro-baths">苏特罗浴场 · 历史建筑重建</a></strong> <a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/3840x2160/vb9_BpydymmBVX1I.mp4">▶</a><br>
<sub>海浪拍到长廊下方，镜头沿着旧金山苏特罗浴场的外墙移动。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/3022x1586/ECSwMM4SeIe6iOCj.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM.jpg" width="260" alt="Aftershock · 城市拆除模拟"></a><br>
<strong><a href="#aftershock">Aftershock · 城市拆除模拟</a></strong> <a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/3022x1586/ECSwMM4SeIe6iOCj.mp4">▶</a><br>
<sub>街区里的楼体在撞击后破碎，碎块落向道路和停放的汽车。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/1920x1080/_X_8zK0qo-8kqpOy.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131472570616872960/img/RR8bFsgGu0tM-SBu.jpg" width="260" alt="Slopwater · 深海探索"></a><br>
<strong><a href="#slopwater">Slopwater · 深海探索</a></strong> <a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/1920x1080/_X_8zK0qo-8kqpOy.mp4">▶</a><br>
<sub>发光的水母悬在海床上方，玩家可以直接在浏览器里探索水下世界。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/1920x1080/mnrflVR_DNvLtxnz.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131466621113769984/img/q5mB70q-CNTTHPx4.jpg" width="260" alt="LINEA GT · 多赛道竞速"></a><br>
<strong><a href="#linea-gt">LINEA GT · 多赛道竞速</a></strong> <a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/1920x1080/mnrflVR_DNvLtxnz.mp4">▶</a><br>
<sub>演示从车身特写切到不同赛道，还展示了驾驶舱视角。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/3840x1608/dYgVMHcPYODKeDGC.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131286426536792064/img/DxmP4aAt6yYkazbw.jpg" width="260" alt="伦敦水晶宫 · 玻璃穹顶重现"></a><br>
<strong><a href="#crystal-palace">伦敦水晶宫 · 玻璃穹顶重现</a></strong> <a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/3840x1608/dYgVMHcPYODKeDGC.mp4">▶</a><br>
<sub>喷泉后方，拱形玻璃立面和两侧长廊在运动镜头里逐渐展开。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/1280x720/tWWuEd9G7dle1fpm.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131492364266934272/img/-S3Tl_9X2rtIkWKh.jpg" width="260" alt="64 KiB 的 ARM 汇编动画"></a><br>
<strong><a href="#arm-demo">64 KiB 的 ARM 汇编动画</a></strong> <a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/1280x720/tWWuEd9G7dle1fpm.mp4">▶</a><br>
<sub>黑色等高线起伏成山，红日从层叠的山脊后露出。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/1920x1080/hXHN6crTBfiZrBbw.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131513622597890048/img/wU_D1kxWik3LcG82.jpg" width="260" alt="Little Wing · 跟着现场学吉他"></a><br>
<strong><a href="#little-wing">Little Wing · 跟着现场学吉他</a></strong> <a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/1920x1080/hXHN6crTBfiZrBbw.mp4">▶</a><br>
<sub>演奏画面旁的指法提示随乐句推进，读者能把听到的音和手上的动作对起来。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131481831237136384/vid/avc1/960x960/kPgCLFWCQJ3_siRN.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131481831237136384/img/wD2KzpLRA8iZR2E3.jpg" width="260" alt="手机录音里的声音分离"></a><br>
<strong><a href="#phone-audio">手机录音里的声音分离</a></strong> <a href="https://video.twimg.com/amplify_video/2131481831237136384/vid/avc1/960x960/kPgCLFWCQJ3_siRN.mp4">▶</a><br>
<sub>短片展示了从嘈杂的手机录音中突出目标声的前后差别。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/1920x1080/X2jIO9WWFS9pwAxa.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131534807645696000/img/OBXStcrNXHPA3BnB.jpg" width="260" alt="清明上河图 · 汴河行舟"></a><br>
<strong><a href="#qingming">清明上河图 · 汴河行舟</a></strong> <a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/1920x1080/X2jIO9WWFS9pwAxa.mp4">▶</a><br>
<sub>从低矮的船篷望向河岸，桥梁、船只和行人把长卷变成有纵深的街景。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131478192741580800/vid/avc1/1920x1080/_TLF3cjm6c29-n6y.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131478192741580800/img/Mwg6cgDStkYfLM1f.jpg" width="260" alt="猫推水杯 · 接触时序测试"></a><br>
<strong><a href="#cat-glass">猫推水杯 · 接触时序测试</a></strong> <a href="https://video.twimg.com/amplify_video/2131478192741580800/vid/avc1/1920x1080/_TLF3cjm6c29-n6y.mp4">▶</a><br>
<sub>一只猫把桌上的水杯推向边缘，动作涉及爪子接触、杯子倾倒和水的运动。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131507245624279040/vid/avc1/1312x1024/iAOp2QVM5XQnpPCt.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507245624279040/img/6ylH_g_o0JFZv-yo.jpg" width="260" alt="相扑比赛的逐段解说"></a><br>
<strong><a href="#sumo">相扑比赛的逐段解说</a></strong> <a href="https://video.twimg.com/amplify_video/2131507245624279040/vid/avc1/1312x1024/iAOp2QVM5XQnpPCt.mp4">▶</a><br>
<sub>比赛回放配上讲解，画面旁还有选手相对位置的示意图。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131508721465663488/vid/avc1/1920x1080/yqDuO436H0L32vGv.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508721465663488/img/hm9Z33VnQKuHIhrU.jpg" width="260" alt="海洋生态漫游"></a><br>
<strong><a href="#ocean-world">海洋生态漫游</a></strong> <a href="https://video.twimg.com/amplify_video/2131508721465663488/vid/avc1/1920x1080/yqDuO436H0L32vGv.mp4">▶</a><br>
<sub>成群的鱼在不同深度游动，观察者能跟随水下生物移动。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131503077383618560/vid/avc1/2880x2160/X1OJInTzLgWlNK68.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131503077383618560/img/VHGLkpFYOkhFuCM8.jpg" width="260" alt="手机欢迎页 · 同提示对照"></a><br>
<strong><a href="#glass-ui">手机欢迎页 · 同提示对照</a></strong> <a href="https://video.twimg.com/amplify_video/2131503077383618560/vid/avc1/2880x2160/X1OJInTzLgWlNK68.mp4">▶</a><br>
<sub>两版手机欢迎页并排播放，可以同时看标题入场、背景和按钮变化。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131494607926202368/vid/avc1/1920x1080/H2nY4nKvcMeq1ylg.mp4"><img src="https://pbs.twimg.com/media/HZSZUR3WoAALTJA.jpg" width="260" alt="跟着旋律剪一支 MV"></a><br>
<strong><a href="#melody-cut">跟着旋律剪一支 MV</a></strong> <a href="https://video.twimg.com/amplify_video/2131494607926202368/vid/avc1/1920x1080/H2nY4nKvcMeq1ylg.mp4">▶</a><br>
<sub>钢琴和弦乐画面随乐句交替，听觉重音与换镜点可以逐一对照。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131294591739363328/vid/avc1/2880x1440/kQoR97JgU-D_2RMj.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131294591739363328/img/N1OtIxM1vVfEm5Wk.jpg" width="260" alt="Strata · 从夸克到星球"></a><br>
<strong><a href="#strata">Strata · 从夸克到星球</a></strong> <a href="https://video.twimg.com/amplify_video/2131294591739363328/vid/avc1/2880x1440/kQoR97JgU-D_2RMj.mp4">▶</a><br>
<sub>镜头从微观粒子一路拉远，逐渐显出行星与恒星。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131500757589401600/vid/avc1/1080x1350/jWvMrBBkDOw6ZiE_.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131500757589401600/img/FiBRBCSL06f4z3Na.jpg" width="260" alt="从汽水包装到品牌商店"></a><br>
<strong><a href="#soda-brand">从汽水包装到品牌商店</a></strong> <a href="https://video.twimg.com/amplify_video/2131500757589401600/vid/avc1/1080x1350/jWvMrBBkDOw6ZiE_.mp4">▶</a><br>
<sub>一个虚构的汽水品牌从包装草图延伸到网店和多语言广告。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131475448202772480/vid/avc1/3840x2160/coyk3h3gkJ52qxC0.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131475448202772480/img/AemPn5iWAM6JYrfe.jpg" width="260" alt="原创钢琴曲与落键谱"></a><br>
<strong><a href="#piano-roll">原创钢琴曲与落键谱</a></strong> <a href="https://video.twimg.com/amplify_video/2131475448202772480/vid/avc1/3840x2160/coyk3h3gkJ52qxC0.mp4">▶</a><br>
<sub>音符从屏幕上方落向键盘，两手的节奏层次清晰可见。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/3014x1714/1NpaA7G2yeU83O9x.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131482538837188608/img/2H28R9URomBsgi-8.jpg" width="260" alt="C++ 动画风格库"></a><br>
<strong><a href="#cpp-styles">C++ 动画风格库</a></strong> <a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/3014x1714/1NpaA7G2yeU83O9x.mp4">▶</a><br>
<sub>可旋转的索引把动画样片排到球面上，还可以从仓库查看对应实现。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2129490707928719360/vid/avc1/1280x1568/7aN4kG1G_cBYJHAh.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2129490707928719360/img/f3BdkSCbEirhxcoU.jpg" width="260" alt="空间站拆解 · 双模型对照"></a><br>
<strong><a href="#station-comparison">空间站拆解 · 双模型对照</a></strong> <a href="https://video.twimg.com/amplify_video/2129490707928719360/vid/avc1/1280x1568/7aN4kG1G_cBYJHAh.mp4">▶</a><br>
<sub>同一段提示生成了两套可旋转的空间站，视频上下排列展示局部结构。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131488740619276288/vid/avc1/1280x720/aKZ-l-WmpTFkfUds.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131488740619276288/img/w9GWVy3hT5FGOLYW.jpg" width="260" alt="Mosslight · 森林视差漫游"></a><br>
<strong><a href="#mosslight">Mosslight · 森林视差漫游</a></strong> <a href="https://video.twimg.com/amplify_video/2131488740619276288/vid/avc1/1280x720/aKZ-l-WmpTFkfUds.mp4">▶</a><br>
<sub>沿页面向下滚动，前景叶片掠过溪流，视线逐渐深入密林。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131475624170590208/vid/avc1/1920x1080/Itw-MKMo4OtzQryi.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131475624170590208/img/zIbB2gCy--W7H8qS.jpg" width="260" alt="Stillwater · 口袋水族馆"></a><br>
<strong><a href="#stillwater">Stillwater · 口袋水族馆</a></strong> <a href="https://video.twimg.com/amplify_video/2131475624170590208/vid/avc1/1920x1080/Itw-MKMo4OtzQryi.mp4">▶</a><br>
<sub>可以设计鱼缸、照看鱼群，并在独立的育幼区繁育小鱼。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131469996400279552/vid/avc1/1872x1360/7N2gP2lIzxBeDXCX.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131469996400279552/img/GtWlCJC6Zl5DerNl.jpg" width="260" alt="单机位网球轨迹重建"></a><br>
<strong><a href="#tennis">单机位网球轨迹重建</a></strong> <a href="https://video.twimg.com/amplify_video/2131469996400279552/vid/avc1/1872x1360/7N2gP2lIzxBeDXCX.mp4">▶</a><br>
<sub>比赛录像旁同步显示三维球场和估算的回球路径。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/ext_tw_video/2131547879193837568/pu/vid/avc1/1280x720/k3MboWHZNuwR-G64.mp4?tag=12"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131547879193837568/pu/img/l0kTEMnol1SjYRj5.jpg" width="260" alt="Astra Boy · 云端赛道"></a><br>
<strong><a href="#sky-circuit">Astra Boy · 云端赛道</a></strong> <a href="https://video.twimg.com/ext_tw_video/2131547879193837568/pu/vid/avc1/1280x720/k3MboWHZNuwR-G64.mp4?tag=12">▶</a><br>
<sub>角色在悬浮跑道间穿行，能从背后看到动作和赛道转向。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131523162789806080/vid/avc1/1920x1080/RQI2FIPkcX84vS_F.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131523162789806080/img/ObDseBuHtdUXarFm.jpg" width="260" alt="Playground · 八种网页实验"></a><br>
<strong><a href="#playground">Playground · 八种网页实验</a></strong> <a href="https://video.twimg.com/amplify_video/2131523162789806080/vid/avc1/1920x1080/RQI2FIPkcX84vS_F.mp4">▶</a><br>
<sub>同一个入口能打开粒子艺术、动态字体、音乐可视化和小游戏等八个页面。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131543343398264832/vid/avc1/1920x1080/ALiPBSvzyIVh37zr.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131543343398264832/img/kaBzmhnSL3NP4QOp.jpg" width="260" alt="Joka · 从文字到海报的宣传片"></a><br>
<strong><a href="#joka">Joka · 从文字到海报的宣传片</a></strong> <a href="https://video.twimg.com/amplify_video/2131543343398264832/vid/avc1/1920x1080/ALiPBSvzyIVh37zr.mp4">▶</a><br>
<sub>一支短片演示文字如何变成排版完成的分享海报。</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131523161292480512/vid/avc1/1714x1080/S8WxrCceYyO_MHm5.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131523161292480512/img/3iBy5b2-IouHffCA.jpg" width="260" alt="Typed.page · 浏览器打字机"></a><br>
<strong><a href="#typed-page">Typed.page · 浏览器打字机</a></strong> <a href="https://video.twimg.com/amplify_video/2131523161292480512/vid/avc1/1714x1080/S8WxrCceYyO_MHm5.mp4">▶</a><br>
<sub>纸张、桌灯和机械按键围成写作桌面，可以切换打字机和节日场景。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131533761971953666/vid/avc1/1280x720/Cmp_O_1l4tzAnFac.mp4?tag=14"><img src="https://pbs.twimg.com/amplify_video_thumb/2131533761971953666/img/NlnVTrWyPGFw5-2r.jpg" width="260" alt="康威会堂 · 虚拟建筑导览"></a><br>
<strong><a href="#conway-hall">康威会堂 · 虚拟建筑导览</a></strong> <a href="https://video.twimg.com/amplify_video/2131533761971953666/vid/avc1/1280x720/Cmp_O_1l4tzAnFac.mp4?tag=14">▶</a><br>
<sub>伦敦会堂的房间可以按导览点跳转，也可以自行步行探索。</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131517370250514432/vid/avc1/1920x1080/j3fzSy83xB5RQSLU.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131517370250514432/img/0T-SdetPOpILKnuD.jpg" width="260" alt="Starfall Vale · 风车山谷"></a><br>
<strong><a href="#starfall-vale">Starfall Vale · 风车山谷</a></strong> <a href="https://video.twimg.com/amplify_video/2131517370250514432/vid/avc1/1920x1080/j3fzSy83xB5RQSLU.mp4">▶</a><br>
<sub>风车、草坡和发光的传送门构成一个可进入的立体小世界。</sub>
</td>
</tr>
</table>

<a name="living-trees"></a>

## Living Trees · 风中的枫树

[@OdinLovis](https://x.com/OdinLovis/status/2131543913840459934) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131543827337150464/vid/avc1/1920x1080/_o1t3ZjQX7x80kZI.mp4) · [源码与实验](https://github.com/lovisdotio/living-trees) · [模型边界](https://github.com/lovisdotio/living-trees#equations-and-scope)

两棵结构相同的枫树迎着不同强度的风，隐藏树叶就能看到枝干的弯曲应力。

作者用 Astra 制作了 WebGL 模拟。切换到 Stress 视图只隐藏叶片，计算仍保留叶片的重量和风阻。色标在 20 MPa 处饱和，同色的两段枝条可能承受不同应力。

**动手验证**　固定树种和视角，只改风速。切换到 Stress，对照树根曲线上的数值和单位，留意纵轴会自动缩放。

[↑ 案例画廊](#gallery)

<a name="kowloon-rain"></a>

## 九龙城寨 · 雨夜

[@agentyun](https://x.com/agentyun/status/2131647357418889453) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131646226911358976/vid/avc1/1280x720/G--PTy_0rlufGqp4.mp4?tag=14) · [夜游城寨](https://kowloon.dufengyun.xyz) · [源码](https://github.com/duliangkuan/kowloon-walled-city) · [制作记录](https://github.com/duliangkuan/kowloon-walled-city/blob/master/REPORT.md)

从掠过屋顶的镜头切到步行视角，沿着霓虹招牌和雨巷进入天井。

仓库将城寨的楼体、巷道细节和 Web Audio 声场分开生成。影片模式能切换线框，方便检查灯光和雨雾遮住了哪些几何细节。建筑布局属于作者的历史场景重建。

**动手验证**　找一处招牌或电表箱，在线框模式查看它的轮廓，再到步行模式从侧面靠近，观察物体边缘与墙面的遮挡。

[↑ 案例画廊](#gallery)

<a name="fanghu"></a>

## 方壶胜境 · 从古画到园林漫游

[@trentct](https://x.com/trentct/status/2131751250756808803) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131749430747713536/vid/avc1/1920x1080/UPr_TG5rwpayjkn3.mp4)

镜头沿水面进入圆明园，依次掠过石阶、亭台与琉璃屋顶。

作者称以《圆明园四十景图》和档案为参考，让 Astra 在 Blender 中迭代了 18 版。画中可见的空间关系和根据档案推演的家具细节，所依据的材料不同。

**动手验证**　挑一处水岸转角，对照原画标出建筑相对位置。再列出只有运镜后才看见的背面和室内细节，查找它们各自的依据。

[↑ 案例画廊](#gallery)

<a name="follow-the-sun"></a>

## Follow the Sun · 指尖旅行

[@JayDev-27](https://github.com/JayDev-27/india-follow-the-sun) · 2026-12-11 · [视频](https://jaydev-27.github.io/india-follow-the-sun/film.mp4) · [交互游览](https://jaydev-27.github.io/india-follow-the-sun/) · [着色器与交互](https://github.com/JayDev-27/india-follow-the-sun/blob/main/main.js) · [插画来源](https://x.com/imsethidev/status/2127660017847590983)

在印度六地的插画间滑动，点击画面，花瓣就沿水波向外展开。

作者用 Astra 搭建交互，原画来自 @imsethidev。着色器按像素到触点的距离推动波纹，用极坐标排列花瓣。系统开启减少动态效果后，页面改用短暂淡入淡出。

**动手验证**　分别点击中心与边角，观察花瓣是否围绕触点展开。开启减少动态效果后重新载入，检查六个地点能否照常切换。

[↑ 案例画廊](#gallery)

<a name="storm-run"></a>

## Storm Run · 风暴夜航

[@StarKnightt](https://github.com/StarKnightt/storm-run) · 2026-12-12 · [驾驶体验](https://starknightt.github.io/storm-run/) · [任务原文](https://github.com/StarKnightt/storm-run/blob/master/PROMPT.md) · [迭代记录](https://github.com/StarKnightt/storm-run/blob/master/PROGRESS.md)

驾驶木船穿过夜间风浪，在驾驶舱与船后跟随视角之间切换，寻找灯塔和港口。

项目让船体运动和海面绘制共享长波的相位。船头、船尾和两舷采样到的水位决定起伏与倾斜。源码还记录了逐轮看图找问题的修改过程。演示含闪电。

**动手验证**　按 C 切换视角，观察浪峰到达船头和船尾时的俯仰。按 R 重开，比较相同航向下驾驶舱和外部视角看到的起伏。

[↑ 案例画廊](#gallery)

<a name="pelagia"></a>

## Pelagia · 水母乐器

[@cyanheads](https://github.com/cyanheads/pelagia) · 2026-12-12 · [演奏](https://pelagia.caseyjhand.com/) · [最初版本](https://github.com/cyanheads/pelagia/tree/09aae8c3e8f0f1fd82ea452379028421906f3ea2)

让发光的水母在海中游动，拖动和长按会改变音高、声像与和弦。

作者提供了 Astra 初次生成的版本和当前在线版。操作中，垂直位置控制音高，水平位置改变左右声像，按住再松开会触发一串音符。

**动手验证**　按 M 开声。先沿水平线移动，再竖直移动，对比声像与音高。回到同一点，用不同按压时长比较释放时的音符数量。

[↑ 案例画廊](#gallery)

<a name="astro-tree-rs"></a>

## astro-tree-rs · 天文数据处理迁移

[@yonidavidson](https://x.com/yonidavidson/status/2131683116062257597) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131682848595660800/vid/avc1/960x720/cA3o4i52h4mbtdO_.mp4) · [源码](https://github.com/yonidavidson/astro-tree-rs) · [验证条件](https://github.com/yonidavidson/astro-tree-rs/tree/main/validation) · [原始计时](https://github.com/yonidavidson/astro-tree-rs/blob/main/validation/end_to_end07.jsonl) · [交互星图](https://yonidavidson.github.io/astro-tree-rs/#explore)

将天文观测中的气体团块组织成层次树，对比 Rust 与 Python 实现的输出和耗时。

作者称 Astra 协助移植。按仓库 v0.7 的 HI4PI 日志复算，每种配置各 3 次，端到端耗时中位数为原版 10.744 秒、Rust 串行 0.590 秒、Rust 四工作线程 0.362 秒。项目报告 431 个结构匹配。计时包括文件读写，单个数据立方体的结果不能代表其他观测。

**动手验证**　在日志里按 mode 分组，对 total 和 hdf5 分别取中位数。比较 serial 与 parallel，判断还剩多少时间花在写文件上。

[↑ 案例画廊](#gallery)

<a name="thumbsim"></a>

## Thumbsim · 拇指挡住了什么？

[@heavenOSK](https://x.com/heavenOSK/status/2131736096379912689) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131728230638059521/vid/avc1/1564x1080/_gqzVRTRwgyIiQvr.mp4) · [源码与示例](https://github.com/HeavenOSK/thumbsim) · [录像评审工具](https://github.com/HeavenOSK/thumbsim/tree/main/cli)

从使用者视角回放单手操作，检查拇指能否够到按钮，以及触碰时是否挡住反馈。

作者把模拟操作录像交给 Astra 检查可见性。程序另外估算拇指的触达范围。两种检查可以发现不同的问题，模拟结果仍需真人操作验证。

**动手验证**　在音乐播放器示例切到 First person，看第 3 步拖动时进度是否被遮挡。第 5 步开启 Reach，换手或改变握持高度，比较关闭按钮的触达情况。

[↑ 案例画廊](#gallery)

<a name="aether-metal"></a>

## Aether · 两百万粒子的编舞

[@ivanfioravanti](https://x.com/ivanfioravanti/status/2131621317094875325) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131607945502740480/vid/avc1/1920x1080/HfzoaIv76jI-qIqs.mp4) · [工程源码](https://github.com/ivanfioravanti/aether) · [复建提示词](https://github.com/ivanfioravanti/aether/blob/main/PROMPT.md)

拖动打散粒子，松开后粒子重新汇入原来的运动轨迹。

作者称用 Astra 制作了这款 macOS 应用。项目用 Swift 和 Metal 绘制粒子，音乐由 C++ 在构建时合成。原帖的短片是剪辑版，仓库另有完整循环和用于重新制作的提示词。

**动手验证**　在 Apple 芯片 Mac 上运行，按空格暂停编舞，再分别拖动和按住 Shift 拖动，比较排斥与吸引。恢复后观察粒子如何归队。

[↑ 案例画廊](#gallery)

<a name="birth-of-a-cloud"></a>

## 一朵云的诞生

[@xlcchun114zp114](https://x.com/xlcchun114zp114/status/2131687729834647844) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131684906703192064/vid/avc1/1920x1080/mXSbC29vB_VSMQfN.mp4)

一分钟的儿童科普动画从云的形态讲到一滴雨落在叶尖。

作者称 Astra 编写生成和渲染代码，调用本机 Blender 预渲染并制作分镜、配乐和雨声。短片提供了检查讲解节奏的样本，原帖没有给出每一轮修改记录。

**动手验证**　先静音观察五种云形能否凭轮廓区分。再开声音，检查雨滴碰到叶片、叶尖弯曲和雨声出现的先后顺序。

[↑ 案例画廊](#gallery)

<a name="iris-film"></a>

## 鸢尾花 · 从标本到散点图

[@ZhengHaoQVQ](https://x.com/ZhengHaoQVQ/status/2131700578535550997) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131700524433178624/vid/avc1/1280x960/oXCJiDAkuEqmyr42.mp4)

在 24 秒内，拆开的花朵、游标卡尺和散点图把一朵花变成可比较的测量值。

作者称自己先提供结构化分镜，再由 Astra 用 Three.js 展示花的结构，用 Canvas 模拟四色套印，并以代码合成转场声。讲解能否成立，取决于花上的测量位置和图表坐标能否对应。

**动手验证**　暂停在卡尺合拢的位置，记下测量的是长度还是宽度。到散点图再找对应的轴，检查单位与颜色图例是否足够清楚。

[↑ 案例画廊](#gallery)

<a name="audio-table-tennis"></a>

## 只听声音还原乒乓球回合

[@YijiaHE1019](https://x.com/YijiaHE1019/status/2131745854919004254) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131745009124978689/vid/avc1/1280x720/RtUEq5M8yZL8jfXi.mp4?tag=14)

把只听比赛录音生成的动画与原始录像并排播放，逐次对照击球。

作者称只向 Astra 提供音轨，并禁用联网检索。击球声可提示触球时刻，但相似的节奏可以对应不同的落点与步法。左右画面看起来同步，仍要另查空间轨迹。

**动手验证**　选连续五次击球，先记录两侧触球时刻之差，再分别比较落点和选手位置。找出节奏相近但动作方向不同的一拍。

[↑ 案例画廊](#gallery)

<a name="neural-atlas-demo"></a>

## Neural Atlas · 为三维知识地图拍导览

[@HassamAbdulGani](https://x.com/HassamAbdulGani/status/2131742631126310952) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131742072390508544/vid/avc1/1920x1080/ZPJBwCF1iaQlByo8.mp4) · [作者原站](https://neuralatlas.weightlabs.ai/)

把可交互的机器学习知识地图剪成一段有观看顺序的导览视频。

作者明确说明网站由自己制作，交给 Astra 的任务是制作演示视频。读者可以同时打开原站，检查镜头是否把复杂的导航路径讲清楚。

**动手验证**　在视频里选一次从全局到局部的跳转。回到原站，尝试只凭视频里的提示找到相同位置，记录缺失的点击或缩放步骤。

[↑ 案例画廊](#gallery)

<a name="leman-map"></a>

## 日内瓦湖 · 像素地图作品集

[@ceddc](https://x.com/ceddc/status/2131723434392707348) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131723090543431680/vid/avc1/1440x720/U7m_sSAiEx3dgEj3.mp4) · [交互地图](https://ceddc.ch/)

个人主页的页眉是一张可以点选地点的像素湖区地图。

作者把日内瓦湖简化成 16 位游戏风格的 WebGL 地图，并在原帖提示访客点击尼永。地图同时承担装饰与导航，值得检查交互入口是否足够明显。

**动手验证**　先不看提示，找找哪些地点可以点击。再选 Nyon，对比桌面悬停和手机轻触时能看到的反馈。

[↑ 案例画廊](#gallery)

<a name="feed-transfer"></a>

## 机电竞赛模拟器 · 供料与输送

[@lorenics_ceo](https://x.com/lorenics_ceo/status/2131632253126205671) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131632099627286528/vid/avc1/1920x1080/SW4gWoywT8kc1OLf.mp4) · [模拟器](https://mechatronics-sta1.kento-0720.chatgpt.site)

在浏览器里模拟供料工位，观察推料、回缩和传送带输送的次序。

作者用 Astra 制作了技能竞赛模拟器。页面分别检查正常输送、料仓耗尽和输送中途停止。一次顺利送达只能覆盖正常流程。

**动手验证**　在模拟器里分别运行正常供料和最后一颗电芯出仓的情形，比较动作停止的时间与空仓指示灯的变化。

[↑ 案例画廊](#gallery)

<a name="trace-point-cloud"></a>

## Trace · 视频变点云

[@AmirMushich](https://x.com/AmirMushich/status/2131752179845546132) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131728520376209408/vid/avc1/1080x1920/cat6Tshp1qTMfRu0.mp4) · [浏览器工具](https://amirmushich.com/lab/trace/)

载入视频后可以绕点云旋转、调整纵深，再导出无声片段。

作者展示了用 Astra 制作的浏览器工具。网页允许改变扫描深度，因此画面上的远近感可以随参数变化。演示没有提供真实尺度或几何误差的标定。

**动手验证**　选一段前景经过背景的自有视频，固定帧和视角，只改变深度。侧转后检查物体边缘有没有拖长，原来被挡住的区域是否出现空洞。

[↑ 案例画廊](#gallery)

<a name="sync-click"></a>

## 哪一声点击和按钮变色同步？

[@xixi122098](https://x.com/xixi122098/status/2131683856353047017) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131683282094071808/vid/avc1/1080x1350/CXXx0EaEevr2j3k4.mp4) · [先做盲测](https://click-check.fresh-finch-6370.chatgpt.site)

三段视频里，点击声分别提前、同步或滞后。作者报告 Astra 判断对了其中两段。

作者把每段视频交给独立会话，各试一次。工具提供音频和每秒 10 帧的采样画面，错位量为半秒。三次判断不足以估计稳定准确率。

**动手验证**　先打开盲测页，盯住按钮底色完全变橙的瞬间，别把外框当成提示。选完再看答案，用音频波形起点和视频帧核对。

[↑ 案例画廊](#gallery)

<a name="hyde-wasm"></a>

## Hyde · 用 WebAssembly 滚一颗球

[@notf](https://x.com/notf/status/2131681866696835389) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131678279841304577/vid/avc1/864x1080/bleF-2ynFUuqZ1sT.mp4) · [浏览器演示](https://hyde-street-ball-lab.notf0208.chatgpt.site/)

一颗球沿旧金山的陡坡滚动，浏览器同步绘制街道并播放声音。

作者要求 Astra 直接写 WebAssembly 文本。演示页面加载 hyde.wasm，从模块的线性内存读取像素和声音采样，再交给 Canvas 与 Web Audio 输出。页面本身仍有 JavaScript。

**动手验证**　在浏览器开发者工具的网络面板里找到 hyde.wasm，分别记录模块大小和整页传输量。点击画布后再观察声音何时开始。

[↑ 案例画廊](#gallery)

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

<a name="astra-film"></a>

## Astra 发布短片

[@OpenAI](https://x.com/OpenAI/status/2131466959531442389) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131461993253273600/vid/avc1/1920x1080/1-DO9Bta6hp_8Dem.mp4) · [发布说明](https://openai.com/index/introducing-gpt-6-3-astra/)

跑车驶过夜色，镜头落到模型名称，成片把产品介绍做成了动态演示。

OpenAI 称 Astra 参与制作了这支介绍自己的影片。发布帖没有逐镜列出人工调整和素材来源。

**动手验证**　静音重看开场，记录哪些信息由画面传达，哪些要靠旁白补足。

[↑ 案例画廊](#gallery)

<a name="goal-review"></a>

## 进球回放与战术解说

[@TheMoustafa_](https://x.com/TheMoustafa_/status/2131471102853722370) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/2160x1080/LLbJheHKu5Jqv2dP.mp4)

同一段进球录像叠上球员高亮、方向箭头和配音，逐步拆开防守失位的过程。

作者提供了比赛片段，并要求分析每名球员。画面上的距离估算仍受镜头透视影响。

**动手验证**　在传球前暂停，追踪一名防守队员，检查切镜后箭头是否仍指向同一人。

[↑ 案例画廊](#gallery)

<a name="sutro-baths"></a>

## 苏特罗浴场 · 历史建筑重建

[@sharifshameem](https://x.com/sharifshameem/status/2131470229683548483) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/3840x2160/vb9_BpydymmBVX1I.mp4)

海浪拍到长廊下方，镜头沿着旧金山苏特罗浴场的外墙移动。

作者称 Astra 搜集了旧照片和建筑图纸，在 Blender 中重建浴场。镜头中缺少史料的部分仍需考证。

**动手验证**　挑一张相似角度的历史照片，对齐檐口，再比较窗格数量和跨度。

[↑ 案例画廊](#gallery)

<a name="aftershock"></a>

## Aftershock · 城市拆除模拟

[@mattshumer_](https://x.com/mattshumer_/status/2131474253505573013) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/3022x1586/ECSwMM4SeIe6iOCj.mp4) · [试玩](https://www.spawn.co/@mattshumer/aftershock) · [视频讲解](https://www.youtube.com/watch?v=-pgxbOjHsNA)

街区里的楼体在撞击后破碎，碎块落向道路和停放的汽车。

作者称第一轮就得到了游戏，并提供了 Spawn 试玩页。首轮输入与上线版本之间的改动没有单独记录。

**动手验证**　在同一位置重复两次操作，比较墙体断裂线和碎块最终落点。

[↑ 案例画廊](#gallery)

<a name="slopwater"></a>

## Slopwater · 深海探索

[@theo](https://x.com/theo/status/2131472985521607127) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/1920x1080/_X_8zK0qo-8kqpOy.mp4) · [试玩](https://games.tslop.org/slopwater/)

发光的水母悬在海床上方，玩家可以直接在浏览器里探索水下世界。

作者把早先的 Fishslop 试验扩展成可玩的场景。试玩时可以从不同方向观察同一生物。

**动手验证**　选一只水母，绕到背面，再拉开距离，看触须与背景礁石的遮挡关系。

[↑ 案例画廊](#gallery)

<a name="linea-gt"></a>

## LINEA GT · 多赛道竞速

[@skirano](https://x.com/skirano/status/2131468244158726622) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/1920x1080/mnrflVR_DNvLtxnz.mp4)

演示从车身特写切到不同赛道，还展示了驾驶舱视角。

作者称只发出一次提示，随后让持续模式运行了 24 小时。提示次数和实际运行时间需要分开看。

**动手验证**　找一次视角切换，对照路边标记、弯道方向和赛车相对位置。

[↑ 案例画廊](#gallery)

<a name="crystal-palace"></a>

## 伦敦水晶宫 · 玻璃穹顶重现

[@Dimillian](https://x.com/Dimillian/status/2131468152685121921) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/3840x1608/dYgVMHcPYODKeDGC.mp4)

喷泉后方，拱形玻璃立面和两侧长廊在运动镜头里逐渐展开。

作者用 Blender 重现伦敦水晶宫。重复的窗格提供了检查远近景结构是否一致的参照。

**动手验证**　选取中央拱顶两侧的一排窗格，比较远景和近景中立柱的间距。

[↑ 案例画廊](#gallery)

<a name="arm-demo"></a>

## 64 KiB 的 ARM 汇编动画

[@0x00B1](https://x.com/0x00B1/status/2131492760255369600) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/1280x720/tWWuEd9G7dle1fpm.mp4)

黑色等高线起伏成山，红日从层叠的山脊后露出。

作者称演示以 ARM 汇编编写，运行于 M5。帖子中的 64 KiB 指程序体积，单凭录像无法核实。

**动手验证**　逐帧观察前后两排山脊的相对位移，标出能看出视差的位置。

[↑ 案例画廊](#gallery)

<a name="little-wing"></a>

## Little Wing · 跟着现场学吉他

[@gakonst](https://x.com/gakonst/status/2131513729556815971) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/1920x1080/hXHN6crTBfiZrBbw.mp4)

演奏画面旁的指法提示随乐句推进，读者能把听到的音和手上的动作对起来。

作者选择了一段具体的现场演绎。同一首歌的录音室版本可能采用不同的指法和装饰音。

**动手验证**　把一个滑音降到半速，对照按弦位置、实际音高与标注变化的时刻。

[↑ 案例画廊](#gallery)

<a name="phone-audio"></a>

## 手机录音里的声音分离

[@nickbaumann_](https://x.com/nickbaumann_/status/2131481862354723192) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131481831237136384/vid/avc1/960x960/kPgCLFWCQJ3_siRN.mp4)

短片展示了从嘈杂的手机录音中突出目标声的前后差别。

作者把分离和清理归功于 Astra。播放音量不同也会影响清晰度判断。

**动手验证**　把两段的主声调到接近的响度，戴耳机对比尾音和停顿处的底噪。

[↑ 案例画廊](#gallery)

<a name="qingming"></a>

## 清明上河图 · 汴河行舟

[@Khazix0918](https://x.com/Khazix0918/status/2131535183144996911) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/1920x1080/X2jIO9WWFS9pwAxa.mp4)

从低矮的船篷望向河岸，桥梁、船只和行人把长卷变成有纵深的街景。

作者称制作历时约三小时。视频展示了一种空间诠释，建筑尺度和位置仍需对照原画。

**动手验证**　跟踪一条船从桥前驶到桥后，观察遮挡次序和倒影变化。

[↑ 案例画廊](#gallery)

<a name="cat-glass"></a>

## 猫推水杯 · 接触时序测试

[@gabrielchua](https://x.com/gabrielchua/status/2131479019971555620) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131478192741580800/vid/avc1/1920x1080/_TLF3cjm6c29-n6y.mp4)

一只猫把桌上的水杯推向边缘，动作涉及爪子接触、杯子倾倒和水的运动。

作者用这个小场景考察连续动作。单个片段只展示这一次输出的时序。

**动手验证**　按帧记下首次接触、杯底离桌、水面倾斜三个时刻，检查动作先后。

[↑ 案例画廊](#gallery)

<a name="sumo"></a>

## 相扑比赛的逐段解说

[@ctgptlb](https://x.com/ctgptlb/status/2131508442670227759) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131507245624279040/vid/avc1/1312x1024/iAOp2QVM5XQnpPCt.mp4)

比赛回放配上讲解，画面旁还有选手相对位置的示意图。

据作者说明，Astra 负责取得并剪辑比赛片段。俯视示意图中的位置可用场地边线交叉检查。

**动手验证**　在选手靠近边线时暂停，核对示意图里的方位和实际落脚点。

[↑ 案例画廊](#gallery)

<a name="ocean-world"></a>

## 海洋生态漫游

[@pter](https://x.com/pter/status/2131511624758669562) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131508721465663488/vid/avc1/1920x1080/yqDuO436H0L32vGv.mp4)

成群的鱼在不同深度游动，观察者能跟随水下生物移动。

作者描述了可切换控制对象、随时间变化的生态模拟。短视频无法验证种群数量或长期演化规律。

**动手验证**　选一小群鱼，记录镜头转向前后队形是否延续。

[↑ 案例画廊](#gallery)

<a name="glass-ui"></a>

## 手机欢迎页 · 同提示对照

[@jaimintf](https://x.com/jaimintf/status/2131503341771645090) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131503077383618560/vid/avc1/2880x2160/X1OJInTzLgWlNK68.mp4)

两版手机欢迎页并排播放，可以同时看标题入场、背景和按钮变化。

作者称 Fable 和 Astra 使用了相同提示。运行环境与重复次数未交代，单次耗时不宜外推。

**动手验证**　把两边对齐到标题刚出现的一帧，再比较按钮可读性和过渡时长。

[↑ 案例画廊](#gallery)

<a name="melody-cut"></a>

## 跟着旋律剪一支 MV

[@romainhuet](https://x.com/romainhuet/status/2131499393945899177) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131494607926202368/vid/avc1/1920x1080/H2nY4nKvcMeq1ylg.mp4)

钢琴和弦乐画面随乐句交替，听觉重音与换镜点可以逐一对照。

演示将旋律作为剪辑线索。拍点、乐句边界和表演动作都可能影响切镜。

**动手验证**　先闭眼记下三处乐句结束的时间，再看画面是否在这些位置切换。

[↑ 案例画廊](#gallery)

<a name="strata"></a>

## Strata · 从夸克到星球

[@Dimillian](https://x.com/Dimillian/status/2131474675746083104) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131294591739363328/vid/avc1/2880x1440/kQoR97JgU-D_2RMj.mp4)

镜头从微观粒子一路拉远，逐渐显出行星与恒星。

作者把三维建模和视频剪辑结合起来。镜头的连贯感无法证明各层级按真实比例缩放。

**动手验证**　挑一次尺度跃迁，逐帧找出前一层物体消失和后一层物体出现的位置。

[↑ 案例画廊](#gallery)

<a name="soda-brand"></a>

## 从汽水包装到品牌商店

[@gregisenberg](https://x.com/gregisenberg/status/2131501087408407006) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131500757589401600/vid/avc1/1080x1350/jWvMrBBkDOw6ZiE_.mp4)

一个虚构的汽水品牌从包装草图延伸到网店和多语言广告。

作者展示了同一组品牌元素在不同载体上的应用。营收目标属于任务设定，未提供实际销售数据。

**动手验证**　暂停在约 26 秒处，找到作者指出的改动，再检查广告是否同步更新。

[↑ 案例画廊](#gallery)

<a name="piano-roll"></a>

## 原创钢琴曲与落键谱

[@rvm0n_](https://x.com/rvm0n_/status/2131476626332692831) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131475448202772480/vid/avc1/3840x2160/coyk3h3gkJ52qxC0.mp4) · [相关工具 LumaKeys](https://lumakeys.app)

音符从屏幕上方落向键盘，两手的节奏层次清晰可见。

作者称曲子来自 Astra。画面可以用来检查声画同步，作品独创性仍需另行比对。

**动手验证**　挑出一次低音与高音齐奏，放慢播放，比较琴键亮起和起音的先后。

[↑ 案例画廊](#gallery)

<a name="cpp-styles"></a>

## C++ 动画风格库

[@petergostev](https://x.com/petergostev/status/2131482853779349679) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/3014x1714/1NpaA7G2yeU83O9x.mp4) · [风格源码](https://github.com/petergpt/cpp-3d-styles) · [在线浏览](https://cpp-3d-styles.petergostev.chatgpt.site/)

可旋转的索引把动画样片排到球面上，还可以从仓库查看对应实现。

作者为 Astra 创作流程整理了 630 种风格。这是可复用的参考库，各条目的生成方式需要分别核对。

**动手验证**　选定一个样片，找到对应 C++ 文件，尝试只修改相机运动，观察构图变化。

[↑ 案例画廊](#gallery)

<a name="station-comparison"></a>

## 空间站拆解 · 双模型对照

[@FiniYang](https://x.com/FiniYang/status/2129492154401624361) · 2026-12-06 · [视频](https://video.twimg.com/amplify_video/2129490707928719360/vid/avc1/1280x1568/7aN4kG1G_cBYJHAh.mp4) · [实测目录](https://lab.finiyang.com/#navigator-station) · [演示与提示词](https://atlas.finiyang.com/works/navigator-station/)

同一段提示生成了两套可旋转的空间站，视频上下排列展示局部结构。

这是正式发布前的作者自报测试。Astra 和 Gemini 的耗时与网格规模不同，细节差异可能来自预算。

**动手验证**　暂停在第 8 秒，对齐同一部件的显示尺寸，分别记录几何轮廓和材质差异。

[↑ 案例画廊](#gallery)

<a name="mosslight"></a>

## Mosslight · 森林视差漫游

[@nayuengin](https://x.com/nayuengin/status/2131488846974210187) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131488740619276288/vid/avc1/1280x720/aKZ-l-WmpTFkfUds.mp4) · [体验网站](https://nayuengin.github.io/nano-banana-parallax-demo-astra/)

沿页面向下滚动，前景叶片掠过溪流，视线逐渐深入密林。

作者将 Astra 与 Nano Banana 3 搭配使用。页面分别加载溪流、河岸和叶片图层，使它们能以不同速度移动。

**动手验证**　慢慢滚动再反向，观察叶缘是否出现空隙，回到起点后对照构图。

[↑ 案例画廊](#gallery)

<a name="stillwater"></a>

## Stillwater · 口袋水族馆

[@DeryaTR_](https://x.com/DeryaTR_/status/2131476340490580220) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131475624170590208/vid/avc1/1920x1080/Itw-MKMo4OtzQryi.mp4) · [试玩](https://stillwater-aquarium.vercel.app/)

可以设计鱼缸、照看鱼群，并在独立的育幼区繁育小鱼。

作者将水质管理与鱼缸布置放在同一个模拟游戏中，两类操作的反馈可以分别检查。

**动手验证**　先只移动装饰物，记下水质读数，再进行一次养护操作，对比反馈。

[↑ 案例画廊](#gallery)

<a name="tennis"></a>

## 单机位网球轨迹重建

[@alexmichael](https://x.com/alexmichael/status/2131470040926912810) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131469996400279552/vid/avc1/1872x1360/7N2gP2lIzxBeDXCX.mp4) · [模型介绍](https://openai.com/index/introducing-gpt-6-3-astra/)

比赛录像旁同步显示三维球场和估算的回球路径。

作者以单机位视频和击球声为线索。声音有助于定位接触时刻，球的深度仍有歧义。

**动手验证**　选一次落地反弹，以球场白线为参照，核对原片和三维图的落点。

[↑ 案例画廊](#gallery)

<a name="sky-circuit"></a>

## Astra Boy · 云端赛道

[@fal](https://x.com/fal/status/2131547952401309803) · 2026-12-12 · [视频](https://video.twimg.com/ext_tw_video/2131547879193837568/pu/vid/avc1/1280x720/k3MboWHZNuwR-G64.mp4?tag=12) · [试玩](https://astraboy-sky-circuit.vercel.app/) · [制作视频](https://www.youtube.com/watch?v=9Po8TjqUbg8)

角色在悬浮跑道间穿行，能从背后看到动作和赛道转向。

fal 披露的流程包括 Codex、fal MCP 与 Blender，覆盖概念图、角色建模、绑定和动画。

**动手验证**　连续转弯时观察角色脚底与跑道的接触，检查是否出现滑步。

[↑ 案例画廊](#gallery)

<a name="playground"></a>

## Playground · 八种网页实验

[@nayuengin](https://x.com/nayuengin/status/2131523629599068393) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131523162789806080/vid/avc1/1920x1080/RQI2FIPkcX84vS_F.mp4) · [浏览八个实验](https://nayuengin.github.io/astra63-showcase/)

同一个入口能打开粒子艺术、动态字体、音乐可视化和小游戏等八个页面。

作者按八种不同主题测试网页生成。公开目录保留了各自的可操作页面。

**动手验证**　分别打开 Flux 和 Resonance，缩小窗口，再看画布比例和控件位置。

[↑ 案例画廊](#gallery)

<a name="joka"></a>

## Joka · 从文字到海报的宣传片

[@vista8](https://x.com/vista8/status/2131543626572501395) · 2026-12-12 · [视频](https://video.twimg.com/amplify_video/2131543343398264832/vid/avc1/1920x1080/ALiPBSvzyIVh37zr.mp4) · [工具源码](https://github.com/joeseesun/joka) · [产品主页](https://joka.qiaomu.ai/)

一支短片演示文字如何变成排版完成的分享海报。

作者将宣传片制作归于 Astra。链接的开源仓库记录了 Joka 工具本身，未必包含影片工程。

**动手验证**　按视频顺序在工具中尝试一次排版，记录被剪辑省略的操作。

[↑ 案例画廊](#gallery)

<a name="typed-page"></a>

## Typed.page · 浏览器打字机

[@clairevo](https://x.com/clairevo/status/2131523754757083497) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131523161292480512/vid/avc1/1714x1080/S8WxrCceYyO_MHm5.mp4) · [体验网站](https://typed.page)

纸张、桌灯和机械按键围成写作桌面，可以切换打字机和节日场景。

作者列出了 Astra 协助的增量更新，包括两台新打字机及云端保存。既有产品与此次改动需要分开看。

**动手验证**　输入一小段测试文字，切换机型，查看光标位置和换行是否保留。

[↑ 案例画廊](#gallery)

<a name="conway-hall"></a>

## 康威会堂 · 虚拟建筑导览

[@Psythor](https://x.com/Psythor/status/2131533997901517224) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131533761971953666/vid/avc1/1280x720/Cmp_O_1l4tzAnFac.mp4?tag=14) · [在线导览](https://toys.jamesomalley.co.uk/conwayhall3d/)

伦敦会堂的房间可以按导览点跳转，也可以自行步行探索。

作者给出了约一小时的任务时限。项目说明部分细节采用估算，适合对照平面图查看布局。

**动手验证**　按 P 打开平面图，选定一扇门，再按 T 切换步行模式核对相邻房间。

[↑ 案例画廊](#gallery)

<a name="starfall-vale"></a>

## Starfall Vale · 风车山谷

[@rehan_shei](https://x.com/rehan_shei/status/2131525096200437919) · 2026-12-11 · [视频](https://video.twimg.com/amplify_video/2131517370250514432/vid/avc1/1920x1080/j3fzSy83xB5RQSLU.mp4) · [项目与试玩](https://patch.gg/rehan/starfall-vale)

风车、草坡和发光的传送门构成一个可进入的立体小世界。

作者在 Patch 提供了项目入口，并称初版一次生成。公开版本可能已有后续修改。

**动手验证**　绕风车走一圈，用传送门当参照，检查远近物体的相对运动。

[↑ 案例画廊](#gallery)
