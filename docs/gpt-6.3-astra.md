# GPT-6.3 Astra showcase

[Home](../README.md) · [中文](gpt-6.3-astra-cn.md) · [Case data](../data/specials/gpt-6.3-astra.json) · [Open Astra Lab](https://jaccen.github.io/Awesome-Agent-Engineering/?lang=en) · [Build guide](../astra/README.md) · [Submit a project](https://github.com/jaccen/Awesome-Agent-Engineering/issues/new?template=astra.yml) · [Open submissions](https://github.com/jaccen/Awesome-Agent-Engineering/issues?q=is%3Aissue%20is%3Aopen%20in%3Atitle%20Astra)

Submissions appear in public GitHub Issues. Credit the creator, link the original work and explain Astra’s role. Projects enter the gallery after approval by @jaccen.

Start with [An Evening on West Lake](#hushang-wangui) or browse the [gallery](#gallery). Click a cover for the project or video and a title for the breakdown. Practice prompts are original exercises. Links to creators’ prompts are marked separately.

**18 additions on December 13** · [Living Trees](#living-trees) · [One-handed UI review](#thumbsim) · [Porting astronomy code](#astro-tree-rs) · [Click timing test](#sync-click)

Discovery sources include [Flowith’s collection](https://github.com/flowith-ai/awesome-gpt-6.3-astra) and [Coolbat’s index](https://github.com/coolbat/awesome-gpt-6-3-astra). Model contributions and results come from creators, project notes and evaluation rules. We have not independently rerun these projects. Dates refer to the original posts or repository creation in UTC.

<!-- astra:gallery -->
<!-- Generated from data/specials/gpt-6.3-astra.json by scripts/sync_carriers.py -->

<a name="hushang-wangui"></a>

## An Evening on West Lake · A boat ride through Lin Bu’s poem

[![An Evening on West Lake · A boat ride through Lin Bu’s poem](https://raw.githubusercontent.com/jaccen/hushang-wangui/d75a4a0c04e187b32c2a1ed8d1c720cc2563da31/docs/preview.jpg)](https://github.com/jaccen/hushang-wangui)

[贾伯斯 · @jaccen](https://github.com/jaccen/hushang-wangui) · 2026-12-13 · [Download offline ZIP](https://github.com/jaccen/hushang-wangui/archive/refs/heads/main.zip) · [Water shader](https://github.com/jaccen/hushang-wangui/blob/d75a4a0c04e187b32c2a1ed8d1c720cc2563da31/src/world.js#L109-L127) · [Ripple and bird events](https://github.com/jaccen/hushang-wangui/blob/d75a4a0c04e187b32c2a1ed8d1c720cc2563da31/src/world.js#L615-L622) · [Performance notes](https://github.com/jaccen/hushang-wangui/blob/main/docs/performance.md) · [Unmodified preview · original art CC BY 4.0](https://github.com/jaccen/hushang-wangui/blob/main/CREDITS.md)

Each couplet becomes a stop. Tap the hull, shake autumn leaves from the bridge, startle a kingfisher among the lotuses, then follow the boardwalk home to the sound of a rooster and a dog.

Layered images form the hills and shoreline. Three.js draws the bridge, lotuses and kingfisher as live geometry. A mirrored camera renders the reflection first. The water shader uses depth to vary the distortion, keeping stems close to their reflections at the waterline while the reflected sky sways.

The creator submitted this project. The public repository documents the implementation and tests but does not specify GPT-6.3 Astra’s role. The bundled assets work offline.

**Try it** — Unzip the project and open the root index.html in Chrome or Edge with graphics acceleration enabled. Select 泛舟入境 to enter, then 红蕖 for the lotus pond. Wait a few seconds after the bird flies past and tap the water by a stem. Watch for another flight and compare the reflections of the stem and the distant sky.

<a name="gallery"></a>

## Gallery (57)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131543827337150464/vid/avc1/1920x1080/_o1t3ZjQX7x80kZI.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131543827337150464/img/8vqQ1jGBarC4bj8A.jpg" width="260" alt="Living Trees · A maple in the wind"></a><br>
<strong><a href="#living-trees">Living Trees · A maple in the wind</a></strong> <a href="https://video.twimg.com/amplify_video/2131543827337150464/vid/avc1/1920x1080/_o1t3ZjQX7x80kZI.mp4">▶</a><br>
<sub>Compare identical maples in different winds, then hide the leaves to see bending stress.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131646226911358976/vid/avc1/1280x720/G--PTy_0rlufGqp4.mp4?tag=14"><img src="https://pbs.twimg.com/amplify_video_thumb/2131646226911358976/img/nZPCAn9DetDyRsSo.jpg" width="260" alt="Kowloon Walled City · Rain at night"></a><br>
<strong><a href="#kowloon-rain">Kowloon Walled City · Rain at night</a></strong> <a href="https://video.twimg.com/amplify_video/2131646226911358976/vid/avc1/1280x720/G--PTy_0rlufGqp4.mp4?tag=14">▶</a><br>
<sub>Leave the rooftop tour and walk below neon signs through rain-soaked alleys.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131749430747713536/vid/avc1/1920x1080/UPr_TG5rwpayjkn3.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131749430747713536/img/tXPMme5OAL4Sp5AJ.jpg" width="260" alt="Fanghu Shengjing · A garden from a painting"></a><br>
<strong><a href="#fanghu">Fanghu Shengjing · A garden from a painting</a></strong> <a href="https://video.twimg.com/amplify_video/2131749430747713536/vid/avc1/1920x1080/UPr_TG5rwpayjkn3.mp4">▶</a><br>
<sub>A water-level tour passes stone steps, pavilions and glazed roofs in the Old Summer Palace.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://jaydev-27.github.io/india-follow-the-sun/film.mp4"><img src="https://raw.githubusercontent.com/JayDev-27/india-follow-the-sun/main/assets/hero.jpg" width="260" alt="India · Follow the Sun"></a><br>
<strong><a href="#follow-the-sun">India · Follow the Sun</a></strong> <a href="https://jaydev-27.github.io/india-follow-the-sun/film.mp4">▶</a><br>
<sub>Travel through six illustrated landscapes and tap to send a ring of petals across the scene.</sub>
</td>
<td width="33%" valign="top">
<a href="https://github.com/StarKnightt/storm-run"><img src="https://raw.githubusercontent.com/StarKnightt/storm-run/master/checks/round-4/hero.jpg" width="260" alt="Storm Run · Night passage"></a><br>
<strong><a href="#storm-run">Storm Run · Night passage</a></strong> <a href="https://github.com/StarKnightt/storm-run">↗</a><br>
<sub>Steer a fishing boat toward a lighthouse through a night squall. The game contains lightning flashes.</sub>
</td>
<td width="33%" valign="top">
<a href="https://github.com/cyanheads/pelagia"><img src="https://raw.githubusercontent.com/cyanheads/pelagia/main/preview.png" width="260" alt="Pelagia · Jellyfish instrument"></a><br>
<strong><a href="#pelagia">Pelagia · Jellyfish instrument</a></strong> <a href="https://github.com/cyanheads/pelagia">↗</a><br>
<sub>Guide a luminous jellyfish to play notes, pan the sound and release chords.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131682848595660800/vid/avc1/960x720/cA3o4i52h4mbtdO_.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131682848595660800/img/A0WulM6KN192sCst.jpg" width="260" alt="astro-tree-rs · Porting astronomy code"></a><br>
<strong><a href="#astro-tree-rs">astro-tree-rs · Porting astronomy code</a></strong> <a href="https://video.twimg.com/amplify_video/2131682848595660800/vid/avc1/960x720/cA3o4i52h4mbtdO_.mp4">▶</a><br>
<sub>Compare a Rust port and its Python reference as they organize gas clouds into a hierarchy.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131728230638059521/vid/avc1/1564x1080/_gqzVRTRwgyIiQvr.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131728230638059521/img/RbQgBsgRXboKgUzV.jpg" width="260" alt="Thumbsim · What does a thumb hide?"></a><br>
<strong><a href="#thumbsim">Thumbsim · What does a thumb hide?</a></strong> <a href="https://video.twimg.com/amplify_video/2131728230638059521/vid/avc1/1564x1080/_gqzVRTRwgyIiQvr.mp4">▶</a><br>
<sub>Replay a one-handed task to check both reach and whether the thumb obscures feedback.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131607945502740480/vid/avc1/1920x1080/HfzoaIv76jI-qIqs.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131607945502740480/img/AmPeuiCLbnritdE0.jpg" width="260" alt="Aether · Two million particles"></a><br>
<strong><a href="#aether-metal">Aether · Two million particles</a></strong> <a href="https://video.twimg.com/amplify_video/2131607945502740480/vid/avc1/1920x1080/HfzoaIv76jI-qIqs.mp4">▶</a><br>
<sub>Scatter particles with a drag and watch them return to the choreography.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131684906703192064/vid/avc1/1920x1080/mXSbC29vB_VSMQfN.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131684906703192064/img/RcM5mh0DUWyeaduO.jpg" width="260" alt="The Birth of a Cloud"></a><br>
<strong><a href="#birth-of-a-cloud">The Birth of a Cloud</a></strong> <a href="https://video.twimg.com/amplify_video/2131684906703192064/vid/avc1/1920x1080/mXSbC29vB_VSMQfN.mp4">▶</a><br>
<sub>A one-minute science short moves from cloud shapes to a raindrop bending a leaf.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131700524433178624/vid/avc1/1280x960/oXCJiDAkuEqmyr42.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131700524433178624/img/A1Uu8XDuUgqxb3FE.jpg" width="260" alt="Iris · From specimen to scatterplot"></a><br>
<strong><a href="#iris-film">Iris · From specimen to scatterplot</a></strong> <a href="https://video.twimg.com/amplify_video/2131700524433178624/vid/avc1/1280x960/oXCJiDAkuEqmyr42.mp4">▶</a><br>
<sub>A 24-second short turns a flower into measurements using an exploded view, calipers and a scatterplot.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131745009124978689/vid/avc1/1280x720/RtUEq5M8yZL8jfXi.mp4?tag=14"><img src="https://pbs.twimg.com/amplify_video_thumb/2131745009124978689/img/-M8FQbY4fDGvM81Z.jpg" width="260" alt="Table tennis from audio alone"></a><br>
<strong><a href="#audio-table-tennis">Table tennis from audio alone</a></strong> <a href="https://video.twimg.com/amplify_video/2131745009124978689/vid/avc1/1280x720/RtUEq5M8yZL8jfXi.mp4?tag=14">▶</a><br>
<sub>Compare an audio-driven reconstruction of a rally with the original match footage side by side.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131742072390508544/vid/avc1/1920x1080/ZPJBwCF1iaQlByo8.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131742072390508544/img/Yinmv97ivZCyMkli.jpg" width="260" alt="Neural Atlas · A guided tour"></a><br>
<strong><a href="#neural-atlas-demo">Neural Atlas · A guided tour</a></strong> <a href="https://video.twimg.com/amplify_video/2131742072390508544/vid/avc1/1920x1080/ZPJBwCF1iaQlByo8.mp4">▶</a><br>
<sub>An interactive map of machine learning becomes a guided video walkthrough.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131723090543431680/vid/avc1/1440x720/U7m_sSAiEx3dgEj3.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131723090543431680/img/8X4V7shwqa6WGk2Z.jpg" width="260" alt="Lake Geneva · Pixel map portfolio"></a><br>
<strong><a href="#leman-map">Lake Geneva · Pixel map portfolio</a></strong> <a href="https://video.twimg.com/amplify_video/2131723090543431680/vid/avc1/1440x720/U7m_sSAiEx3dgEj3.mp4">▶</a><br>
<sub>A portfolio header turns the lakeshore into an interactive pixel map.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131632099627286528/vid/avc1/1920x1080/SW4gWoywT8kc1OLf.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131632099627286528/img/TXFTtnVcLcFjyIu8.jpg" width="260" alt="Mechatronics · Feed and transfer"></a><br>
<strong><a href="#feed-transfer">Mechatronics · Feed and transfer</a></strong> <a href="https://video.twimg.com/amplify_video/2131632099627286528/vid/avc1/1920x1080/SW4gWoywT8kc1OLf.mp4">▶</a><br>
<sub>Follow an ejector and conveyor through a simulated feed station in the browser.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131728520376209408/vid/avc1/1080x1920/cat6Tshp1qTMfRu0.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131728520376209408/img/ht7o_5QPCSjhm0Kg.jpg" width="260" alt="Trace · Video to point cloud"></a><br>
<strong><a href="#trace-point-cloud">Trace · Video to point cloud</a></strong> <a href="https://video.twimg.com/amplify_video/2131728520376209408/vid/avc1/1080x1920/cat6Tshp1qTMfRu0.mp4">▶</a><br>
<sub>Orbit a video as a point cloud, change scan depth and export a silent clip.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131683282094071808/vid/avc1/1080x1350/CXXx0EaEevr2j3k4.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131683282094071808/img/EMF38rf8Qv7jmT0L.jpg" width="260" alt="Which click is in sync?"></a><br>
<strong><a href="#sync-click">Which click is in sync?</a></strong> <a href="https://video.twimg.com/amplify_video/2131683282094071808/vid/avc1/1080x1350/CXXx0EaEevr2j3k4.mp4">▶</a><br>
<sub>Three clips place a click early, on time or late. The author reports two correct judgments by Astra.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131678279841304577/vid/avc1/864x1080/bleF-2ynFUuqZ1sT.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131678279841304577/img/f3eWlmXWqJaSD7Wd.jpg" width="260" alt="Hyde · A ball in WebAssembly"></a><br>
<strong><a href="#hyde-wasm">Hyde · A ball in WebAssembly</a></strong> <a href="https://video.twimg.com/amplify_video/2131678279841304577/vid/avc1/864x1080/bleF-2ynFUuqZ1sT.mp4">▶</a><br>
<sub>A ball rolls downhill through San Francisco with graphics and sound in the browser.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131334357331972096/vid/avc1/2560x1072/mf2bXjkInB9FdycM.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131334357331972096/img/yQlHhgNUkP7xpqKK.jpg" width="260" alt="Ink, Then Mountains"></a><br>
<strong><a href="#openshanshui">Ink, Then Mountains</a></strong> <a href="https://video.twimg.com/amplify_video/2131334357331972096/vid/avc1/2560x1072/mf2bXjkInB9FdycM.mp4">▶</a><br>
<sub>Fly through an ink landscape, then take the camera off the film’s path.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131296453607690240/vid/avc1/3840x1800/kr6atGJPJoUCX6xQ.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131296453607690240/img/5d1q9G9L0mdOLcHX.jpg" width="260" alt="Paris Métro"></a><br>
<strong><a href="#paris-metro">Paris Métro</a></strong> <a href="https://video.twimg.com/amplify_video/2131296453607690240/vid/avc1/3840x1800/kr6atGJPJoUCX6xQ.mp4">▶</a><br>
<sub>Ride as a passenger or take the controls on the same line.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/1280x720/bM-X78jdlu1xZMiz.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131471142825144320/img/evMx2tttBChvf_z0.jpg" width="260" alt="Mossmere"></a><br>
<strong><a href="#mossmere">Mossmere</a></strong> <a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/1280x720/bM-X78jdlu1xZMiz.mp4">▶</a><br>
<sub>Watch a simulated town evolve through residents’ relationships and quests.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131518199103451136/vid/avc1/1920x1080/LFS2mJauH4Aa9KXk.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131518199103451136/img/KhHOlQ2kkEcanWNc.jpg" width="260" alt="Aetheria"></a><br>
<strong><a href="#aetheria">Aetheria</a></strong> <a href="https://video.twimg.com/amplify_video/2131518199103451136/vid/avc1/1920x1080/LFS2mJauH4Aa9KXk.mp4">▶</a><br>
<sub>Steer a flock with the pointer, ripple the lake or click the moon to start an eclipse.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131530638335295488/vid/avc1/1920x1080/11wgKwyiU51QbgQh.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131530638335295488/img/RTsHmj_Kk6rrZ8Mz.jpg" width="260" alt="Pixel sports car"></a><br>
<strong><a href="#sprite-stacking">Pixel sports car</a></strong> <a href="https://video.twimg.com/amplify_video/2131530638335295488/vid/avc1/1920x1080/11wgKwyiU51QbgQh.mp4">▶</a><br>
<sub>Flat pixel slices give a rotating car a sense of volume.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131525020782383104/vid/avc1/1080x1080/i4s43TusclmN49GX.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131525020782383104/img/49AoCiwzfHLonWMw.jpg" width="260" alt="Sokoban Eval"></a><br>
<strong><a href="#sokoban">Sokoban Eval</a></strong> <a href="https://video.twimg.com/amplify_video/2131525020782383104/vid/avc1/1080x1080/i4s43TusclmN49GX.mp4">▶</a><br>
<sub>Astra cleared 66 rooms in 2 h 49 min 49 s in the keys-only track, according to the results page.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131505367381114880/vid/avc1/1080x1350/2yf-HRI5RXzduqLv.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131505367381114880/img/BKY3EQBpCwQb4mnB.jpg" width="260" alt="Rose Window"></a><br>
<strong><a href="#rose-window">Rose Window</a></strong> <a href="https://video.twimg.com/amplify_video/2131505367381114880/vid/avc1/1080x1350/2yf-HRI5RXzduqLv.mp4">▶</a><br>
<sub>A miniature town appears street by street as stained-glass light moves across a cathedral floor.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131536406421889024/vid/avc1/1080x1350/f7X2j1Ev3CZVyOpA.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131536406421889024/img/mlWfr-DduAQp4VCH.jpg" width="260" alt="Lanternfall"></a><br>
<strong><a href="#lanternfall">Lanternfall</a></strong> <a href="https://video.twimg.com/amplify_video/2131536406421889024/vid/avc1/1080x1350/f7X2j1Ev3CZVyOpA.mp4">▶</a><br>
<sub>A 48-second chase takes the camera from planetary rings through a storm and back to orbit.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131553389553074176/vid/avc1/1080x1350/SJJHT1BS8so3A-m4.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131553389553074176/img/5kBuxe-2-JQazlx2.jpg" width="260" alt="Counting sounds between words"></a><br>
<strong><a href="#audio">Counting sounds between words</a></strong> <a href="https://video.twimg.com/amplify_video/2131553389553074176/vid/avc1/1080x1350/SJJHT1BS8so3A-m4.mp4">▶</a><br>
<sub>Count only the sounds that fall between two spoken words.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131461993253273600/vid/avc1/1920x1080/1-DO9Bta6hp_8Dem.mp4"><img src="https://pbs.twimg.com/media/HZSqUCta8AA8gsE.jpg" width="260" alt="The Astra launch film"></a><br>
<strong><a href="#astra-film">The Astra launch film</a></strong> <a href="https://video.twimg.com/amplify_video/2131461993253273600/vid/avc1/1920x1080/1-DO9Bta6hp_8Dem.mp4">▶</a><br>
<sub>A racing car and a title reveal open a moving product demo.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/2160x1080/LLbJheHKu5Jqv2dP.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131468514510901248/img/SsBqMYfjz5F1Xj1O.jpg" width="260" alt="A goal in slow detail"></a><br>
<strong><a href="#goal-review">A goal in slow detail</a></strong> <a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/2160x1080/LLbJheHKu5Jqv2dP.mp4">▶</a><br>
<sub>Highlights, arrows and narration turn a goal into a defensive breakdown.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/3840x2160/vb9_BpydymmBVX1I.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131468268355637248/img/okEkGGGRp1eaJiaX.jpg" width="260" alt="Sutro Baths in Blender"></a><br>
<strong><a href="#sutro-baths">Sutro Baths in Blender</a></strong> <a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/3840x2160/vb9_BpydymmBVX1I.mp4">▶</a><br>
<sub>A flythrough follows the facade of San Francisco’s Sutro Baths above breaking waves.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/3022x1586/ECSwMM4SeIe6iOCj.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM.jpg" width="260" alt="Aftershock"></a><br>
<strong><a href="#aftershock">Aftershock</a></strong> <a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/3022x1586/ECSwMM4SeIe6iOCj.mp4">▶</a><br>
<sub>Buildings break apart above streets and parked cars in a playable city scene.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/1920x1080/_X_8zK0qo-8kqpOy.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131472570616872960/img/RR8bFsgGu0tM-SBu.jpg" width="260" alt="Slopwater"></a><br>
<strong><a href="#slopwater">Slopwater</a></strong> <a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/1920x1080/_X_8zK0qo-8kqpOy.mp4">▶</a><br>
<sub>Luminous jellyfish float above the seabed in a browser exploration game.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/1920x1080/mnrflVR_DNvLtxnz.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131466621113769984/img/q5mB70q-CNTTHPx4.jpg" width="260" alt="LINEA GT"></a><br>
<strong><a href="#linea-gt">LINEA GT</a></strong> <a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/1920x1080/mnrflVR_DNvLtxnz.mp4">▶</a><br>
<sub>Car close-ups give way to several circuits and an in-car view.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/3840x1608/dYgVMHcPYODKeDGC.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131286426536792064/img/DxmP4aAt6yYkazbw.jpg" width="260" alt="London’s Crystal Palace"></a><br>
<strong><a href="#crystal-palace">London’s Crystal Palace</a></strong> <a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/3840x1608/dYgVMHcPYODKeDGC.mp4">▶</a><br>
<sub>An arched glass facade and long galleries unfold behind a fountain.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/1280x720/tWWuEd9G7dle1fpm.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131492364266934272/img/-S3Tl_9X2rtIkWKh.jpg" width="260" alt="An ARM demo in 64 KiB"></a><br>
<strong><a href="#arm-demo">An ARM demo in 64 KiB</a></strong> <a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/1280x720/tWWuEd9G7dle1fpm.mp4">▶</a><br>
<sub>Black contours rise into hills around a red sun.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/1920x1080/hXHN6crTBfiZrBbw.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131513622597890048/img/wU_D1kxWik3LcG82.jpg" width="260" alt="Little Wing guitar study"></a><br>
<strong><a href="#little-wing">Little Wing guitar study</a></strong> <a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/1920x1080/hXHN6crTBfiZrBbw.mp4">▶</a><br>
<sub>Timed notes beside a live performance connect the sound to the guitarist’s hands.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131481831237136384/vid/avc1/960x960/kPgCLFWCQJ3_siRN.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131481831237136384/img/wD2KzpLRA8iZR2E3.jpg" width="260" alt="Isolating phone audio"></a><br>
<strong><a href="#phone-audio">Isolating phone audio</a></strong> <a href="https://video.twimg.com/amplify_video/2131481831237136384/vid/avc1/960x960/kPgCLFWCQJ3_siRN.mp4">▶</a><br>
<sub>An audio comparison brings a foreground sound out of a noisy phone recording.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/1920x1080/X2jIO9WWFS9pwAxa.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131534807645696000/img/OBXStcrNXHPA3BnB.jpg" width="260" alt="Along the River at Qingming"></a><br>
<strong><a href="#qingming">Along the River at Qingming</a></strong> <a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/1920x1080/X2jIO9WWFS9pwAxa.mp4">▶</a><br>
<sub>Boats, bridges and figures give depth to a riverside scene inspired by the scroll.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131478192741580800/vid/avc1/1920x1080/_TLF3cjm6c29-n6y.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131478192741580800/img/Mwg6cgDStkYfLM1f.jpg" width="260" alt="The cat and the glass"></a><br>
<strong><a href="#cat-glass">The cat and the glass</a></strong> <a href="https://video.twimg.com/amplify_video/2131478192741580800/vid/avc1/1920x1080/_TLF3cjm6c29-n6y.mp4">▶</a><br>
<sub>A cat nudges a glass toward the table edge, linking paw contact, tipping and spilling.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131507245624279040/vid/avc1/1312x1024/iAOp2QVM5XQnpPCt.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131507245624279040/img/6ylH_g_o0JFZv-yo.jpg" width="260" alt="A sumo bout annotated"></a><br>
<strong><a href="#sumo">A sumo bout annotated</a></strong> <a href="https://video.twimg.com/amplify_video/2131507245624279040/vid/avc1/1312x1024/iAOp2QVM5XQnpPCt.mp4">▶</a><br>
<sub>Commentary and a position diagram accompany a replay of a sumo bout.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131508721465663488/vid/avc1/1920x1080/yqDuO436H0L32vGv.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131508721465663488/img/hm9Z33VnQKuHIhrU.jpg" width="260" alt="An ocean ecosystem"></a><br>
<strong><a href="#ocean-world">An ocean ecosystem</a></strong> <a href="https://video.twimg.com/amplify_video/2131508721465663488/vid/avc1/1920x1080/yqDuO436H0L32vGv.mp4">▶</a><br>
<sub>Schools of fish occupy several depths as the camera follows marine life.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131503077383618560/vid/avc1/2880x2160/X1OJInTzLgWlNK68.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131503077383618560/img/VHGLkpFYOkhFuCM8.jpg" width="260" alt="Two mobile welcome screens"></a><br>
<strong><a href="#glass-ui">Two mobile welcome screens</a></strong> <a href="https://video.twimg.com/amplify_video/2131503077383618560/vid/avc1/2880x2160/X1OJInTzLgWlNK68.mp4">▶</a><br>
<sub>Two welcome screens play side by side, exposing differences in type, backgrounds and motion.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131494607926202368/vid/avc1/1920x1080/H2nY4nKvcMeq1ylg.mp4"><img src="https://pbs.twimg.com/media/HZSZUR3WoAALTJA.jpg" width="260" alt="Cutting a video to melody"></a><br>
<strong><a href="#melody-cut">Cutting a video to melody</a></strong> <a href="https://video.twimg.com/amplify_video/2131494607926202368/vid/avc1/1920x1080/H2nY4nKvcMeq1ylg.mp4">▶</a><br>
<sub>Piano and string shots alternate across musical phrases.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131294591739363328/vid/avc1/2880x1440/kQoR97JgU-D_2RMj.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131294591739363328/img/N1OtIxM1vVfEm5Wk.jpg" width="260" alt="Strata · Across scales"></a><br>
<strong><a href="#strata">Strata · Across scales</a></strong> <a href="https://video.twimg.com/amplify_video/2131294591739363328/vid/avc1/2880x1440/kQoR97JgU-D_2RMj.mp4">▶</a><br>
<sub>A continuous pullback carries the viewer from particles to planets and stars.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131500757589401600/vid/avc1/1080x1350/jWvMrBBkDOw6ZiE_.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131500757589401600/img/FiBRBCSL06f4z3Na.jpg" width="260" alt="From soda can to storefront"></a><br>
<strong><a href="#soda-brand">From soda can to storefront</a></strong> <a href="https://video.twimg.com/amplify_video/2131500757589401600/vid/avc1/1080x1350/jWvMrBBkDOw6ZiE_.mp4">▶</a><br>
<sub>A fictional soda brand develops from a packaging sketch into a store and multilingual ads.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131475448202772480/vid/avc1/3840x2160/coyk3h3gkJ52qxC0.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131475448202772480/img/AemPn5iWAM6JYrfe.jpg" width="260" alt="Piano roll and original score"></a><br>
<strong><a href="#piano-roll">Piano roll and original score</a></strong> <a href="https://video.twimg.com/amplify_video/2131475448202772480/vid/avc1/3840x2160/coyk3h3gkJ52qxC0.mp4">▶</a><br>
<sub>A falling-note display separates the rhythms of a piano performance.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/3014x1714/1NpaA7G2yeU83O9x.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131482538837188608/img/2H28R9URomBsgi-8.jpg" width="260" alt="C++ motion studies"></a><br>
<strong><a href="#cpp-styles">C++ motion studies</a></strong> <a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/3014x1714/1NpaA7G2yeU83O9x.mp4">▶</a><br>
<sub>A spherical browser displays motion studies alongside a repository of implementations.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2129490707928719360/vid/avc1/1280x1568/7aN4kG1G_cBYJHAh.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2129490707928719360/img/f3BdkSCbEirhxcoU.jpg" width="260" alt="Space station comparison"></a><br>
<strong><a href="#station-comparison">Space station comparison</a></strong> <a href="https://video.twimg.com/amplify_video/2129490707928719360/vid/avc1/1280x1568/7aN4kG1G_cBYJHAh.mp4">▶</a><br>
<sub>Two rotatable stations appear in a split-screen comparison of the same brief.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131488740619276288/vid/avc1/1280x720/aKZ-l-WmpTFkfUds.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131488740619276288/img/w9GWVy3hT5FGOLYW.jpg" width="260" alt="Mosslight · A forest walk"></a><br>
<strong><a href="#mosslight">Mosslight · A forest walk</a></strong> <a href="https://video.twimg.com/amplify_video/2131488740619276288/vid/avc1/1280x720/aKZ-l-WmpTFkfUds.mp4">▶</a><br>
<sub>Scrolling carries leaves past a stream and gradually reveals a forest path.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131475624170590208/vid/avc1/1920x1080/Itw-MKMo4OtzQryi.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131475624170590208/img/zIbB2gCy--W7H8qS.jpg" width="260" alt="Stillwater aquarium"></a><br>
<strong><a href="#stillwater">Stillwater aquarium</a></strong> <a href="https://video.twimg.com/amplify_video/2131475624170590208/vid/avc1/1920x1080/Itw-MKMo4OtzQryi.mp4">▶</a><br>
<sub>Players arrange a tank, tend fish and raise young in a separate nursery.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131469996400279552/vid/avc1/1872x1360/7N2gP2lIzxBeDXCX.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131469996400279552/img/GtWlCJC6Zl5DerNl.jpg" width="260" alt="Tennis from one camera"></a><br>
<strong><a href="#tennis">Tennis from one camera</a></strong> <a href="https://video.twimg.com/amplify_video/2131469996400279552/vid/avc1/1872x1360/7N2gP2lIzxBeDXCX.mp4">▶</a><br>
<sub>A court view shows an estimated 3D trajectory beside the match footage.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/ext_tw_video/2131547879193837568/pu/vid/avc1/1280x720/k3MboWHZNuwR-G64.mp4?tag=12"><img src="https://pbs.twimg.com/ext_tw_video_thumb/2131547879193837568/pu/img/l0kTEMnol1SjYRj5.jpg" width="260" alt="Astra Boy · Sky Circuit"></a><br>
<strong><a href="#sky-circuit">Astra Boy · Sky Circuit</a></strong> <a href="https://video.twimg.com/ext_tw_video/2131547879193837568/pu/vid/avc1/1280x720/k3MboWHZNuwR-G64.mp4?tag=12">▶</a><br>
<sub>A chase camera follows a character around a suspended course.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131523162789806080/vid/avc1/1920x1080/RQI2FIPkcX84vS_F.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131523162789806080/img/ObDseBuHtdUXarFm.jpg" width="260" alt="Playground · Eight web studies"></a><br>
<strong><a href="#playground">Playground · Eight web studies</a></strong> <a href="https://video.twimg.com/amplify_video/2131523162789806080/vid/avc1/1920x1080/RQI2FIPkcX84vS_F.mp4">▶</a><br>
<sub>One index opens eight studies including particles, kinetic type, music visualization and a game.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131543343398264832/vid/avc1/1920x1080/ALiPBSvzyIVh37zr.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131543343398264832/img/kaBzmhnSL3NP4QOp.jpg" width="260" alt="A short film for Joka"></a><br>
<strong><a href="#joka">A short film for Joka</a></strong> <a href="https://video.twimg.com/amplify_video/2131543343398264832/vid/avc1/1920x1080/ALiPBSvzyIVh37zr.mp4">▶</a><br>
<sub>A short promo shows selected text becoming a shareable poster.</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131523161292480512/vid/avc1/1714x1080/S8WxrCceYyO_MHm5.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131523161292480512/img/3iBy5b2-IouHffCA.jpg" width="260" alt="Typed.page · Browser typewriters"></a><br>
<strong><a href="#typed-page">Typed.page · Browser typewriters</a></strong> <a href="https://video.twimg.com/amplify_video/2131523161292480512/vid/avc1/1714x1080/S8WxrCceYyO_MHm5.mp4">▶</a><br>
<sub>Paper, lamps and mechanical keys form a writing desk with seasonal scenery.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131533761971953666/vid/avc1/1280x720/Cmp_O_1l4tzAnFac.mp4?tag=14"><img src="https://pbs.twimg.com/amplify_video_thumb/2131533761971953666/img/NlnVTrWyPGFw5-2r.jpg" width="260" alt="A tour of Conway Hall"></a><br>
<strong><a href="#conway-hall">A tour of Conway Hall</a></strong> <a href="https://video.twimg.com/amplify_video/2131533761971953666/vid/avc1/1280x720/Cmp_O_1l4tzAnFac.mp4?tag=14">▶</a><br>
<sub>Explore rooms in a London hall by waypoint or on foot.</sub>
</td>
<td width="33%" valign="top">
<a href="https://video.twimg.com/amplify_video/2131517370250514432/vid/avc1/1920x1080/j3fzSy83xB5RQSLU.mp4"><img src="https://pbs.twimg.com/amplify_video_thumb/2131517370250514432/img/0T-SdetPOpILKnuD.jpg" width="260" alt="Starfall Vale"></a><br>
<strong><a href="#starfall-vale">Starfall Vale</a></strong> <a href="https://video.twimg.com/amplify_video/2131517370250514432/vid/avc1/1920x1080/j3fzSy83xB5RQSLU.mp4">▶</a><br>
<sub>A windmill, grassy slopes and a glowing portal frame a playable valley.</sub>
</td>
</tr>
</table>

<a name="living-trees"></a>

## Living Trees · A maple in the wind

[@OdinLovis](https://x.com/OdinLovis/status/2131543913840459934) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131543827337150464/vid/avc1/1920x1080/_o1t3ZjQX7x80kZI.mp4) · [Source and experiments](https://github.com/lovisdotio/living-trees) · [Model limits](https://github.com/lovisdotio/living-trees#equations-and-scope)

Compare identical maples in different winds, then hide the leaves to see bending stress.

The creator credits Astra for the WebGL simulation. Stress view hides the leaves while retaining their weight and drag. The color scale saturates at 20 MPa, so two branches of the same color may carry different loads.

**Try it** — Keep the species and camera fixed and vary wind speed. Switch to Stress and read the root values directly because the plot rescales its vertical axis.

[↑ Gallery](#gallery)

<a name="kowloon-rain"></a>

## Kowloon Walled City · Rain at night

[@agentyun](https://x.com/agentyun/status/2131647357418889453) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131646226911358976/vid/avc1/1280x720/G--PTy_0rlufGqp4.mp4?tag=14) · [Explore](https://kowloon.dufengyun.xyz) · [Source](https://github.com/duliangkuan/kowloon-walled-city) · [Build report](https://github.com/duliangkuan/kowloon-walled-city/blob/master/REPORT.md)

Leave the rooftop tour and walk below neon signs through rain-soaked alleys.

The project generates buildings, alley details and Web Audio ambience separately. A wireframe toggle reveals geometry obscured by rain and lighting. The historic layout is the creator’s interpretation.

**Try it** — Find a sign or meter box in wireframe view. Approach it from the side on foot and inspect how its edge occludes the wall.

[↑ Gallery](#gallery)

<a name="fanghu"></a>

## Fanghu Shengjing · A garden from a painting

[@trentct](https://x.com/trentct/status/2131751250756808803) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131749430747713536/vid/avc1/1920x1080/UPr_TG5rwpayjkn3.mp4)

A water-level tour passes stone steps, pavilions and glazed roofs in the Old Summer Palace.

The creator reports 18 Blender iterations with Astra, drawing on the Forty Views of Yuanmingyuan and archival material. The painting shows spatial relationships, while furnishings required additional interpretation.

**Try it** — Choose a bend in the shore and compare building positions with the painting. List details revealed only by the moving camera and look for separate evidence for each.

[↑ Gallery](#gallery)

<a name="follow-the-sun"></a>

## India · Follow the Sun

[@JayDev-27](https://github.com/JayDev-27/india-follow-the-sun) · 2026-12-11 · [Video](https://jaydev-27.github.io/india-follow-the-sun/film.mp4) · [Explore](https://jaydev-27.github.io/india-follow-the-sun/) · [Shader and controls](https://github.com/JayDev-27/india-follow-the-sun/blob/main/main.js) · [Artwork credit](https://x.com/imsethidev/status/2127660017847590983)

Travel through six illustrated landscapes and tap to send a ring of petals across the scene.

The creator credits Astra for the build and @imsethidev for the illustrations. A shader computes distance from the tap and uses polar coordinates to arrange petals. Reduced motion substitutes a brief fade.

**Try it** — Tap the center and a corner to check where the ring starts. Enable reduced motion, reload and check that all six places remain accessible.

[↑ Gallery](#gallery)

<a name="storm-run"></a>

## Storm Run · Night passage

[@StarKnightt](https://github.com/StarKnightt/storm-run) · 2026-12-12 · [Play](https://starknightt.github.io/storm-run/) · [Brief](https://github.com/StarKnightt/storm-run/blob/master/PROMPT.md) · [Iteration log](https://github.com/StarKnightt/storm-run/blob/master/PROGRESS.md)

Steer a fishing boat toward a lighthouse through a night squall. The game contains lightning flashes.

Hull motion and ocean rendering share the phases of the long waves. Heights sampled at the bow, stern and sides drive the boat’s motion. The project also logs changes after successive rounds of visual review.

**Try it** — Press C to switch cameras and watch the pitch as a crest reaches the bow and stern. Restart with R and compare the same heading from the wheel and chase views.

[↑ Gallery](#gallery)

<a name="pelagia"></a>

## Pelagia · Jellyfish instrument

[@cyanheads](https://github.com/cyanheads/pelagia) · 2026-12-12 · [Play](https://pelagia.caseyjhand.com/) · [Original build](https://github.com/cyanheads/pelagia/tree/09aae8c3e8f0f1fd82ea452379028421906f3ea2)

Guide a luminous jellyfish to play notes, pan the sound and release chords.

The author links both the original Astra build and the current site. Vertical movement adjusts pitch, horizontal movement changes stereo position, and releasing a held gesture triggers notes.

**Try it** — Press M to enable sound. Move horizontally and then vertically to separate panning from pitch. At a fixed point, compare the number of notes after short and long holds.

[↑ Gallery](#gallery)

<a name="astro-tree-rs"></a>

## astro-tree-rs · Porting astronomy code

[@yonidavidson](https://x.com/yonidavidson/status/2131683116062257597) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131682848595660800/vid/avc1/960x720/cA3o4i52h4mbtdO_.mp4) · [Source](https://github.com/yonidavidson/astro-tree-rs) · [Validation](https://github.com/yonidavidson/astro-tree-rs/tree/main/validation) · [Run logs](https://github.com/yonidavidson/astro-tree-rs/blob/main/validation/end_to_end07.jsonl) · [Explore the map](https://yonidavidson.github.io/astro-tree-rs/#explore)

Compare a Rust port and its Python reference as they organize gas clouds into a hierarchy.

The author credits Astra with help on the port. Recomputing the v0.7 HI4PI log gives median end-to-end times of 10.744 s upstream, 0.590 s serial Rust and 0.362 s with four workers, three runs each. The project reports 431 matching structures. The timings include file I/O and cover only one data cube.

**Try it** — Group the log by mode and take the medians of total and hdf5 separately. Compare serial and parallel to see how much time still goes to writing the file.

[↑ Gallery](#gallery)

<a name="thumbsim"></a>

## Thumbsim · What does a thumb hide?

[@heavenOSK](https://x.com/heavenOSK/status/2131736096379912689) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131728230638059521/vid/avc1/1564x1080/_gqzVRTRwgyIiQvr.mp4) · [Source and examples](https://github.com/HeavenOSK/thumbsim) · [Video review CLI](https://github.com/HeavenOSK/thumbsim/tree/main/cli)

Replay a one-handed task to check both reach and whether the thumb obscures feedback.

The creator uses Astra to review recordings for visibility problems. The simulator separately estimates thumb reach. These checks catch different issues, and the simulated grip still needs validation with real users.

**Try it** — In First person, check the playback position during step 3 of the music demo. Turn on Reach at step 5 and switch hands or raise the grip to compare access to Close.

[↑ Gallery](#gallery)

<a name="aether-metal"></a>

## Aether · Two million particles

[@ivanfioravanti](https://x.com/ivanfioravanti/status/2131621317094875325) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131607945502740480/vid/avc1/1920x1080/HfzoaIv76jI-qIqs.mp4) · [Source](https://github.com/ivanfioravanti/aether) · [Rebuild prompt](https://github.com/ivanfioravanti/aether/blob/main/PROMPT.md)

Scatter particles with a drag and watch them return to the choreography.

The macOS project uses Swift and Metal for the visuals and synthesizes music in C++ at build time. The post shows an edit. The repository describes the full loop and supplies a prompt for rebuilding it.

**Try it** — On an Apple silicon Mac, pause with Space. Compare dragging with Shift-dragging for repulsion and attraction. Resume and watch how particles rejoin the scene.

[↑ Gallery](#gallery)

<a name="birth-of-a-cloud"></a>

## The Birth of a Cloud

[@xlcchun114zp114](https://x.com/xlcchun114zp114/status/2131687729834647844) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131684906703192064/vid/avc1/1920x1080/mXSbC29vB_VSMQfN.mp4)

A one-minute science short moves from cloud shapes to a raindrop bending a leaf.

The creator reports that Astra wrote generation and rendering code, ran previews in local Blender, and worked on shots, music and rain sounds. The film shows the pacing, while the post leaves individual revisions undocumented.

**Try it** — Mute the film and try to distinguish the five cloud shapes by silhouette. Restore sound and compare the order of impact, leaf motion and rain audio.

[↑ Gallery](#gallery)

<a name="iris-film"></a>

## Iris · From specimen to scatterplot

[@ZhengHaoQVQ](https://x.com/ZhengHaoQVQ/status/2131700578535550997) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131700524433178624/vid/avc1/1280x960/oXCJiDAkuEqmyr42.mp4)

A 24-second short turns a flower into measurements using an exploded view, calipers and a scatterplot.

The creator supplied a storyboard. Astra used Three.js for the flower, Canvas for four-color print registration and code for sound cues. The explanation depends on connecting physical measurements to chart axes.

**Try it** — Pause when the calipers close and identify the dimension being measured. Find it on the scatterplot and check the units and color key.

[↑ Gallery](#gallery)

<a name="audio-table-tennis"></a>

## Table tennis from audio alone

[@YijiaHE1019](https://x.com/YijiaHE1019/status/2131745854919004254) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131745009124978689/vid/avc1/1280x720/RtUEq5M8yZL8jfXi.mp4?tag=14)

Compare an audio-driven reconstruction of a rally with the original match footage side by side.

The creator reports supplying audio alone with web search disabled. Impact sounds can cue timing, but different placements and footwork can share a rhythm. Spatial agreement needs a separate check.

**Try it** — Pick five consecutive hits. Record the timing offsets first, then compare bounce locations and player positions. Look for a beat that matches in time but differs in direction.

[↑ Gallery](#gallery)

<a name="neural-atlas-demo"></a>

## Neural Atlas · A guided tour

[@HassamAbdulGani](https://x.com/HassamAbdulGani/status/2131742631126310952) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131742072390508544/vid/avc1/1920x1080/ZPJBwCF1iaQlByo8.mp4) · [Creator’s site](https://neuralatlas.weightlabs.ai/)

An interactive map of machine learning becomes a guided video walkthrough.

The creator built the site and asked Astra to make the demo video. The original site lets viewers check how clearly the camera communicates a route through the map.

**Try it** — Pick a transition from overview to detail. Try to reach that point on the site using only cues from the video. Note any missing clicks or zoom steps.

[↑ Gallery](#gallery)

<a name="leman-map"></a>

## Lake Geneva · Pixel map portfolio

[@ceddc](https://x.com/ceddc/status/2131723434392707348) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131723090543431680/vid/avc1/1440x720/U7m_sSAiEx3dgEj3.mp4) · [Map](https://ceddc.ch/)

A portfolio header turns the lakeshore into an interactive pixel map.

The author describes a WebGL take on a 16-bit game map and invites visitors to click Nyon. A decorative header that doubles as navigation raises a question about how visitors discover clickable places.

**Try it** — Try to identify interactive locations without hints, then select Nyon. Compare feedback on desktop hover and mobile tap.

[↑ Gallery](#gallery)

<a name="feed-transfer"></a>

## Mechatronics · Feed and transfer

[@lorenics_ceo](https://x.com/lorenics_ceo/status/2131632253126205671) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131632099627286528/vid/avc1/1920x1080/SW4gWoywT8kc1OLf.mp4) · [Simulator](https://mechatronics-sta1.kento-0720.chatgpt.site)

Follow an ejector and conveyor through a simulated feed station in the browser.

The creator used Astra to build a competition simulator. The page checks normal delivery, an empty magazine and a stop during transfer separately. A successful delivery covers only the normal cycle.

**Try it** — Compare a normal cycle with delivery of the last cell in the simulator. Watch when motion stops and how the empty indicator changes.

[↑ Gallery](#gallery)

<a name="trace-point-cloud"></a>

## Trace · Video to point cloud

[@AmirMushich](https://x.com/AmirMushich/status/2131752179845546132) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131728520376209408/vid/avc1/1080x1920/cat6Tshp1qTMfRu0.mp4) · [Web tool](https://amirmushich.com/lab/trace/)

Orbit a video as a point cloud, change scan depth and export a silent clip.

The creator presents a browser tool built with Astra. The depth control changes the apparent spacing of surfaces. The demo provides no calibration for metric scale or geometric error.

**Try it** — Use your own clip with a foreground object crossing the background. Hold the frame and camera fixed while adjusting depth, then rotate sideways to inspect stretched edges and gaps.

[↑ Gallery](#gallery)

<a name="sync-click"></a>

## Which click is in sync?

[@xixi122098](https://x.com/xixi122098/status/2131683856353047017) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131683282094071808/vid/avc1/1080x1350/CXXx0EaEevr2j3k4.mp4) · [Try it first](https://click-check.fresh-finch-6370.chatgpt.site)

Three clips place a click early, on time or late. The author reports two correct judgments by Astra.

Each clip got one attempt in a separate session with audio and video sampled at ten frames per second. The shifts were half a second. Three trials cannot establish a reliable accuracy rate.

**Try it** — Try the blind test first. Watch for the button filling with orange and ignore its outline. Reveal the answer and compare the waveform onset with the first fully orange frame.

[↑ Gallery](#gallery)

<a name="hyde-wasm"></a>

## Hyde · A ball in WebAssembly

[@notf](https://x.com/notf/status/2131681866696835389) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131678279841304577/vid/avc1/864x1080/bleF-2ynFUuqZ1sT.mp4) · [Browser demo](https://hyde-street-ball-lab.notf0208.chatgpt.site/)

A ball rolls downhill through San Francisco with graphics and sound in the browser.

The creator asked Astra for WebAssembly text. The page loads hyde.wasm and uses JavaScript to read pixels and sound samples from its linear memory for Canvas and Web Audio.

**Try it** — Find hyde.wasm in the browser network panel. Compare module size with the entire page transfer, then check when audio starts after interacting with the canvas.

[↑ Gallery](#gallery)

<a name="openshanshui"></a>

## Ink, Then Mountains

[@DerekNee](https://x.com/DerekNee/status/2131346725185175783) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131334357331972096/vid/avc1/2560x1072/mf2bXjkInB9FdycM.mp4) · [Fly through the scene](https://flowith-ai.github.io/OpenShanshui/examples/web/) · [Scene and compositing code](https://github.com/flowith-ai/OpenShanshui) · [Scene data](https://github.com/flowith-ai/OpenShanshui/tree/main/layout)

Fly through an ink landscape, then take the camera off the film’s path.

The team built and rendered the film in Blender, then exported the positions, sizes and appearance times of 570 peaks alongside the camera path in JSON. Three.js reads that layout for playback and free flight. The creator credits both Astra and Claude Code, with paintings from Nano Banana 3.

**Try it** — Press F, fly sideways past a peak and switch styles with 1–4. Look for depth from parallax and details that stay flat on the painted surface.

**Practice prompt by the editors**

> Build a small landscape from my three transparent mountain images. Store peak positions, scales and the camera path in JSON. Let me switch between a guided tour and free flight without changing the current camera position or orientation. Deliver a page I can open locally and explain how to swap the paintings.

[↑ Gallery](#gallery)

<a name="paris-metro"></a>

## Paris Métro

[@Dimillian](https://x.com/Dimillian/status/2131480908460957867) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131296453607690240/vid/avc1/3840x1800/kr6atGJPJoUCX6xQ.mp4) · [Simulator](https://metro-paris-simulator.openai.chatgpt.site/)

Ride as a passenger or take the controls on the same line.

The author reports using persistent mode and live data. The two viewpoints offer a consistency check because the station names, direction and next stop should all describe the same journey. The post gives no feed latency.

**Try it** — Pick two adjacent stops and record their order and direction as a passenger. Check the same segment as a driver. Testing freshness would also require a timestamped operator record.

[↑ Gallery](#gallery)

<a name="mossmere"></a>

## Mossmere

[@emollick](https://x.com/emollick/status/2131471744556802165) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/1280x720/bM-X78jdlu1xZMiz.mp4) · [Play](https://emollick.github.io/mossmere/) · [Current source](https://github.com/emollick/mossmere) · [Replay guide](https://github.com/emollick/mossmere#two-fates-of-willow-house)

Watch a simulated town evolve through residents’ relationships and quests.

The post shows an early build. The later Willow House replay pairs two towns with the same random seed. One gets protection before a raid. Following both towns makes it possible to trace a decision through buildings and residents’ lives.

**Try it** — Open Moments → Sagas → Two fates of Willow House. Drag the divider and find the earliest date with a visible difference. Record damage to the house separately from what residents do next.

[↑ Gallery](#gallery)

<a name="aetheria"></a>

## Aetheria

[@theadnaankhan](https://x.com/theadnaankhan/status/2131524364034056318) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131518199103451136/vid/avc1/1920x1080/LFS2mJauH4Aa9KXk.mp4) · [Source and system requirements](https://github.com/adukhan98/aetheria-mac)

Steer a flock with the pointer, ripple the lake or click the moon to start an eclipse.

The Swift and Metal app can export a choreographed tour. In desktop mode the adaptive renderer slows when a window covers the scene. A smooth export tells us little about frame rate during live interaction.

**Try it** — On Apple silicon with macOS 14 or later, stop the tour and click the moon twice to see whether the second click reverses the eclipse. Compare frame rates with and without a covering window.

[↑ Gallery](#gallery)

<a name="sprite-stacking"></a>

## Pixel sports car

[@dwhitedesign](https://x.com/dwhitedesign/status/2131530777359700018) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131530638335295488/vid/avc1/1920x1080/11wgKwyiU51QbgQh.mp4) · [General slicing tool](https://github.com/danielwh2/sprite-stacking) · [Slicing script](https://github.com/danielwh2/sprite-stacking/blob/main/skills/sprite-stacking/scripts/views_to_slices.py)

Flat pixel slices give a rotating car a sense of volume.

The linked tool keeps voxels consistent with the top, side, front and rear silhouettes, then slices the volume by height. A recess hidden from all four outlines remains ambiguous. The repository provides a general tool for making sprites.

**Try it** — Generate 16 and 36 layers from the same views. Hold the camera pitch fixed and compare the roofline and wheel arches. Which edges improve, and which shapes still need manual work?

[↑ Gallery](#gallery)

<a name="sokoban"></a>

## Sokoban Eval

[@banteg](https://x.com/banteg/status/2131525062448853061) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131525020782383104/vid/avc1/1080x1080/i4s43TusclmN49GX.mp4) · [Rules and scores](https://soko.banteg.xyz/) · [Room replays](https://soko.banteg.xyz/watch/)

Astra cleared 66 rooms in 2 h 49 min 49 s in the keys-only track, according to the results page.

The post mentions screenshots and keys. The rules also specify a text grid, batched inputs, undo and restart. Each model gets one scored attempt. A perfect completion score can hide extensive backtracking.

**Try it** — Replay the penultimate room and count moves, undos and restarts separately. The author reports 321 undos there. Compare runs within the same tool track and report input efficiency alongside completion.

[↑ Gallery](#gallery)

<a name="rose-window"></a>

## Rose Window

[@RezAIT00](https://x.com/RezAIT00/status/2131505461593792514) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131505367381114880/vid/avc1/1080x1350/2yf-HRI5RXzduqLv.mp4) · [Prompt](https://github.com/RezAIT00/agent-demos/blob/main/prompts/rose-window/prompt.md) · [Outputs and limitations](https://github.com/RezAIT00/agent-demos/tree/main/prompts/rose-window) · [Glass shader notes](https://github.com/RezAIT00/agent-demos/blob/main/prompts/rose-window/generations/gpt-6.3-astra-codex/light/glass.md)

A miniature town appears street by street as stained-glass light moves across a cathedral floor.

The glass and the surfaces receiving light sample the same color maps. That makes the projected colors traceable to the panes. The notes describe approximate colors, and the project reports that the opening light comes from the lower lancet windows.

**Try it** — Pause before and after the camera enters the streets. Follow one patch of light and check whether buildings appear as its edge passes. Trace the opening projection back to its window.

[↑ Gallery](#gallery)

<a name="lanternfall"></a>

## Lanternfall

[@RezAIT00](https://x.com/RezAIT00/status/2131537596882825381) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131536406421889024/vid/avc1/1080x1350/f7X2j1Ev3CZVyOpA.mp4) · [Shared contract](https://github.com/RezAIT00/agent-demos/blob/main/prompts/lanternfall/CONTRACT.md) · [Role prompts](https://github.com/RezAIT00/agent-demos/blob/main/prompts/lanternfall/prompt.md) · [Film and build log](https://github.com/RezAIT00/agent-demos/tree/main/prompts/lanternfall)

A 48-second chase takes the camera from planetary rings through a storm and back to orbit.

The team agreed on module interfaces, seeded randomness and a frame determined by time t alone. Scene and camera agents could inspect the same instant independently. The team discarded an earlier build and changed both the prompts and the division of work, so the effect of team size remains unclear.

**Try it** — Fix the seed and quality. Render the frame at 14.433 s directly, then reach it by rendering from the start. Compare the camera position and cloud edges for signs of state carried over from earlier frames.

**Practice prompt by the editors**

> Build a ten-second shot of sunrise at sea. Agree on time units and a seed before implementing camera, ocean and sky modules. Pass the same time parameter to each. Capture the five-second mark by seeking and by playing from the start, then report any differences between the two images.

[↑ Gallery](#gallery)

<a name="audio"></a>

## Counting sounds between words

[@tianren](https://x.com/tianren/status/2131554486267126240) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131553389553074176/vid/avc1/1080x1350/SJJHT1BS8so3A-m4.mp4) · [Audio input guide](https://developers.openai.com/api/docs/guides/audio-understanding/)

Count only the sounds that fall between two spoken words.

The task combines event recognition with timing. An accurate transcript can still omit nonverbal sounds. The post illustrates the task but gives too few trials to estimate reliability.

**Try it** — Record two clips with the same words and total claps. Put two claps between the words in one clip. Move one clap past the second word in the other. Shuffle the clips and check for counts of two and one.

**Practice prompt by the editors**

> Listen to the attached recording. Count claps after the speaker finishes saying “start” and before they begin saying “stop”. List the two word boundaries and each clap time, then give the count inside the interval. Flag uncertain sounds separately.

[↑ Gallery](#gallery)

<a name="astra-film"></a>

## The Astra launch film

[@OpenAI](https://x.com/OpenAI/status/2131466959531442389) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131461993253273600/vid/avc1/1920x1080/1-DO9Bta6hp_8Dem.mp4) · [Announcement](https://openai.com/index/introducing-gpt-6-3-astra/)

A racing car and a title reveal open a moving product demo.

OpenAI credits Astra with making its own film. The post gives no shot-by-shot account of human edits or source assets.

**Try it** — Watch the opening muted and list the claims that depend on narration.

[↑ Gallery](#gallery)

<a name="goal-review"></a>

## A goal in slow detail

[@TheMoustafa_](https://x.com/TheMoustafa_/status/2131471102853722370) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/2160x1080/LLbJheHKu5Jqv2dP.mp4)

Highlights, arrows and narration turn a goal into a defensive breakdown.

The creator supplied the clip and requested player ratings. Perspective can affect the on-screen distance estimates.

**Try it** — Pause before the pass. Follow one defender and check the arrow after the cut.

[↑ Gallery](#gallery)

<a name="sutro-baths"></a>

## Sutro Baths in Blender

[@sharifshameem](https://x.com/sharifshameem/status/2131470229683548483) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/3840x2160/vb9_BpydymmBVX1I.mp4)

A flythrough follows the facade of San Francisco’s Sutro Baths above breaking waves.

The author reports using historical plans and photographs in Blender. Areas outside the archival views remain uncertain.

**Try it** — Align the roofline with a period photo and compare the number and spacing of window bays.

[↑ Gallery](#gallery)

<a name="aftershock"></a>

## Aftershock

[@mattshumer_](https://x.com/mattshumer_/status/2131474253505573013) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/3022x1586/ECSwMM4SeIe6iOCj.mp4) · [Play](https://www.spawn.co/@mattshumer/aftershock) · [Walkthrough](https://www.youtube.com/watch?v=-pgxbOjHsNA)

Buildings break apart above streets and parked cars in a playable city scene.

The creator describes a single prompt and links a playable Spawn build. Changes before publication are undocumented.

**Try it** — Repeat the same action at one spot. Compare fracture lines and where debris settles.

[↑ Gallery](#gallery)

<a name="slopwater"></a>

## Slopwater

[@theo](https://x.com/theo/status/2131472985521607127) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/1920x1080/_X_8zK0qo-8kqpOy.mp4) · [Play](https://games.tslop.org/slopwater/)

Luminous jellyfish float above the seabed in a browser exploration game.

The developer expanded a Fishslop experiment into a playable world that lets visitors change perspective.

**Try it** — Circle one jellyfish and back away. Watch its tentacles cross the reef behind it.

[↑ Gallery](#gallery)

<a name="linea-gt"></a>

## LINEA GT

[@skirano](https://x.com/skirano/status/2131468244158726622) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/1920x1080/mnrflVR_DNvLtxnz.mp4)

Car close-ups give way to several circuits and an in-car view.

The creator reports one prompt and 24 hours in persistent mode. Prompt count leaves the runtime hidden.

**Try it** — Find a camera switch and compare track markers, bend direction and car position.

[↑ Gallery](#gallery)

<a name="crystal-palace"></a>

## London’s Crystal Palace

[@Dimillian](https://x.com/Dimillian/status/2131468152685121921) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/3840x1608/dYgVMHcPYODKeDGC.mp4)

An arched glass facade and long galleries unfold behind a fountain.

The author identifies this as a Blender reconstruction. Its repeating bays make structural continuity easy to inspect.

**Try it** — Track a row of bays beside the arch and compare column spacing across shots.

[↑ Gallery](#gallery)

<a name="arm-demo"></a>

## An ARM demo in 64 KiB

[@0x00B1](https://x.com/0x00B1/status/2131492760255369600) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/1280x720/tWWuEd9G7dle1fpm.mp4)

Black contours rise into hills around a red sun.

The author reports an ARM assembly demo on M5. The stated 64 KiB refers to the program and cannot be verified from the recording.

**Try it** — Step through the clip and mark where the front and rear ridges show parallax.

[↑ Gallery](#gallery)

<a name="little-wing"></a>

## Little Wing guitar study

[@gakonst](https://x.com/gakonst/status/2131513729556815971) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/1920x1080/hXHN6crTBfiZrBbw.mp4)

Timed notes beside a live performance connect the sound to the guitarist’s hands.

The annotations follow one live performance. Studio versions can differ in fingering and ornamentation.

**Try it** — Play a slide at half speed and compare finger position, pitch and annotation timing.

[↑ Gallery](#gallery)

<a name="phone-audio"></a>

## Isolating phone audio

[@nickbaumann_](https://x.com/nickbaumann_/status/2131481862354723192) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131481831237136384/vid/avc1/960x960/kPgCLFWCQJ3_siRN.mp4)

An audio comparison brings a foreground sound out of a noisy phone recording.

The poster credits Astra with isolation and cleanup. Playback level can influence perceived clarity.

**Try it** — Match the foreground levels and listen to the tails and noise during pauses.

[↑ Gallery](#gallery)

<a name="qingming"></a>

## Along the River at Qingming

[@Khazix0918](https://x.com/Khazix0918/status/2131535183144996911) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/1920x1080/X2jIO9WWFS9pwAxa.mp4)

Boats, bridges and figures give depth to a riverside scene inspired by the scroll.

The creator reports about three hours of work. Building scale and placement in this interpretation need comparison with the scroll.

**Try it** — Follow a boat near a bridge and check occlusion order and reflections.

[↑ Gallery](#gallery)

<a name="cat-glass"></a>

## The cat and the glass

[@gabrielchua](https://x.com/gabrielchua/status/2131479019971555620) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131478192741580800/vid/avc1/1920x1080/_TLF3cjm6c29-n6y.mp4)

A cat nudges a glass toward the table edge, linking paw contact, tipping and spilling.

The creator proposed this scene as a motion test. One clip illustrates only a single trial.

**Try it** — Mark first contact, the base leaving the table and the water tilting. Check the order.

[↑ Gallery](#gallery)

<a name="sumo"></a>

## A sumo bout annotated

[@ctgptlb](https://x.com/ctgptlb/status/2131508442670227759) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131507245624279040/vid/avc1/1312x1024/iAOp2QVM5XQnpPCt.mp4)

Commentary and a position diagram accompany a replay of a sumo bout.

The poster says Astra retrieved and edited the bout. The ring boundary offers a reference for checking the overhead diagram.

**Try it** — Pause near the edge and compare the diagram with the wrestlers’ feet.

[↑ Gallery](#gallery)

<a name="ocean-world"></a>

## An ocean ecosystem

[@pter](https://x.com/pter/status/2131511624758669562) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131508721465663488/vid/avc1/1920x1080/yqDuO436H0L32vGv.mp4)

Schools of fish occupy several depths as the camera follows marine life.

The creator describes controllable species and an evolving world. The clip cannot establish population counts or long-term dynamics.

**Try it** — Follow one small school and check its formation as the camera turns.

[↑ Gallery](#gallery)

<a name="glass-ui"></a>

## Two mobile welcome screens

[@jaimintf](https://x.com/jaimintf/status/2131503341771645090) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131503077383618560/vid/avc1/2880x2160/X1OJInTzLgWlNK68.mp4)

Two welcome screens play side by side, exposing differences in type, backgrounds and motion.

The author reports a shared prompt for Fable and Astra. Runtime conditions and repeat counts are unspecified.

**Try it** — Align the first title frames, then compare button legibility and transition length.

[↑ Gallery](#gallery)

<a name="melody-cut"></a>

## Cutting a video to melody

[@romainhuet](https://x.com/romainhuet/status/2131499393945899177) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131494607926202368/vid/avc1/1920x1080/H2nY4nKvcMeq1ylg.mp4)

Piano and string shots alternate across musical phrases.

The demo uses melody as an editing cue. Beats, phrase endings and gestures may coincide.

**Try it** — Mark three phrase endings by ear and compare them with the actual cuts.

[↑ Gallery](#gallery)

<a name="strata"></a>

## Strata · Across scales

[@Dimillian](https://x.com/Dimillian/status/2131474675746083104) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131294591739363328/vid/avc1/2880x1440/kQoR97JgU-D_2RMj.mp4)

A continuous pullback carries the viewer from particles to planets and stars.

The author combines 3D modeling with editing. A smooth transition alone cannot establish physical scale.

**Try it** — Step through a scale transition and locate the last old object and the first new one.

[↑ Gallery](#gallery)

<a name="soda-brand"></a>

## From soda can to storefront

[@gregisenberg](https://x.com/gregisenberg/status/2131501087408407006) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131500757589401600/vid/avc1/1080x1350/jWvMrBBkDOw6ZiE_.mp4)

A fictional soda brand develops from a packaging sketch into a store and multilingual ads.

The brief sets a revenue target for an imaginary product. The demonstration shows design work without sales data.

**Try it** — Pause around 26 seconds and check whether the reported site correction carries into the ads.

[↑ Gallery](#gallery)

<a name="piano-roll"></a>

## Piano roll and original score

[@rvm0n_](https://x.com/rvm0n_/status/2131476626332692831) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131475448202772480/vid/avc1/3840x2160/coyk3h3gkJ52qxC0.mp4) · [Related tool · LumaKeys](https://lumakeys.app)

A falling-note display separates the rhythms of a piano performance.

The creator credits Astra with composition. The display supports timing checks while originality requires separate evidence.

**Try it** — Slow down a chord and compare the key highlights with the bass and treble attacks.

[↑ Gallery](#gallery)

<a name="cpp-styles"></a>

## C++ motion studies

[@petergostev](https://x.com/petergostev/status/2131482853779349679) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/3014x1714/1NpaA7G2yeU83O9x.mp4) · [Source](https://github.com/petergpt/cpp-3d-styles) · [Browse styles](https://cpp-3d-styles.petergostev.chatgpt.site/)

A spherical browser displays motion studies alongside a repository of implementations.

The author curated 630 styles for Astra workflows. Individual examples may have different origins.

**Try it** — Pick a clip, locate its C++ file and change only the camera motion to study framing.

[↑ Gallery](#gallery)

<a name="station-comparison"></a>

## Space station comparison

[@FiniYang](https://x.com/FiniYang/status/2129492154401624361) · 2026-12-06 · [Video](https://video.twimg.com/amplify_video/2129490707928719360/vid/avc1/1280x1568/7aN4kG1G_cBYJHAh.mp4) · [Test index](https://lab.finiyang.com/#navigator-station) · [Demo and prompt](https://atlas.finiyang.com/works/navigator-station/)

Two rotatable stations appear in a split-screen comparison of the same brief.

This pre-release account reports different runtimes and mesh sizes for Astra and Gemini. Budget may affect detail.

**Try it** — At eight seconds, match the component size and assess silhouette and material separately.

[↑ Gallery](#gallery)

<a name="mosslight"></a>

## Mosslight · A forest walk

[@nayuengin](https://x.com/nayuengin/status/2131488846974210187) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131488740619276288/vid/avc1/1280x720/aKZ-l-WmpTFkfUds.mp4) · [Explore](https://nayuengin.github.io/nano-banana-parallax-demo-astra/)

Scrolling carries leaves past a stream and gradually reveals a forest path.

The author paired Astra with Nano Banana 3. Separate stream, bank and leaf assets allow different scroll speeds.

**Try it** — Scroll slowly in both directions. Watch the leaf edges for gaps and compare the starting frame.

[↑ Gallery](#gallery)

<a name="stillwater"></a>

## Stillwater aquarium

[@DeryaTR_](https://x.com/DeryaTR_/status/2131476340490580220) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131475624170590208/vid/avc1/1920x1080/Itw-MKMo4OtzQryi.mp4) · [Play](https://stillwater-aquarium.vercel.app/)

Players arrange a tank, tend fish and raise young in a separate nursery.

The game combines water management and tank decoration, which can be tested independently.

**Try it** — Move one decoration and note water readings. Compare them after a care action.

[↑ Gallery](#gallery)

<a name="tennis"></a>

## Tennis from one camera

[@alexmichael](https://x.com/alexmichael/status/2131470040926912810) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131469996400279552/vid/avc1/1872x1360/7N2gP2lIzxBeDXCX.mp4) · [Model overview](https://openai.com/index/introducing-gpt-6-3-astra/)

A court view shows an estimated 3D trajectory beside the match footage.

The creator used one camera and racket sounds. Audio can locate contact in time while depth remains ambiguous.

**Try it** — Use the court lines to compare one bounce in the footage and reconstruction.

[↑ Gallery](#gallery)

<a name="sky-circuit"></a>

## Astra Boy · Sky Circuit

[@fal](https://x.com/fal/status/2131547952401309803) · 2026-12-12 · [Video](https://video.twimg.com/ext_tw_video/2131547879193837568/pu/vid/avc1/1280x720/k3MboWHZNuwR-G64.mp4?tag=12) · [Play](https://astraboy-sky-circuit.vercel.app/) · [Video](https://www.youtube.com/watch?v=9Po8TjqUbg8)

A chase camera follows a character around a suspended course.

fal credits Codex, fal MCP and Blender across concept art, character modeling, rigging and animation.

**Try it** — Watch foot contact through successive turns and check for sliding.

[↑ Gallery](#gallery)

<a name="playground"></a>

## Playground · Eight web studies

[@nayuengin](https://x.com/nayuengin/status/2131523629599068393) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131523162789806080/vid/avc1/1920x1080/RQI2FIPkcX84vS_F.mp4) · [Explore all eight](https://nayuengin.github.io/astra63-showcase/)

One index opens eight studies including particles, kinetic type, music visualization and a game.

The creator tested eight design briefs and published each interactive result.

**Try it** — Open Flux and Resonance, narrow the window and compare canvas proportions and control positions.

[↑ Gallery](#gallery)

<a name="joka"></a>

## A short film for Joka

[@vista8](https://x.com/vista8/status/2131543626572501395) · 2026-12-12 · [Video](https://video.twimg.com/amplify_video/2131543343398264832/vid/avc1/1920x1080/ALiPBSvzyIVh37zr.mp4) · [Product source](https://github.com/joeseesun/joka) · [Product page](https://joka.qiaomu.ai/)

A short promo shows selected text becoming a shareable poster.

The creator credits Astra for the promo. The linked repository documents the Joka product and may omit the film project.

**Try it** — Recreate one poster in the tool and list steps skipped by the edit.

[↑ Gallery](#gallery)

<a name="typed-page"></a>

## Typed.page · Browser typewriters

[@clairevo](https://x.com/clairevo/status/2131523754757083497) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131523161292480512/vid/avc1/1714x1080/S8WxrCceYyO_MHm5.mp4) · [Open site](https://typed.page)

Paper, lamps and mechanical keys form a writing desk with seasonal scenery.

The developer credits Astra with updates to an existing product, including two typewriters and cloud saving.

**Try it** — Type a short test passage, switch machines and check the cursor and line breaks.

[↑ Gallery](#gallery)

<a name="conway-hall"></a>

## A tour of Conway Hall

[@Psythor](https://x.com/Psythor/status/2131533997901517224) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131533761971953666/vid/avc1/1280x720/Cmp_O_1l4tzAnFac.mp4?tag=14) · [Take a tour](https://toys.jamesomalley.co.uk/conwayhall3d/)

Explore rooms in a London hall by waypoint or on foot.

The author set an hour-long brief. The site labels some details as estimates and includes a floor plan.

**Try it** — Press P for the plan, pick a doorway and use T to check adjoining rooms on foot.

[↑ Gallery](#gallery)

<a name="starfall-vale"></a>

## Starfall Vale

[@rehan_shei](https://x.com/rehan_shei/status/2131525096200437919) · 2026-12-11 · [Video](https://video.twimg.com/amplify_video/2131517370250514432/vid/avc1/1920x1080/j3fzSy83xB5RQSLU.mp4) · [Project and game](https://patch.gg/rehan/starfall-vale)

A windmill, grassy slopes and a glowing portal frame a playable valley.

The creator links a Patch project and reports one prompt. The published build may include later edits.

**Try it** — Circle the windmill using the portal as a landmark and compare near and distant motion.

[↑ Gallery](#gallery)
