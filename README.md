# Calorie Deficit Coach Skill

一个面向久坐、没有时间运动或不希望依赖运动减肥的热量缺口管理 Skill。它通过估算每日能量消耗、设置可持续的食物热量缺口、规划饮食和推荐附近餐食，帮助成年用户进行长期体重管理。

它支持以下完整流程：

`个人资料 → BMI / RMR / TDEE 估算 → 目标可行性判断 → 热量目标 → 1/3/7 天饮食计划 → 附近餐食 → 每周复盘`

## 主要功能

- 根据年龄、性别、身高、体重和活动水平估算 BMI、RMR 与 TDEE。
- 自动识别过快或不合理的目标日期，并给出更安全的预计日期。
- 生成 1 天、3 天或 7 天饮食计划，包括分量、热量和三大营养素。
- 分析食物照片、菜单、外卖截图、营养标签和饮食记录。
- 根据用户位置搜索附近餐厅、便利店、超市即食食品和简单食谱。
- 每 7 天跟踪体重趋势，并判断是否需要调整计划。
- 不强制运动，只提供散步、站立等可选的低门槛活动建议。

## 安全设计

- 仅面向 18 岁及以上成年人。
- 当前 BMI 或目标 BMI 低于 18.5 时，不继续制定减重计划。
- 孕期、哺乳期、进食障碍、严重疾病、特殊用药或需要临床饮食管理时，不提供个性化热量缺口。
- 不建议低于通用安全下限的摄入量，也不使用极端节食、惩罚性运动或快速补偿。
- 所有热量、宏量营养素和目标日期均为估算，不构成医疗建议或结果保证。

## 使用示例

```text
帮我制定一个基本不运动的减肥计划。
我在 NTU 附近，帮我找适合热量缺口计划的餐厅和食物。
根据这张食物照片估算热量，并告诉我今天还可以吃多少。
帮我做一个未来 7 天的饮食计划。
这是我这周的新体重，帮我更新进度和目标日期。
```

## 仓库结构

```text
calorie-deficit-coach-skill/
├── README.md
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── icon.svg
├── references/
│   ├── food-and-local-search.md
│   └── safety-and-method.md
└── scripts/
    └── calculate_plan.py
```

## 计算方式

计算脚本使用 Mifflin–St Jeor 公式估算静息能量消耗，再结合活动系数估算每日总能量消耗。目标日期采用明确标注的静态近似进行初步判断，同时提醒真实减重过程会受到代谢适应和正常体重波动影响。

## 维护方式

- 修改核心对话流程、语气和功能：编辑 `SKILL.md`。
- 修改安全规则或热量计算解释：编辑 `references/safety-and-method.md`。
- 修改食物估算和附近餐厅推荐规则：编辑 `references/food-and-local-search.md`。
- 修改确定性的计算逻辑：编辑并测试 `scripts/calculate_plan.py`。
- 修改 ChatGPT Skill 显示信息：编辑 `agents/openai.yaml`。

建议每次调整后测试：正常减重目标、过快目标、低 BMI 目标、未成年人输入、食物照片、无官方营养数据的餐厅菜品，以及连续数周的体重更新。

## 参考依据

- [CDC: Steps for Losing Weight](https://www.cdc.gov/healthy-weight-growth/losing-weight/)
- [NIDDK Body Weight Planner](https://www.niddk.nih.gov/health-information/weight-management/body-weight-planner)
- [Mifflin–St Jeor equation study](https://pubmed.ncbi.nlm.nih.gov/2305711/)
- [NHS Adult BMI Tool](https://www.nhs.uk/health-assessment-tools/calculate-your-body-mass-index/calculate-bmi-for-adults)

## 说明

本 Skill 用于一般性教育与自我管理，不能替代医生、注册营养师或其他专业医疗人员的评估和建议。
