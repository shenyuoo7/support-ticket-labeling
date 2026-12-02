# 客服工单标注质量复核系统

从 Label Studio 导出的工单中还原模型预标注和最终人工标签，产出逐单复核清单。标注人员既能找到低置信度工单，也能查出人工改判了哪些选项。

## 复核工单的模型标签和人工改判

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/support-ticket-labeling
python label_audit.py
```

用 3 条模拟工单验证，技术类改为账单类的记录保留改判结果。阈值设为 0.6 时，评分 0.4 且未经人工标注的工单、只有人工标签的工单均被标出。

## 实现与文档

- [查看核心源码 · label_audit.py](project-extensions/support-ticket-labeling/label_audit.py)
- [标注服务](label_studio) · [标注界面](web) · [部署](deploy)
- [接口、输入格式与示例](project-extensions/support-ticket-labeling/IMPLEMENTATION.md)

## 开源组件与许可

Label Studio 提供标注工作台与任务导出。 [Label Studio 固定版本](https://github.com/HumanSignal/label-studio/tree/678c67ffa2d81a6807a006e2472cb6977ede0d78) · [构建文档](README.upstream.md) · [许可说明](LICENSE) · [NOTICE](NOTICE)
