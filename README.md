# 客服工单标注质量复核系统

从 Label Studio 导出的工单中还原模型预标注和最终人工标签，产出逐单复核清单。标注人员既能找到低置信度工单，也能查出人工改判了哪些选项。

## 系统源码

系统采用 [label-studio](https://github.com/HumanSignal/label-studio/tree/678c67ffa2d81a6807a006e2472cb6977ede0d78) 的源码快照，点击下列目录或文件即可查看实现。

- [标注服务](label_studio)
- [标注界面](web)
- [部署](deploy)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `label_audit.py`](project-extensions/support-ticket-labeling/label_audit.py)**

[扩展说明、输入样例及运行步骤](project-extensions/support-ticket-labeling/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/support-ticket-labeling`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

