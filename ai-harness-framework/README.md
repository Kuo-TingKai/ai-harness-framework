# AI Harness Engineering Framework

一個完整的 **Multi-Agent AI-Driven SDLC 框架**，支持端到端的軟件開發、測試、代碼推送和 CI/CD 部署自動化，並能夠在 overnight 模式下持續迭代。

## 核心特性

- 🤖 **多角色 AI Agent 協作** - Developer, Tester, SRE, Architect agents
- 🔄 **Overnight Loop Iteration** - 持續自動化迭代開發、測試、部署
- 📋 **Agent Rules 模板庫** - 完整的 agent 行為規則定義
- 🔗 **E2E 工作流自動化** - Issue → Code → Test → Deploy 全流程
- 🎯 **可訂製的代理策略** - 每個 agent 角色的獨立配置
- 📊 **循環質量監控** - 每個迭代週期的性能指標追蹤

## 項目結構

```
ai-harness-framework/
├── agents/                          # Agent 定義和規則
│   ├── rules/
│   │   ├── developer_agent.rules.yaml      # 軟件開發者 agent 規則
│   │   ├── tester_agent.rules.yaml         # 測試 agent 規則
│   │   ├── sre_agent.rules.yaml            # SRE/DevOps agent 規則
│   │   └── architect_agent.rules.yaml      # 架構師 agent 規則
│   ├── developer_agent.py           # Developer Agent 實現
│   ├── tester_agent.py              # Tester Agent 實現
│   ├── sre_agent.py                 # SRE Agent 實現
│   └── architect_agent.py           # Architect Agent 實現
│
├── core/                            # 框架核心
│   ├── orchestrator.py              # Agent 編排和協作引擎
│   ├── loop_manager.py              # Overnight 循環管理
│   ├── communication.py             # Agent 間通信協議
│   └── state_machine.py             # 狀態機管理
│
├── workflows/                       # 工作流定義
│   ├── e2e_workflow.yaml            # 完整 E2E 工作流
│   ├── issue_to_deploy.yaml         # Issue 到部署的工作流
│   └── feedback_loop.yaml           # 反饋循環工作流
│
├── config/                          # 配置文件
│   ├── agents.config.yaml           # Agent 全局配置
│   ├── llm_config.yaml              # LLM (Copilot/GPT) 配置
│   └── loop_config.yaml             # Overnight 循環配置
│
├── .github/workflows/              # GitHub Actions 工作流
│   ├── overnight-loop.yml           # Overnight 自動化執行
│   └── e2e-sdlc.yml                # E2E SDLC 工作流
│
└── examples/                        # 使用示例
    ├── simple_project/              # 簡單項目示例
    └── advanced_project/            # 進階項目示例
```

## 快速開始

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 配置 Agent

編輯 `config/agents.config.yaml`，設置：
- GitHub token
- GitHub Copilot API key
- 目標倉庫信息
- LLM 模型配置

```yaml
agents:
  - name: developer
    role: software-developer
    capabilities: [code-generation, refactoring, bug-fixing]
    model: gpt-4  # or github-copilot
    
  - name: tester
    role: qa-engineer
    capabilities: [test-generation, test-execution, coverage-analysis]
    
  - name: sre
    role: devops-engineer
    capabilities: [deployment, monitoring, rollback]
    
  - name: architect
    role: system-architect
    capabilities: [design-review, performance-analysis, refactoring-decision]
```

### 3. 定義工作流

編輯 `workflows/e2e_workflow.yaml`：

```yaml
workflow:
  name: "E2E SDLC Automat with Agent Collaboration"
  stages:
    - stage: issue-analysis
      agent: architect
      
    - stage: implementation
      agent: developer
      
    - stage: testing
      agent: tester
      
    - stage: deployment
      agent: sre
      
    - stage: monitoring
      agent: sre
```

### 4. 啟動 Overnight 循環

```bash
python -m core.loop_manager --mode=overnight --interval=6h
```

或通過 GitHub Actions 自動執行：

```bash
# 推送到 GitHub，自動觸發 .github/workflows/overnight-loop.yml
git push origin main
```

## Agent 角色詳解

### 👨‍💻 Developer Agent
- **職責**: 代碼生成、bug 修復、功能實現
- **規則文件**: `agents/rules/developer_agent.rules.yaml`
- **能力**: 
  - 根據 issue 自動生成代碼
  - 執行代碼重構
  - 遵循編碼標準和最佳實踐
  - 提出代碼改進建議

### 🧪 Tester Agent
- **職責**: 自動化測試生成、執行、覆蓋率分析
- **規則文件**: `agents/rules/tester_agent.rules.yaml`
- **能力**:
  - 基於代碼自動生成單元測試
  - 生成集成測試和 E2E 測試
  - 執行測試並生成覆蓋率報告
  - 識別測試空白和邊界條件

### 🔧 SRE Agent
- **職責**: 部署、監控、性能優化
- **規則文件**: `agents/rules/sre_agent.rules.yaml`
- **能力**:
  - 自動化部署到各個環境（dev/staging/prod）
  - 性能監控和告警配置
  - 自動回滾機制
  - 基礎設施即代碼（IaC）管理

### 🏛️ Architect Agent
- **職責**: 系統設計審查、性能分析、重構決策
- **規則文件**: `agents/rules/architect_agent.rules.yaml`
- **能力**:
  - 設計審查和架構評估
  - 性能瓶頸分析
  - 建議代碼重構和優化
  - 技術債務評估

