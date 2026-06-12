# Multi-Intention Multimodal Classification

<p align="right">
  <a href="#english">English</a> | <a href="#chinese">中文</a>
</p>

<a id="english"></a>
<details open>
<summary><strong>English</strong></summary>

## Overview
Multimodal customer-support intention classification experiments for e-commerce conversations, combining text prompts, screenshot-style image inputs, and supervised fine-tuning launch scripts.

## Highlights
- Targets customer-support intent classification from multi-turn dialogue and uploaded images.
- Covers e-commerce service scenarios such as after-sales issues, logistics, refunds, packaging, and product usage questions.
- Includes prompt templates, training data, an image corpus, and a Swift SFT launcher.
- Follows a workflow of prompt construction -> multimodal supervision data -> LoRA / SFT training.

## Repository Layout
- `data_fromat.py`: prompt templates and data-formatting logic for text and image classification.
- `train.json`: training annotations and formatted supervision data.
- `run_sft.sh`: Swift-based supervised fine-tuning launcher.
- `images/`: image corpus used by the multimodal task.
- `多模态大模型-Qwen-VL原理与实践_38-50.pdf`: supporting reference material.

## Getting Started
1. Build formatted multimodal supervision examples.
2. Prepare train / validation splits.
3. Point `run_sft.sh` to the base model and dataset files.
4. Run LoRA-style fine-tuning with Swift on multi-GPU infrastructure.

</details>

<a id="chinese"></a>
<details>
<summary><strong>中文</strong></summary>

## 项目简介
这是一个面向电商客服对话的多模态意图分类实验仓库，结合文本提示、截图类图像输入，以及监督微调启动脚本。

## 项目亮点
- 面向多轮对话和用户上传图片的客服意图分类任务。
- 覆盖售后、物流、退款、包装差异、商品使用等电商服务场景。
- 包含提示模板、训练数据、图像语料以及 Swift SFT 启动脚本。
- 整体流程为：提示构造 -> 多模态监督数据 -> LoRA / SFT 训练。

## 仓库结构
- `data_fromat.py`：文本与图像分类的提示模板与数据格式化逻辑。
- `train.json`：训练标注与格式化后的监督数据。
- `run_sft.sh`：基于 Swift 的监督微调启动脚本。
- `images/`：多模态任务使用的图像语料。
- `多模态大模型-Qwen-VL原理与实践_38-50.pdf`：配套参考资料。

## 快速开始
1. 先构造格式化的多模态监督样本。
2. 准备训练 / 验证划分。
3. 在 `run_sft.sh` 中指定基础模型和数据路径。
4. 使用 Swift 在多 GPU 环境上运行 LoRA 风格微调。

</details>