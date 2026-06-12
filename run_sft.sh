# model_path="/huggingface.co/THUDM/glm-4v-9b"
model_path="模型路径"
_path="train_rider_swift_format_new.jsonl" # 训练数据集路径
val_path="test_rider_swift_format_new.jsonl" # 验证数据集路径
out_path="输出路径" # 输出路径
MAX_PIXELS=602112 CUDA_VISIBLE_DEVICES=2,3,4,5,6,7 NPROC_PER_NODE=6 \
swift sft \
    --model ${model_path} \
    --dataset ${data_path} \
    --val_dataset ${val_path} \
    --num_train_epochs 4 \
    --save_only_model true \
    --save_total_limit 2 \
    --per_device_train_batch_size 2 \
    --per_device_eval_batch_size 2 \
    --train_type lora \
    --learning_rate 1e-4 \
    --lora_rank 8 \
    --lora_alpha 32 \
    --output_dir ${out_path} \
    --freeze_vit true \
    --deepspeed zero3 