## Overnight 循環模式

框架支持全自動 overnight 循環迭代：

```
循環週期（每 6-12 小時一次）:
  1. 收集待辦 Issue
  2. Developer Agent → 生成/修改代碼
  3. Tester Agent → 運行測試、評估覆蓋率
  4. Architect Agent → 代碼審查、性能分析
  5. SRE Agent → 部署到 staging、驗證
  6. 自動 Merge → 觸發 CI/CD
  7. SRE Agent → 部署到生產環境
  8. 監控 & 生成報告
  9. 反饋循環 → 優化下一個週期
```

配置文件: `config/loop_config.yaml`

```yaml
overnight_loop:
  enabled: true
  interval: 6h                    # 每 6 小時循環一次
  max_iterations_per_cycle: 3     # 每個循環最多 3 次迭代
  retry_policy:
    max_retries: 2
    backoff_factor: 1.5
  
  success_criteria:
    test_pass_rate: 95            # 測試通過率 >= 95%
    coverage_threshold: 80        # 代碼覆蓋率 >= 80%
    performance_degradation: -5   # 性能不能下降超過 5%
```

## Agent 規則文件格式

每個 agent 都有對應的 `.rules.yaml` 文件，定義其行為、決策邏輯和約束：

```yaml
agent:
  name: developer
  model: gpt-4
  temperature: 0.7
  
rules:
  - name: "Code Generation"
    trigger: "issue.label == 'feature'"
    actions:
      - analyze_requirements
      - generate_code
      - follow_style_guide
      - add_comments
    constraints:
      - must_pass_linter
      - must_have_unit_tests
      - must_follow_architecture
  
  - name: "Bug Fixing"
    trigger: "issue.label == 'bug'"
    actions:
      - reproduce_bug
      - analyze_root_cause
      - implement_fix
      - validate_fix
    constraints:
      - must_include_regression_test
      - must_not_break_existing_tests
      
  - name: "Code Review"
    trigger: "pull_request.created"
    actions:
      - check_code_quality
      - verify_tests
      - suggest_improvements
```

## 通信協議

Agents 之間通過 **消息隊列** 和 **共享狀態** 進行通信：

```python
# Developer Agent 完成後通知 Tester Agent
developer.publish_event({
    "type": "code_ready",
    "branch": "feature/new-feature",
    "commit_sha": "abc123",
    "files_changed": ["src/main.py", "tests/test_main.py"]
})

# Tester Agent 接收事件並執行
tester.subscribe("code_ready")
tester.execute_tests()
```

## 集成 GitHub Copilot

框架原生支持 GitHub Copilot：

```python
from core.llm_provider import CopilotProvider

copilot = CopilotProvider(
    api_key="your-github-token",
    model="gpt-4"  # or "claude-3.5-sonnet"
)

# Agent 通過 Copilot 生成代碼
code = copilot.generate_code(
    prompt="實現一個 RESTful API 用於用戶管理",
    context=codebase_context
)
```

## 監控和日誌

所有 agent 活動都被記錄和監控：

```
logs/
├── developer_agent.log
├── tester_agent.log
├── sre_agent.log
├── architect_agent.log
└── orchestrator.log
```

通過 Web Dashboard 實時查看循環進度：

```bash
python -m core.dashboard --port=8000
```

訪問 `http://localhost:8000` 查看：
- 當前循環進度
- Agent 狀態
- 測試覆蓋率
- 部署歷史
- 性能指標

## 擴展和自定義

### 添加新 Agent

1. 創建 `agents/your_agent.py`
2. 繼承 `BaseAgent` 類
3. 定義 `agents/rules/your_agent.rules.yaml`
4. 在 `config/agents.config.yaml` 中註冊

```python
from core.base_agent import BaseAgent

class YourAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="your-agent")
    
    def execute(self, context):
        # 實現 agent 邏輯
        pass
```

### 自定義工作流

在 `workflows/` 目錄創建新的 YAML 工作流，或通過編程方式：

```python
from core.orchestrator import Orchestrator

orchestrator = Orchestrator()
orchestrator.add_workflow("custom_workflow", {
    "stages": [...]
})
```

## 最佳實踐

1. **定期審查 Agent 規則** - 每個迭代週期後調整規則以提高成功率
2. **設置適當的約束** - 防止 agent 做出高風險操作（如直接刪除生產數據庫）
3. **監控成本** - 跟蹤 LLM API 調用成本
4. **備份和恢復** - 配置自動備份和回滾機制
5. **人工審核** - 關鍵決策（如生產部署）需要人工確認

## 故障排除

### Agent 循環停止

檢查日誌文件了解具體錯誤，常見原因：
- LLM API 配額用盡
- GitHub token 過期
- 測試失敗率過高

### 低代碼質量

調整 `agents/rules/developer_agent.rules.yaml` 中的 constraints 和 temperature

### 部署失敗

檢查 `agents/rules/sre_agent.rules.yaml` 的部署策略和環境配置

## 許可證

MIT

## 貢獻

歡迎提交 Pull Request 和 Issue！

## 相關資源

- [GitHub Copilot API](https://docs.github.com/en/copilot/copilot-api)
- [LangChain Documentation](https://python.langchain.com/)
- [AutoGen Framework](https://microsoft.github.io/autogen/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

## Meta Repo

Integration test marker: real-flow-ok
