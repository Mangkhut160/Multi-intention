import os
import json
import random
import re
from tqdm import tqdm

# ================== 模板定义 ==================
NEW_TEMPLATE = '''
作为一名资深电商客服专家，你的任务是根据用户与客服之间的多轮对话，精准判断用户的意图，并从给定的分类标签中选择与之匹配的标签。

### 分类标签及详细说明
1. **反馈密封性不好**：买家反馈商品密封性差，存在渗漏问题。
2. **是否好用**：买家就商品的使用体验、实用性等方面进行询问。
3. **是否会生锈**：针对商品是否会生锈这一特性展开咨询。
4. **排水方式**：适用于洗衣机、热水器等产品，询问其排水的具体方式。
5. **包装区别**：对不同商品包装之间的差异进行咨询。
6. **发货数量**：咨询下单后商品的发货数量。
7. **反馈用后症状**：买家反馈使用商品后，身体出现的反应情况。
8. **商品材质**：涉及商品主体、配件以及填充物等具体材质的询问。
9. **功效功能**：咨询商品所具备的功效和功能。
10. **是否易褪色**：询问商品在使用过程中是否容易出现褪色现象。
11. **适用季节**：针对商品适合在哪些季节使用进行咨询。
12. **能否调光**：咨询商品的光源、灯光、光线或亮度是否可以调节。
13. **版本款型区别**：询问不同版本、型号、款式、类型、套装、组合之间的区别，不包含商品数量、重量、尺寸等方面的差异。
14. **单品推荐**：消费者请求推荐某类或某个商品，并非针对具体SKU（库存保有单位）。
15. **用法用量**：咨询商品的使用方法、步骤、顺序，包括但不限于用量、使用时间、使用部位等。
16. **控制方式**：询问商品的控制方法，例如能否通过手机、电脑等设备进行控制。
17. **上市时间**：咨询商品的上市日期。
18. **商品规格**：咨询商品的数量、重量、含量、容量等规格参数。
19. **信号情况**：针对手机使用时的信号状况进行咨询，以及信号不佳时的解决办法。
20. **养护方法**：询问商品的日常保养、维护方法。
21. **套装推荐**：消费者希望获得关于套装产品的推荐。
22. **何时上货**：咨询商品的补货时间或重新上架时间。
23. **气泡**：咨询贴膜过程中避免产生气泡以及去除气泡的方法。

### 任务要求
请严格依据对话内容，仅输出分类标签结果，不需要任何多余的解释或说明。

### 用户与客服的对话
<用户与客服的对话 START>
'''

TEMPLATE_IMAGE_TASK = '''
作为一名资深电商客服专家，你的任务是解读消费者上传的软件截图或实物拍摄图。请对消费者上传的这张图片进行分类。

### 分类标签及详细说明
1. **实物拍摄(含售后)**：用户通过相机实拍的照片，涵盖售后相关照片（如商品损坏、缺失、与描述不符等情况）以及其他相机实拍图。
2. **商品分类选项**：展示商品颜色、规格等选项的图片。
3. **商品头图**：商品首页所展示的大图。
4. **商品详情页截图**：截取商品详情页任意部分的图片。
5. **下单过程中出现异常（显示购买失败浮窗）**：下单时出现异常且显示购买失败浮窗的截图。
6. **订单详情页面**：完整呈现订单信息的页面截图。
7. **支付页面**：包含支付方式选择或支付成功等信息的页面截图。
8. **消费者与客服聊天页面**：消费者与客服沟通的聊天页面截图。
9. **评论区截图页面**：淘宝 APP 或其他 APP 内评论区的截图。
10. **物流页面 - 物流列表页面**：呈现两条及以上物流信息的页面截图。
11. **物流页面 - 物流跟踪页面**：展示物流运输路径的页面截图。
12. **物流页面 - 物流异常页面**：包含物流异常信息的页面截图。
13. **退款页面**：含有退款相关信息的页面截图。
14. **退货页面**：含有退货相关信息的页面截图。
15. **换货页面**：含有换货相关信息的页面截图。
16. **购物车页面**：淘宝购物车的列表图或金额计算图。
17. **店铺页面**：店铺首页的截图。
18. **活动页面**：各类活动的截图。
19. **优惠券领取页面**：店铺首页或活动页中领取优惠券的相关截图。
20. **账单/账户页面**：包含交易明细列表、资产列表、卡券红包列表等信息的页面截图。
21. **个人信息页面**：展示个人信息的页面截图。
22. **投诉举报页面**：投诉或举报相关页面的截图。
23. **平台介入页面**：平台客服介入处理的页面截图。
24. **外部 APP 截图**：除淘宝、菜鸟 APP 之外的各类 APP 截图，例如京东、拼多多，以及短信、手机系统截图等。
25. **其他类别图片**：难以明确归类的其他图片。 

### 任务要求
仅输出分类标签结果，不需要任何多余的解释或说明。
'''

END_WORDS = '\n<用户与客服的对话 END>'

# ================== 工具函数 ==================
def extract_content(text):
    """提取<用户与客服的对话 START>和<用户与客服的对话 END>之间的内容"""
    pattern = r'<用户与客服的对话 START>(.*?)<用户与客服的对话 END>'
    match = re.search(pattern, text, re.DOTALL)
    return match.group(1) if match else None

def extract_text_before(text):
    """提取'你是一个电商领域识图专家'之前的内容"""
    end_index = text.rfind('你是一个电商领域识图专家')
    return text[:end_index] if end_index != -1 else None

def save_data(data, name, image_base_dir="datasets/images", output_dir="new_ms_split"):
    """处理并保存数据为jsonl文件"""
    os.makedirs(output_dir, exist_ok=True)
    processed_data = []
    for item in tqdm(data, desc=f"Processing {name}"):
        new_item = {
            'id': item['id'],
            'response': item['output'],
            'images': [os.path.join(image_base_dir, img) for img in item.get('image', [])]
        }
        query = item.get('instruction', '')
        if query.startswith("Picture"):
            # 场景分类
            result = extract_text_before(query)
            new_item['query'] = (result or "") + TEMPLATE_IMAGE_TASK
        else:
            # 意图识别
            result = extract_content(query)
            new_item['query'] = NEW_TEMPLATE + (result or "") + END_WORDS
        processed_data.append(new_item)

    output_path = os.path.join(output_dir, f"{name}.jsonl")
    if os.path.exists(output_path):
        os.remove(output_path)
        print(f"Removed existing file: {output_path}")
    print(f"{name} 数据集长度：{len(processed_data)}")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(processed_data, f, indent=4, ensure_ascii=False)
        print(f"--add image path success--: {output_path}")
    return processed_data

# ================== 主流程 ==================
def main():
    # 读取原始数据
    with open("train.json", "r", encoding="utf-8") as file:
        all_data = json.load(file)

    random.shuffle(all_data)
    train_data = all_data[:900]
    val_data = all_data[900:]

    # 处理并保存训练和验证集
    train_processed = save_data(train_data, 'train_swift')
    val_processed = save_data(val_data, 'val_swift')

    # 合并所有数据并保存
    all_processed = train_processed + val_processed
    all_path = "./all_swift.jsonl"
    if os.path.exists(all_path):
        os.remove(all_path)
        print(f"Removed existing file: {all_path}")
    print(f"all 数据集长度：{len(all_processed)}")
    with open(all_path, "w", encoding="utf-8") as f:
        json.dump(all_processed, f, indent=4, ensure_ascii=False)
        print("--add image path success--: all_swift.jsonl")

if __name__ == "__main__":
    main()