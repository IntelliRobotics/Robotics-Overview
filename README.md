# Robotics-Overview · 机器人入门

## 给读者 · For people

**让一辆小车走一米，停在标线上。它怎么知道自己到了？**

从这个问题出发，七节课带你走过测量、判断、选路、修正、执行和检查。用浏览器就能做实验，不需要买硬件，也不用先学编程。

**Ask a rover to travel one metre. How does it know when to stop?** Follow a single trip through seven lessons. A browser is enough for the experiments. You can start without hardware or programming experience.

| 从哪里开始 | 中文 | English |
| --- | --- | --- |
| 第一次来 · Start here | [第一课](https://intellirobotics.github.io/Robotics-Overview/learn/mission/) | [First lesson](https://intellirobotics.github.io/Robotics-Overview/en/learn/mission/) |
| 先看全貌 · Overview | [学科地图](https://intellirobotics.github.io/Robotics-Overview/map/) | [Subject map](https://intellirobotics.github.io/Robotics-Overview/en/map/) |
| 改数字看结果 · Try it | [互动实验](https://intellirobotics.github.io/Robotics-Overview/labs/) | [Interactive lab](https://intellirobotics.github.io/Robotics-Overview/en/labs/) |
| 查陌生的词 · Look up a term | [概念词典](https://intellirobotics.github.io/Robotics-Overview/glossary/) | [Glossary](https://intellirobotics.github.io/Robotics-Overview/en/glossary/) |
| 找大学与战队练习 · Keep learning | [拓展阅读](https://intellirobotics.github.io/Robotics-Overview/resources/) | [Further reading](https://intellirobotics.github.io/Robotics-Overview/en/resources/) |

[中文首页](https://intellirobotics.github.io/Robotics-Overview/) · [English home](https://intellirobotics.github.io/Robotics-Overview/en/) · [中文整机图](https://intellirobotics.github.io/Robotics-Overview/atlas/framework.svg) · [English diagram](https://intellirobotics.github.io/Robotics-Overview/en/atlas/framework.svg)

### 边读边试 · While reading

- 点首页小车的四处标注或正文虚线词，看解释和实例。按 `Esc` 返回。按 `/` 搜索两种语言的词条。
- 每一课都有自测和提问框。先自己想，再展开答案。点 **复制提问**，自行粘贴到 AI 对话中。网站不会向 AI 服务发送内容。
- 在[互动实验](https://intellirobotics.github.io/Robotics-Overview/labs/)里，拖动滑块后，**解释当前结果**会把你的数字写进提问框。选 **换一道练习** 可以试一道新题。
- 标记已读后，首页会带你回到还没读的课。记录只保存在当前浏览器。切换中英文时保留章节和小节。
- Select a rover label or dotted word for an explanation. Press `Esc` to return, or `/` to search. Try a self-check before opening its answer.
- Move a slider in the [lab](https://intellirobotics.github.io/Robotics-Overview/en/labs/). **My result** includes your values in the prompt. Choose **Practice question** for a fresh problem.
- **Copy prompt** puts the question on your clipboard. Paste it into an AI chat of your choice. The site does not contact an AI service. Reading progress stays in this browser across both languages.

### 内容与本地运行 · Sources and local preview

本指南根据《机器人知识体系与学科地图》（ERIC / ROBOTICS，27 页）重新编写，保留 A–L 十二个系统和原文的二级讲解标题编号。原文提到的 Excel 逐点索引没有随文提供。[资料页](https://intellirobotics.github.io/Robotics-Overview/resources/#reading)列出十套导读，各系统另附选读。练习数据用于理解简化模型。

The guide follows the twelve systems and section codes of the 27-page source. Its separate spreadsheet is outside this edition. The [reading list](https://intellirobotics.github.io/Robotics-Overview/en/resources/#reading) links to ten original teaching resources. Calculations illustrate simplified models.

使用 Python 3.12 和 [Zensical](https://github.com/zensical/zensical) 生成两种语言的静态页面。建议在虚拟环境中运行。Use a Python 3.12 virtual environment to build and preview both editions.

```sh
python -m pip install -r requirements.txt
python build.py
python tests/verify.py
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

打开 [本地中文站](http://127.0.0.1:8000/) 或 [local English site](http://127.0.0.1:8000/en/)。推送到 `main` 后，[GitHub Actions](https://github.com/IntelliRobotics/Robotics-Overview/actions/workflows/pages.yml) 会在构建和检查通过后发布到 GitHub Pages。The workflow publishes the verified site on pushes to `main`.

## 给 AI · For AI agents

请先阅读 [AGENT.md](AGENT.md)。Read [AGENT.md](AGENT.md) before making changes.
