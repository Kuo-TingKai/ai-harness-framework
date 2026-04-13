# AI Harness Framework - 快速入门指南

## 📖 概述

这是一个完整的 **AI-Driven Harness Engineering 框架**，支持多角色 AI agents 自动化完整的 E2E 软件开发生命周期（SDLC），并支持 24/7 overnight 无人值守循环迭代。

## 🚀 5 分钟快速开始

### 1. 克隆并安装

```bash
cd ai-harness-framework
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，设置：

```env
# GitHub
GITHUB_TOKEN=ghp_xxxxx                    # GitHub token
GITHUB_REPO_OWNER=your-org
GITHUB_REPO_NAME=your-repo

# LLM
COPILOT_API_KEY=your-copilot-key         # GitHub Copilot API key
LLM_MODEL=gpt-4                           # 或 claude-3.5-sonnet

# 消息队列
RABBITMQ_CONNECTION_STRING=amqp://guest:guest@localhost:5672/
REDIS_CONNECTION_STRING=redis://localhost:6379/0

# 监控
SLACK_WEBHOOK_URL=https://hooks.slack.com/...
```

### 3. 启动本地测试

```bash
# 执行一次完整的工作流（以 issue #123 为例）
python -c "
from core.orchestrator import Orchestrator
orch = Orchestrator()
run = orch.execute_workflow(issue_number=123)
print(f'Workflow Status: {run.status}')
"
```

### 4. 配置 GitHub Actions

推送代码到 GitHub，工作流会自动：
- 监听新的 GitHub issues
- 自动触发 E2E 工作流
- 每 6 小时运行一次 overnight 循环

```bash
git push origin main
```

## 📋 配置 Agent

### 编辑 Agent 规则

所有 agent 规则在 `agents/rules/` 目录：

```
agents/rules/
├── developer_agent.rules.yaml      # Developer 规则
├── tester_agent.rules.yaml         # Tester 规则
├── sre_agent.rules.yaml            # SRE 规则
└── architect_agent.rules.yaml      # Architect 规则
```

### 自定义 Agent 行为

编辑 `agents/rules/developer_agent.rules.yaml`：

```yaml
execution_rules:
  - name: "功能实现工作流"
    trigger: "analyze_and_implement"
    steps:
      - step: 1
        name: "需求分析"
        tasks:
          - "阅读 issue"
          - "提取需求"
          # 自定义更多任务...
```

## 🔄 配置 Overnight 循环

编辑 `config/loop_config.yaml` 自定义循环参数：

```yaml
overnight_loop:
  enabled: true
  schedule:
    interval:
      value: 6
      unit: hours           # 每 6 小时运行一次
  
  cycle:
    max_duration: 3600      # 循环最多 60 分钟
    stages:
      - name: "收集"
      - name: "开发"
      - name: "测试"
      - name: "审查"
      - name: "部署"
      # 定义完整的工作流...
```

## 🎯 工作流模式

### 模式 1: 完整 E2E 工作流

```bash
Issue Created → Developer → Tester → Architect → Merge → Deploy → Monitor → Report
```

### 模式 2: Hotfix 工作流

```bash
Bug Issue → Quick Fix → Fast Tests → Emergency Merge → Canary Deploy
```

### 模式 3: Refactor 工作流

```bash
Refactor Issue → Safe Changes → Full Tests → Design Review → Gradual Deploy
```

## 📊 监控和可视化

### 查看工作流状态

```bash
# 查看最近的工作流运行
python -m core.dashboard --port 8000
```

打开浏览器访问 `http://localhost:8000`

### 查看日志

```bash
# 实时日志
tail -f logs/ai_harness.log

# Tester agent 日志
tail -f logs/tester_agent.log

# Orchestrator 日志
tail -f logs/orchestrator.log
```

## 🔗 Agent 间通信

Agents 通过消息队列进行通信。示例：

```python
# Developer 完成后通知 Tester
orchestrator.publish_event("code_ready", {
    "branch": "feature/new-feature",
    "commit_sha": "abc123",
    "files_changed": ["src/main.py"]
})

# Tester 订阅事件
orchestrator.subscribe_event("tester", "code_ready", tester.on_code_ready)
```

## 🛠️ 添加新 Agent

### 步骤 1: 创建 Agent 规则文件

创建 `agents/rules/qa_automation_agent.rules.yaml`：

