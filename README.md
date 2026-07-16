# 当代大学生睡眠状况数据可视化

基于 53 份大学生睡眠质量与生活方式调查问卷汇总结果，使用 Python、NumPy 与 Matplotlib 制作的一组统一风格数据故事图表。

![图表总览](output/sleep_story_suite/sleep_story_suite_overview.png)

## 核心数据故事

- **睡眠三层剖面**：玫瑰图、53 人点阵与环形图共同回答“睡得多晚、多久、好不好”。
- **自报表现比较**：统一分母的排序条形图，用 50% 参考线识别最普遍的现象。
- **手机行为复合矩阵**：五档回答热力矩阵，同时保留平均分与“经常＋总是”比例。
- **睡眠的日间影响**：100% 堆叠条形图保留完整频率结构，哑铃图比较覆盖面与频率强度。
- **生活方式地图**：运动天数热力矩阵结合咖啡因时间、原因的多选条形图。

这些图不是把若干数字简单排在一起：每一种编码都承担比较比例、分布、频率或多维回答结构的任务。每张图的代码也位于独立文件中，便于单独阅读、修改和通过 Jupyter 预览。

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/generate_sleep_story_suite.py
```

生成后的 5 张透明背景高清 PNG 与透明总览图位于 `output/sleep_story_suite/`；蓝紫色图形与文字适合重新排布在白色版面上。

如需生成参考 `03B` 的冷紫—珊瑚粉双色版本，可运行：

```bash
python3 scripts/generate_sleep_chart_suite_duotone.py
```

该命令不会覆盖原版；13 张单图与透明总览图会输出到 `output/sleep_chart_suite_duotone/`。双色主题使用冷紫 `#6557C7`、中性浅灰粉 `#F4EFF1` 与珊瑚粉 `#EF667A`，并根据色块亮度自动切换内部文字颜色。

五张复合故事图、03B 冷暖矩阵及其 2×3 总览也可生成同一配色的独立版本：

```bash
python3 scripts/generate_sleep_story_suite_duotone.py
```

共 6 张单图与透明总览图会输出到 `output/sleep_story_suite_duotone/`，不会覆盖 `output/sleep_story_suite/`。

## 在 VS Code / Jupyter 中预览

1. 安装 VS Code 的 Python 与 Jupyter 扩展。
2. 打开 `scripts/story_charts/` 中任意一个 `chart_*.py` 文件。
3. 点击文件顶部 `# %%` 上方的 **Run Cell**。
4. 图表会显示在 Jupyter 交互窗口中，同时保存为高清 PNG。

## 项目结构

```text
data/                           聚合问卷报告
output/sleep_story_suite/       5 张复合图与总览图
output/sleep_story_suite_duotone/  6 张 03B 双色复合图与总览图
scripts/story_charts/           每张复合图一个 Python 文件
scripts/generate_sleep_story_suite.py
scripts/generate_sleep_story_suite_duotone.py
output/sleep_chart_suite/       13 张拆分图（透明背景）与总览图
output/sleep_chart_suite_duotone/  13 张 03B 双色拆分图与总览图
scripts/sleep_charts/           早期拆分图代码
scripts/generate_sleep_chart_suite_duotone.py
requirements.txt
```

## 数据说明

- 有效样本量：`n=53`
- 咖啡因相关题目仅统计饮用者：`n=40`
- 咖啡因饮用时间和原因属于多选题，比例之和可以超过 100%
- 仓库包含的是问卷平台导出的汇总报告，不包含逐位受访者的原始记录
- 图表描述本次受访样本，不代表所有大学生，也不用于推断因果关系
- 由于没有个体交叉表或真实流向数据，汇总流图只比较左右两侧总体人数，不表达逐人流向或因果关系
