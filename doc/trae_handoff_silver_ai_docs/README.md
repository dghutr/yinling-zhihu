# 银龄知护 TRAE 初赛交接材料

这个目录里的文件是给 TRAE 使用的，不是最终直接提交材料。目标是让你在 TRAE 中重新生成 / 迭代 Demo，并保留 TRAE 的开发过程截图和 Session ID。

## 文件说明

1. `silver_ai_public_welfare_prd.md`
   - 产品需求文档
   - 说明项目背景、目标用户、核心痛点、功能需求和验收标准

2. `silver_ai_public_welfare_design_spec.md`
   - 设计稿说明
   - 说明整体视觉、页面布局、每个模块的设计结构和截图建议

3. `silver_ai_public_welfare_trae_prompts.md`
   - 可直接复制给 TRAE 的任务 Prompt
   - 已拆成 4 个 Session，方便留下开发痕迹

## 推荐操作顺序

### 第一步：在 TRAE 开新会话

把 `silver_ai_public_welfare_prd.md` 的核心内容，或 `silver_ai_public_welfare_trae_prompts.md` 里的 Session 1 Prompt 复制给 TRAE。

要求 TRAE：

- 理解需求
- 输出实现计划
- 创建项目
- 搭建基础布局

保留：

- Session ID
- TRAE 输出计划截图
- 初版页面截图

### 第二步：开第二个 TRAE 会话

复制 Session 2 Prompt。

要求 TRAE：

- 完成视觉设计
- 完成老人端手机模拟器
- 完成 AI 公益照护工作台
- 做响应式布局

保留：

- Session ID
- 页面布局截图
- 桌面端和移动端截图

### 第三步：开第三个 TRAE 会话

复制 Session 3 Prompt。

要求 TRAE：

- 实现语音意图识别模拟
- 实现 AI 阅读 OCR 模拟
- 实现 AI 报告通俗解读
- 实现用药提醒弹窗
- 实现公益照护端回访话术

保留：

- Session ID
- AI 阅读结果截图
- 报告解读截图
- 用药提醒弹窗截图
- 公益照护端截图

### 第四步：开第四个 TRAE 会话

复制 Session 4 Prompt。

要求 TRAE：

- 检查桌面端和手机端
- 检查控制台错误
- 修复交互问题
- 打包 Zip
- 输出文件清单

保留：

- Session ID
- 检查清单截图
- 最终 Zip 文件截图或文件清单截图

## 初赛帖最少要保留的证明材料

- 开发关键步骤截图不少于 3 张
- 关键任务 Session ID 不少于 3 个
- Demo 体验地址或 HTML Zip
- 通过的社区报名帖链接

建议你实际保留 4 个 Session ID，显得过程更完整。

## 注意事项

- 不要让 TRAE 只生成静态介绍页，必须做可点击 Demo。
- 页面里一定要出现 AI 具体能力：语音意图识别、OCR、报告解读、用药风险、照护摘要。
- 医疗相关文案必须加安全边界：AI 不替代医生诊断，不自动调整药量。
- 社会公益方向要明确，不要写成单纯硬件交互项目。
- 如果 TRAE 做出来的 UI 比较简陋，可以让它继续参考 `silver_ai_public_welfare_design_spec.md` 优化。