```yaml
agent:
  name: qa_automation
  role: qa-automation-specialist
  model: gpt-4
  temperature: 0.5

trigger_rules:
  - name: "准备进行自动化"
    event: "test_ready"
    action: "setup_automation"

execution_rules:
  - name: "自动化流程"
    trigger: "setup_automation"
    steps:
      - step: 1
        name: "配置测试环境"
      - step: 2
        name: "执行自动化脚本"
```

### 步骤 2: 实现 Agent 类

创建 `agents/qa_automation_agent.py`：

```python
from core.base_agent import BaseAgent

class QAAutomationAgent(BaseAgent):
    def __init__(self, config=None):
        super().__init__(
            name="qa_automation",
            role="qa-automation-specialist",
            config=config
        )
    
    def execute(self, context):
        # 实现 QA 自动化逻辑
        return {"status": "success"}
```

### 步骤 3: 注册 Agent

编辑 `config/agents.config.yaml`：

```yaml
agents:
  - name: qa_automation
    role: qa-automation-specialist
    enabled: true
    capabilities:
      - automation_setup
      - automation_execution
    rules_file: agents/rules/qa_automation_agent.rules.yaml
```

## 🔒 安全和权限

### 设置批准门槛

编辑 `config/agents.config.yaml`：

```yaml
github:
  auto_merge:
    enabled: true
    require_code_review: true      # 需要人工审查
```

### 关键操作需要人工确认

编辑 `workflows/e2e_workflow.yaml`：

```yaml
approval_required: true
manual_approval: optional          # 生产部署前

stages:
  - name: "Production Deployment"
    approval_required: true
    require_conditions:
      - all_tests_pass
      - no_critical_issues
```

## 📈 性能优化

### 并行执行测试

```yaml
# 编辑 config/loop_config.yaml
execution_strategy:
  parallel_execution:
    enabled: true
    workers: auto                   # 自动检测 CPU 核心数
```

### 缓存管理

```yaml
cache:
  enabled: true
  backend: redis
  ttl: 3600                         # 1 小时 TTL
```

## 🐛 故障排除

### 问题: "Agent 循环停止"

**检查:**

1. 查看日志：`tail -f logs/ai_harness.log`
2. 检查 GitHub token 是否过期
3. 检查 LLM API 配额

### 问题: "测试失败率过高"

**解决:**

1. 降低 `developer_agent.rules.yaml` 中的 `temperature` 参数
2. 增加 `test_coverage_threshold`
3. 检查测试数据配置

### 问题: "部署失败"

**检查:**

1. 验证 Docker 镜像构建成功
2. 检查 Kubernetes 配置
3. 查看 SRE agent 日志：`tail -f logs/sre_agent.log`

## 📚 进阶话题

### 自定义 LLM

编辑 `config/agents.config.yaml`：

```yaml
llm_provider:
  type: anthropic              # 使用 Claude 代替 GPT-4
  model: claude-3.5-sonnet
  api_key: ${ANTHROPIC_API_KEY}
```

### 集成外部工具

```python
# 在 agent 中集成外部工具
from core.base_agent import BaseAgent

class CustomAgent(BaseAgent):
    def execute(self, context):
        # 集成 JIRA
        from jira import JIRA
        jira = JIRA(...)
        
        # 集成 Slack
        from slack_sdk import WebClient
        slack = WebClient(...)
```

### 编写自定义测试

```python
# 在 test_harness.py
import pytest
from core.orchestrator import Orchestrator

@pytest.fixture
def orchestrator():
    return Orchestrator()

def test_workflow_execution(orchestrator):
    run = orchestrator.execute_workflow(123)
    assert run.status == "completed"
```

## 📞 支持和社区

- 📖 完整文档：见 [README.md](README.md)
- 🐛 报告问题：[GitHub Issues]()
- 💬 讨论：[GitHub Discussions]()
- 📧 邮件：devops-team@company.com

## 📝 许可证

MIT License - 详见 [LICENSE](LICENSE)

---

**下一步：**

1. 配置 `.env` 文件
2. 编辑 `config/agents.config.yaml` 自定义 agents
3. 推送到 GitHub 启用 GitHub Actions
4. 监控第一个 overnight 循环！

**预期效果：** 在 6 小时内，系统将自动处理所有開放的 GitHub issues、运行测试、审查代码、合并更改、部署到生产环境！🚀
