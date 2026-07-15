# 当代大学生睡眠状况数据可视化

基于 53 份大学生睡眠质量与生活方式调查问卷汇总结果，使用 Python、NumPy 与 Matplotlib 制作的一组统一风格数据图表。

![图表总览](output/sleep_chart_suite/sleep_chart_suite_overview.jpg)

## 图表内容

- 样本构成概览
- 上床时间玫瑰图
- 睡眠时长点阵图
- 睡眠质量发散条形图
- 睡眠问题的日间影响
- 手机使用关键指标
- 手机行为平均分排序
- 学业压力李克特图
- 身体活动频率分布
- 咖啡因饮用时间与原因
- 手机行为响应热力矩阵

每张图的代码均位于独立文件中，便于单独阅读、修改和通过 Jupyter 预览。

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/generate_sleep_chart_suite.py
```

生成后的图片位于 `output/sleep_chart_suite/`。

如果希望运行时逐张显示图表：

```bash
python3 scripts/generate_sleep_chart_suite.py --preview
```

## 在 VS Code / Jupyter 中预览

1. 安装 VS Code 的 Python 与 Jupyter 扩展。
2. 打开 `scripts/sleep_charts/` 中任意一个 `chart_*.py` 文件。
3. 点击文件顶部 `# %%` 上方的 **Run Cell**。
4. 图表会显示在 Jupyter 交互窗口中，同时保存为高清 PNG。

## 项目结构

```text
data/                         聚合问卷报告
output/sleep_chart_suite/     已生成的高清图表
scripts/sleep_charts/         每张图一个 Python 文件
scripts/generate_sleep_chart_suite.py
requirements.txt
```

## 数据说明

- 有效样本量：`n=53`
- 咖啡因相关题目仅统计饮用者：`n=40`
- 咖啡因饮用时间和原因属于多选题，比例之和可以超过 100%
- 仓库包含的是问卷平台导出的汇总报告，不包含逐位受访者的原始记录
- 图表描述本次受访样本，不代表所有大学生，也不用于推断因果关系

