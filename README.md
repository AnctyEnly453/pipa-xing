# 琵琶行 · 江上相逢

《琵琶行》全曲最终版的源码和构建资源。成片为 1920 × 864、60 fps，时长 5 分 35.150 秒。画面由 Python 和 GLSL 渲染，涵盖场景建模、水面、灯光、人物表演、运镜、字幕和封面。

## 构建全片

需要 Windows、Python 3.11、支持 OpenGL 3.3 和 NVIDIA NVENC 的显卡与驱动，以及带有 `h264_nvenc` 编码器和 `scale_cuda` 滤镜的 FFmpeg。`ffmpeg` 和 `ffprobe` 均需位于 `PATH`。字幕和片头使用系统字体 `STKaiti.TTF`、`STXINGKA.TTF`、`STLITI.TTF` 和 `simkai.ttf`。

在项目根目录执行以下命令。

```powershell
python -m pip install -r river-film/requirements.txt
python -X utf8 river-film/last-string/build.py
```

构建从随附网格、贴图、音轨和渲染脚本生成全部画面片段。完整音乐和拟音在剪辑后统一混合，保留原来的音乐时序和 19 个章节。结果写到 `river-film/last-string/`，包括 `琵琶行-江上相逢-高清全曲.mp4`、`琵琶行-江上相逢-全曲预览.mp4` 和 `琵琶行-良久立至青衫湿.mp4`。

渲染共 20,109 帧，耗时取决于显卡。中间数据生成在各段的 `work/`。构建中断时可加 `--resume` 重用已生成且帧数和格式正确的画面片段。修改源代码后直接运行构建命令可重新渲染全部画面。

## 工程入口

| 文件 | 用途 |
| --- | --- |
| `river-film/last-string/film.py` | 渲染最终版的新尾段。 |
| `river-film/last-string/assembly.py` | 定义全曲画面剪辑点和章节，合成主版与预览版。 |
| `river-film/last-string/soundtrack.py` | 在连续的录音上叠加各段拟音和尾段音效。 |
| `river-film/last-string/build.py` | 从随附素材渲染每个画面段，生成全曲、预览和尾段。 |
| `river-film/last-string/cover/` | 封面渲染脚本和最终封面。 |

`river-cut`、`glance-study`、`two-voices`、`after-echo`、`capital-days`、`unspoken` 和 `two-cups` 提供最终成片使用的画面或拟音。`annual-feast`、`held-rain`、`portrait-study` 以及保留的 `work/` 脚本为这些段落提供素材生成和处理代码。部分制作脚本会就地修改 Python 或 GLSL 文件，整理时保留了原有目录关系和脚本内容。

最终成片的可选核验脚本还使用 OpenCV。部分制作辅助脚本另需 Demucs、PyTorch 或 Requests。

## 许可和素材来源

项目原创代码以 MIT 发布，版权署名为项目贡献者。[MIT 许可证](LICENSE)

随附录音为平行世界工作室发布的《琵琶行》，原诗白居易，作曲及编曲徒有琴，演唱奇然、沈谧仁。`river-film/last-string/assets/voice.m4a` 是最终版使用的录音，项目也附有混音所需的伴奏分轨和拟音。录音及其分轨的权利归各自权利人。[原发布页](https://www.bilibili.com/video/BV1Sx41127xE/)

人物解剖网格和基础材质使用 MakeHuman 的 CC0 系统资产。各段 `assets/anatomy/NOTICE.txt` 保留原有出处，宾客贴图取自同一资产包的 `young_asian_male`。第三方依赖按各自许可使用。[MakeHuman 系统资产清单](https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html)
