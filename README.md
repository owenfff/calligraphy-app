# 手追 Calligraphy App

手追是一个静态中文书法学习小应用：搜索法帖，进入帖子点选单字，在米字格中查看真实书法字形，并配有水墨背景与轻雨氛围。

## Features

- 多书家、多法帖检索：王羲之、颜真卿、欧阳询、怀素、张旭、柳公权、赵孟頫等。
- 法帖详情页：查看整帖原图，支持缩放与拖拽。
- 单字临摹页：从本地真实书法单字图库中匹配当前字形。
- 水墨风首页：真实书法字形背景、宣纸纹理、多层动态细雨。
- 真实小雨音频：用户交互后淡入循环播放，避免浏览器自动播放限制。

## Quick Start

This is a static app. From the project root:

```bash
python3 -m http.server 8123
```

Then open:

```text
http://127.0.0.1:8123/
```

## Local Character Dataset

The full local character image dataset is intentionally not committed because it is large. The app expects a local manifest at:

```text
data/characters.local.json
```

To build it, download and unzip `zhuojg/chinese-calligraphy-dataset`, then run:

```bash
python3 scripts/build_manifest.py \
  --zhuojg-root vendor/zhuojg/extracted/chinese-calligraphy-dataset/chinese-calligraphy-dataset
```

The generated manifest points to local images under `vendor/`. Without this local dataset, the app still opens, but single-character glyph matching and background glyph assets will be incomplete.

## Data And Asset Credits

- Character dataset: [zhuojg/chinese-calligraphy-dataset](https://github.com/zhuojg/chinese-calligraphy-dataset), listed as Apache-2.0 in `data/datasets.json`.
- Classical post images: Wikimedia Commons public domain / open media links embedded in `index.html`.
- Rain audio: [OpenGameArt Rain loopable](https://opengameart.org/content/rain-loopable), CC0.

Please review upstream dataset and image licenses before redistributing derived datasets or using the app commercially.

## Project Structure

```text
index.html                  # Main static app
assets/                     # Lightweight visual/audio assets
data/datasets.json          # Dataset source notes
data/characters.local.sample.json
scripts/build_manifest.py   # Local dataset manifest builder
```

## License

Code in this repository is released under the MIT License. Third-party datasets and media keep their own licenses.

