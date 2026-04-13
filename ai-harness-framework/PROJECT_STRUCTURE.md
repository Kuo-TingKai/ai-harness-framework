# 项目结构详解

## 📁 目录结构

```
ai-harness-framework/
│
├── README.md                           # 项目详细文档
├── QUICKSTART.md                       # 快速入门指南
├── requirements.txt                    # Python 依赖
├── __init__.py                         # 项目初始化
│
├── agents/                             # AI Agents 实现
│   ├── __init__.py
│   ├── developer_agent.py              # Developer Agent 实现（待完成）
│   ├── tester_agent.py                 # Tester Agent 实现（待完成）
│   ├── sre_agent.py                    # SRE Agent 实现（待完成）
│   ├── architect_agent.py              # Architect Agent 实现（待完成）
│   │
│   └── rules/                          # Agent 规则定义
│       ├── developer_agent.rules.yaml    # Developer 详细规则（已完成）
│       ├── tester_agent.rules.yaml       # Tester 详细规则（已完成）
│       ├── sre_agent.rules.yaml          # SRE 详细规则（已完成）
│       └── architect_agent.rules.yaml    # Architect 详细规则（已完成）
│
├── core/                               # 框架核心
│   ├── __init__.py
│   ├── orchestrator.py                 # 工作流编排引擎（已完成）
│   ├── base_agent.py                   # Agent 基类（已完成）
│   ├── loop_manager.py                 # Overnight 循环管理（待完成）
│   ├── communication.py                # Agent 间通信（待完成）
│   ├── state_machine.py                # 状态机管理（待完成）
│   └── dashboard.py                    # Web 仪表板（待完成）
│
├── workflows/                          # 工作流定义
│   ├── e2e_workflow.yaml               # E2E SDLC 工作流（已完成）
│   ├── issue_to_deploy.yaml            # Issue 到部署工作流（待完成）
│   └── feedback_loop.yaml              # 反馈循环工作流（待完成）
│
├── config/                             # 配置文件
│   ├── agents.config.yaml              # Agent 全局配置（已完成）
│   ├── loop_config.yaml                # Overnight 循环配置（已完成）
│   └── llm_config.yaml                 # LLM 配置（待完成）
│
├── .github/
│   └── workflows/
│       ├── e2e-sdlc.yml                # E2E SDLC GitHub Actions 工作流（已完成）
│       └── overnight-loop.yml          # Overnight 循环 GitHub Actions 工作流（已完成）
│
├── examples/                           # 使用示例
│   ├── simple_project/                 # 简单项目示例（待完成）
│   │   ├── .github/
│   │   │   └── workflows/
│   │   │       └── ai-harness.yml
│   │   └── src/
│   │       └── example_app.py
│   │
│   └── advanced_project/               # 进阶项目示例（待完成）
│       ├── Dockerfile
│       ├── kubernetes/
│       │   └── deployment.yaml
│       └── tests/
│           └── integration_tests.py
│
├── tests/                              # 框架测试
│   ├── __init__.py
│   ├── test_orchestrator.py            # 编排引擎测试（待完成）
│   ├── test_agents.py                  # Agent 测试（待完成）
│   └── test_workflows.py               # 工作流测试（待完成）
│
├── docs/                               # 文档
│   ├── ADR.md                          # 架构决策记录（已完成）
│   ├── ARCHITECTURE.md                 # 架构文档（待完成）
│   ├── API.md                          # API 文档（待完成）
│   └── TROUBLESHOOTING.md              # 故障排除指南（待完成）
│
├── logs/                               # 日志目录（运行时创建）
│   ├── ai_harness.log
│   ├── developer_agent.log
│   ├── tester_agent.log
│   ├── sre_agent.log
│   └── architect_agent.log
│
└── output/                             # 输出目录（运行时创建）
    ├── reports/
    ├── artifacts/
    └── metrics/
```

## 📌 关键文件说明

### 配置文件

#### `config/agents.config.yaml`
定义所有 agents 的全局配置，包括：
- LLM 提供商和模型选择
- 每个 agent 的能力和配置
- 通信协议（消息队列、事件总线）
- 监控和告警配置

**何时修改:** 
- 切换 LLM 模型（GPT-4 → Claude）
- 调整 agent 的超参数（temperature、max_tokens）
- 配置新的 agents

#### `config/loop_config.yaml`
定义 overnight 循环的所有参数：
- 循环调度（间隔、禁用时间段）
- 每个循环阶段的配置
- 质量门槛和失败处理
- 资源限制和成本限制

**何时修改:**
- 改变循环频率
- 调整质量门槛
- 配置部署策略

#### `config/llm_config.yaml`
LLM 特定配置（待实现）
- 模型参数微调
- Prompt 模板
- Token 使用统计

### Agent 规则文件

每个 agent 都有对应的 `agents/rules/{agent_name}.rules.yaml`：

```
developer_agent.rules.yaml     - 代码开发规则（850+ 行）
tester_agent.rules.yaml         - 测试规则（700+ 行）
sre_agent.rules.yaml            - 部署规则（850+ 行）
architect_agent.rules.yaml      - 审查规则（650+ 行）
```

