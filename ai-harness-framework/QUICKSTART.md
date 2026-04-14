# AI Harness Framework - 快速入門指南

## 📖 概述

這是一個完整的 **AI-Driven Harness Engineering 框架**，支持多角色 AI agents 自動化完整的 E2E 軟件開發生命週期（SDLC），並支持 24/7 overnight 無人值守循環迭代。

## 🚀 5 分鐘快速開始

### 1. 克隆並安裝

```bash
cd ai-harness-framework
pip install -r requirements.txt
```

### 2. 配置環境變量

```bash
cp .env.example .env
```

編輯 `.env` 文件，設置：

```env
# GitHub
GITHUB_TOKEN=ghp_xxxxx                    # GitHub token
GITHUB_REPO_OWNER=your-org
GITHUB_REPO_NAME=your-repo

# LLM
COPILOT_API_KEY=your-copilot-key         # GitHub Copilot API key
LLM_MODEL=gpt-4                           # 或 claude-3.5-sonnet

# 消息隊列
RABBITMQ_CONNECTION_STRING=amqp://guest:guest@localhost:5672/
REDIS_CONNECTION_STRING=redis://localhost:6379/0

# 監控
SLACK_WEBHOOK_URL=https://hooks.slack.com/...
```

### 3. 啟動本地測試

```bash
# 執行一次完整的工作流（以 issue #123 為例）
python -c "
from core.orchestrator import Orchestrator
orch = Orchestrator()
run = orch.execute_workflow(issue_number=123)
print(f'Workflow Status: {run.status}')
"
```

### 4. 配置 GitHub Actions

推送代碼到 GitHub，工作流會自動：
- 監聽新的 GitHub issues
- 自動觸發 E2E 工作流
- 每 6 小時運行一次 overnight 循環

```bash
git push origin main
```

## 📋 配置 Agent

### 編輯 Agent 規則

所有 agent 規則在 `agents/rules/` 目錄：

```
agents/rules/
├── developer_agent.rules.yaml      # Developer 規則
├── tester_agent.rules.yaml         # Tester 規則
├── sre_agent.rules.yaml            # SRE 規則
└── architect_agent.rules.yaml      # Architect 規則
```

### 自定義 Agent 行為

編輯 `agents/rules/developer_agent.rules.yaml`：

```yaml
execution_rules:
  - name: "功能實現工作流"
    trigger: "analyze_and_implement"
    steps:
      - step: 1
        name: "需求分析"
        tasks:
          - "閱讀 issue"
          - "提取需求"
          # 自定義更多任務...
```

## 🔄 配置 Overnight 循環

編輯 `config/loop_config.yaml` 自定義循環參數：

```yaml
overnight_loop:
  enabled: true
  schedule:
    interval:
      value: 6
      unit: hours           # 每 6 小時運行一次
  
  cycle:
    max_duration: 3600      # 循環最多 60 分鐘
    stages:
      - name: "收集"
      - name: "開發"
      - name: "測試"
      - name: "審查"
      - name: "部署"
      # 定義完整的工作流...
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

## 📊 監控和可視化

### 查看工作流狀態

```bash
# 查看最近的工作流運行
python -m core.dashboard --port 8000
```

打開瀏覽器訪問 `http://localhost:8000`

### 查看日誌

```bash
# 實時日誌
tail -f logs/ai_harness.log

# Tester agent 日誌
tail -f logs/tester_agent.log

# Orchestrator 日誌
tail -f logs/orchestrator.log
```

## 🔗 Agent 間通信

Agents 通過消息隊列進行通信。示例：

```python
# Developer 完成後通知 Tester
orchestrator.publish_event("code_ready", {
    "branch": "feature/new-feature",
    "commit_sha": "abc123",
    "files_changed": ["src/main.py"]
})

# Tester 訂閱事件
orchestrator.subscribe_event("tester", "code_ready", tester.on_code_ready)
```

## 🛠️ 添加新 Agent

### 步驟 1: 創建 Agent 規則文件

創建 `agents/rules/qa_automation_agent.rules.yaml`：

```yaml
agent:
  name: qa_automation
  role: qa-automation-specialist
  model: gpt-4
  temperature: 0.5

trigger_rules:
  - name: "準備進行自動化"
    event: "test_ready"
    action: "setup_automation"

execution_rules:
  - name: "自動化流程"
    trigger: "setup_automation"
    steps:
      - step: 1
        name: "配置測試環境"
      - step: 2
        name: "執行自動化腳本"
```

### 步驟 2: 實現 Agent 類

創建 `agents/qa_automation_agent.py`：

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
        # 實現 QA 自動化邏輯
        return {"status": "success"}
```

### 步驟 3: 註冊 Agent

編輯 `config/agents.config.yaml`：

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

## 🔒 安全和權限

### 設置批准門檻

編輯 `config/agents.config.yaml`：

```yaml
github:
  auto_merge:
    enabled: true
    require_code_review: true      # 需要人工審查
```

### 關鍵操作需要人工確認

編輯 `workflows/e2e_workflow.yaml`：

```yaml
approval_required: true
manual_approval: optional          # 生產部署前

stages:
  - name: "Production Deployment"
    approval_required: true
    require_conditions:
      - all_tests_pass
      - no_critical_issues
```

## 📈 性能優化

### 並行執行測試

```yaml
# 編輯 config/loop_config.yaml
execution_strategy:
  parallel_execution:
    enabled: true
    workers: auto                   # 自動檢測 CPU 核心數
```

### 緩存管理

```yaml
cache:
  enabled: true
  backend: redis
  ttl: 3600                         # 1 小時 TTL
```

## 🐛 故障排除

### 問題: "Agent 循環停止"

**檢查:**

1. 查看日誌：`tail -f logs/ai_harness.log`
2. 檢查 GitHub token 是否過期
3. 檢查 LLM API 配額

### 問題: "測試失敗率過高"

**解決:**

1. 降低 `developer_agent.rules.yaml` 中的 `temperature` 參數
2. 增加 `test_coverage_threshold`
3. 檢查測試數據配置

### 問題: "部署失敗"

**檢查:**

1. 驗證 Docker 鏡像構建成功
2. 檢查 Kubernetes 配置
3. 查看 SRE agent 日誌：`tail -f logs/sre_agent.log`

## 📚 進階話題

### 自定義 LLM

編輯 `config/agents.config.yaml`：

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

### 編寫自定義測試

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

## 📞 支持和社區

- 📖 完整文檔：見 [README.md](README.md)
- 🐛 報告問題：[GitHub Issues]()
- 💬 討論：[GitHub Discussions]()
- 📧 郵件：devops-team@company.com

## 📝 許可證

MIT License - 詳見 [LICENSE](LICENSE)

---

**下一步：**

1. 配置 `.env` 文件
2. 編輯 `config/agents.config.yaml` 自定義 agents
3. 推送到 GitHub 啟用 GitHub Actions
4. 監控第一個 overnight 循環！

**預期效果：** 在 6 小時內，系統將自動處理所有開放的 GitHub issues、運行測試、審查代碼、合併更改、部署到生產環境！🚀
