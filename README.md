# Multi-Intention Multimodal Classification

Multimodal customer-support intention classification experiments for e-commerce conversations, combining text prompts, screenshot-style image inputs, and supervised fine-tuning launch scripts.

## Project Snapshot
- Task focus: classify customer intent from multi-turn dialogue and uploaded images
- Scenario: e-commerce support workflows such as after-sales issues, logistics, refunds, packaging, and product usage questions
- Assets included: prompt templates, training data, image corpus, and a Swift SFT launcher
- Model workflow: prompt construction -> multimodal supervision data -> LoRA / SFT training

## What Is In This Repository
- `data_fromat.py`: prompt templates and data-formatting logic for text and image classification tasks
- `train.json`: training annotations / formatted supervision data
- `run_sft.sh`: Swift-based supervised fine-tuning launcher
- `images/`: image corpus used by the multimodal task
- `多模态大模型-Qwen-VL原理与实践_38-50.pdf`: supporting reference material

## Training Outline
1. Build formatted multimodal supervision examples
2. Prepare train / validation splits
3. Point `run_sft.sh` to the base model and dataset files
4. Run LoRA-style fine-tuning with Swift on multi-GPU infrastructure

## Notes
This repository was originally uploaded from a nested archive structure. The project files now live at the repository root so the GitHub landing page surfaces the real entry points immediately.