这些文件定义了每个 agent 的：
- 触发条件
- 执行工作流（多个步骤）
- 约束和限制
- 错误处理
- 学习和优化

### 工作流文件

#### `workflows/e2e_workflow.yaml`
定义完整的 E2E SDLC 工作流：
- 9 个阶段（从问题分析到报告）
- 每个阶段的 actor 和 actions
- 条件分支（特性、bug、重构等）
- 手动批准门槛

### GitHub Actions 工作流

#### `.github/workflows/e2e-sdlc.yml`
E2E SDLC 工作流的自动化：
- 响应 issue 创建事件
- 响应 PR 事件
- 执行完整的 7 阶段工作流
- 生成报告和通知

#### `.github/workflows/overnight-loop.yml`
Overnight 循环的自动化：
- 每 6 小时执行一次
- 支持多个迭代
- 完整的失败处理
- 质量门槛验证

### 核心框架代码

#### `core/orchestrator.py`
工作流编排引擎：
- `Orchestrator` 类：协调所有 agents
- `WorkflowRun` 类：追踪工作流执行
- `LoopManager` 类：管理 overnight 循环

#### `core/base_agent.py`
Agent 基类实现：
- `BaseAgent` 抽象类
- 四个具体 Agent 类（Developer、Tester、SRE、Architect）
- Agent 通用接口

## 🔄 工作流执行流程

```
Issue Created
    ↓
[1] Issue Analysis & Planning (Architect)
    ↓
[2] Code Implementation (Developer)
    ↓
[3] Automated Testing (Tester)
    ↓
[4] Code Review (Architect)
    ↓
    ├─→ [5] Fix Review Comments (Developer) ─→ 回到 [4]
    │ (循环最多 3 次)
    ↓
[6] Staging Deployment (SRE)
    ↓
[7] Merge & Production Deployment (Developer + SRE)
    ↓
[8] Production Monitoring (SRE)
    ↓
[9] Reporting & Feedback (Architect + Developer)
    ↓
Complete
```

## 🔁 Overnight 循环流程

```
Scheduled Every 6 Hours
    ↓
Iteration 1
  ├─ Collect Issues
  ├─ Developer: Generate Code
  ├─ Tester: Run Tests
  ├─ Architect: Review & Approve
  ├─ Merge & Deploy
  └─ Monitor & Report
    ↓
Iteration 2 (如果有更多工作)
    ↓
Iteration 3 (如果有更多工作)
    ↓
Finalize Cycle
  ├─ Generate Summary
  ├─ Validate Quality Gates
  ├─ Promote to Production (如果通过)
  └─ Notify Team
    ↓
Wait 6 Hours
```

## 📊 完成状态

### ✅ 已完成

- [x] 项目结构和文件组织
- [x] README 完整文档
- [x] QUICKSTART 快速指南
- [x] 四大 Agent 规则文件（2000+ 行配置）
- [x] E2E 工作流定义
- [x] Overnight 循环配置
- [x] GitHub Actions 工作流（2 个）
- [x] 核心编排引擎
- [x] Agent 基类和实现骨架
- [x] Requirements.txt
- [x] ADR 架构决策记录

### ⏳ 待完成

- [ ] Agent 具体实现（接入 GitHub Copilot API）
- [ ] LLM 通信模块
- [ ] 消息队列集成（RabbitMQ）
- [ ] 状态机管理
- [ ] Dashboard Web UI
- [ ] 自动化测试
- [ ] 完整的 API 文档
- [ ] 使用示例和教程
- [ ] 性能基准测试
- [ ] 安全加固

## 🎯 下一步建议

1. **配置 GitHub Copilot 集成**
   - 实现 LLM 通信模块
   - 集成 GitHub Copilot API
   - 测试代码生成能力

2. **实现 Agent 核心逻辑**
   - 完成四个 Agent 类的具体实现
   - 集成 GitHub API
   - 实现命令执行

3. **设置本地开发环境**
   - 启动 RabbitMQ（消息队列）
   - 启动 Redis（状态缓存）
   - 启动 PostgreSQL（历史记录）

4. **测试和验证**
   - 编写单元测试
   - 集成测试
   - End-to-end 测试

5. **部署和监控**
   - 设置 GitHub Actions secrets
   - 配置 Slack 通知
   - 设置监控和告警

## 💡 关键特性总结

✨ **AI-Driven SDLC**
- 自动代码生成
- 自动测试生成
- 自动部署
- 自动监控

🤖 **Multi-Agent 协作**
- Developer: 代码编写
- Tester: 测试生成和执行
- SRE: 部署和监控
- Architect: 审查和决策

🔄 **Overnight 无人值守**
- 24/7 自动循环
- 支持多次迭代
- 质量门槛验证
- 自动回滚

📊 **完整的可观测性**
- 详细的日志
- 性能指标
- 可视化仪表板
- 事后报告

🔒 **企业级安全**
- API 签名验证
- 敏感信息加密
- 审计日志
- 关键操作需要人工确认

---

**现在您已经有了一个完整的 AI Harness Engineering 框架模板！** 🚀
