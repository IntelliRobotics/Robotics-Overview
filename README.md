# Robotics-Overview

## 给读者 · For people

[中文阅读](https://intellirobotics.github.io/Robotics-Overview/) · [Read in English](https://intellirobotics.github.io/Robotics-Overview/en/)

从小车送水开始，按顺序读 12 课。点击带虚线的术语查看解释，先回答问题再展开思路。第八课可以拖动滑块，比较每次走剩余距离的一半、全部和两倍时的停车位置。复制框只把提问放入剪贴板，由你选择是否粘贴到 AI 对话里。

Follow a water delivery cart through twelve lessons. Tap an underlined term, predict an outcome and reveal the reasoning. Try the slider in lesson eight. Copy a prompt into an AI chat of your choice. The site does not send the question for you.

本项目根据《机器人知识体系与学科地图》A–L 系统改写，保留能量、力、信息、控制、验证五条线索。示例数字用于教学。原文的进阶目录和课程书目未逐条翻译。

To preview locally, use Python 3.12 and run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory site
```

Open [localhost](http://localhost:8000/). Pushes to main rebuild the [Zensical](https://github.com/zensical/zensical) site on GitHub Pages.

## 给 AI · For AI agents

请先阅读 [AGENT.md](AGENT.md)。Read [AGENT.md](AGENT.md) before editing.
