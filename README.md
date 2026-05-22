# 🐱 Desktop Pet — AI-Native 桌面伴侣

> 用 AI 编程助手（deepseek-tui）从零构建的跨版本桌面宠物应用

<p align="center">
  <img src="gifs/idle_blink.gif" width="120" />
  <img src="gifs/coding.gif" width="120" />
  <img src="gifs/bug_fix.gif" width="120" />
  <img src="gifs/celebrate.gif" width="120" />
  <img src="gifs/error_shrug.gif" width="120" />
  <img src="gifs/supervise.gif" width="120" />
</p>

## ✨ 功能

- **9 种动画状态**：待机眨眼、敲代码、修Bug、报错摊手、加载等待、完成庆祝、偷看屏幕、困倦睡觉、监督工作
- **Colorkey 透明通道**：纯绿色背景通过 tkinter `-transparentcolor` 实现桌面级透明效果
- **交互操作**：鼠标拖拽移动、右键菜单快捷切换动作
- **智能状态机**：每个动作随机循环 3-7 次后自动切换，55% 概率回归待机状态
- **独立分发**：PyInstaller 打包为单文件 .exe，无需 Python 环境

## 🛠 技术栈

| 层级 | 技术 |
|------|------|
| GUI 框架 | tkinter |
| 图像处理 | Pillow (PIL) |
| 透明方案 | Colorkey (#00FF00) |
| 打包分发 | PyInstaller |
| 开发范式 | **AI-Native**（deepseek-tui 辅助生成全部代码） |

## 🚀 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/awei321/desktop-pet.git
cd desktop-pet

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行
python desktop_pet.py
```

## 📦 下载

> 下载 .exe 直接运行：[Releases 页面](https://github.com/awei321/desktop-pet/releases)

## 🤖 AI-Native 开发历程

本项目是从零开始、**完全使用 AI 编程助手 deepseek-tui 辅助生成**的实践产物：

| 版本 | 迭代内容 | 耗时 |
|------|----------|------|
| v1-v3 | 基础框架：tkinter 窗口 + 帧动画引擎 | 2h |
| v4-v5 | 绿色背景 + Colorkey 透明通道 | 1.5h |
| v6 | 帧对齐：统一尺寸 + 居中渲染 | 1h |
| v7-v8 | 动作状态机 + 随机切换逻辑 | 2h |
| v9 | 交互：拖拽移动 + 右键菜单 | 1h |

> 总计 9 个版本迭代，从 idea 到可运行 .exe 约 8 小时，代码量 ~200 行。

## 📁 项目结构

```
desktop-pet/
├── desktop_pet.py      # 主程序（~200行）
├── frames/             # 动画帧素材
│   ├── idle_blink/     # 9 帧 × 9 动作
│   ├── coding/
│   ├── bug_fix/
│   ├── celebrate/
│   ├── error_shrug/
│   ├── loading/
│   ├── peek/
│   ├── sleep/
│   └── supervise/
├── gifs/               # 预览动图
├── requirements.txt
└── README.md
```

## 📄 License

MIT
