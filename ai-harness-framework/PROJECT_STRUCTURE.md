# 項目結構詳解

## 📁 目錄結構

```
ai-harness-framework/
│
├── README.md                           # 項目詳細文檔
├── QUICKSTART.md                       # 快速入門指南
├── requirements.txt                    # Python 依賴
├── __init__.py                         # 項目初始化
│
├── agents/                             # AI Agents 實現
│   ├── __init__.py
│   ├── developer_agent.py              # Developer Agent 實現（待完成）
│   ├── tester_agent.py                 # Tester Agent 實現（待完成）
│   ├── sre_agent.py                    # SRE Agent 實現（待完成）
│   ├── architect_agent.py              # Architect Agent 實現（待完成）
│   │
│   └── rules/                          # Agent 規則定義
│       ├── developer_agent.rules.yaml    # Developer 詳細規則（已完成）
│       ├── tester_agent.rules.yaml       # Tester 詳細規則（已完成）
│       ├── sre_agent.rules.yaml          # SRE 詳細規則（已完成）
│       └── architect_agent.rules.yaml    # Architect 詳細規則（已完成）
│
├── core/                               # 框架核心
│   ├── __init__.py
│   ├── orchestrator.py                 # 工作流編排引擎（已完成）
│   ├── base_agent.py                   # Agent 基類（已完成）
│   ├── loop_manager.py                 # Overnight 循環管理（待完成）
│   ├── communication.py                # Agent 間通信（待完成）
│   ├── state_machine.py                # 狀態機管理（待完成）
│   └── dashboard.py                    # Web 儀錶板（待完成）
│
├── workflows/                          # 工作流定義
│   ├── e2e_workflow.yaml               # E2E SDLC 工作流（已完成）
│   ├── issue_to_deploy.yaml            # Issue 到部署工作流（待完成）
│   └── feedback_loop.yaml              # 反饋循環工作流（待完成）
│
├── config/                             # 配置文件
│   ├── agents.config.yaml              # Agent 全局配置（已完成）
│   ├── loop_config.yaml                # Overnight 循環配置（已完成）
│   └── llm_config.yaml                 # LLM 配置（待完成）
│
├── .github/
│   └── workflows/
│       ├── e2e-sdlc.yml                # E2E SDLC GitHub Actions 工作流（已完成）
│       └── overnight-loop.yml          # Overnight 循環 GitHub Actions 工作流（已完成）
│
├── examples/                           # 使用示例
│   ├── simple_project/                 # 簡單項目示例（待完成）
│   │   ├── .github/
│   │   │   └── workflows/
│   │   │       └── ai-harness.yml
│   │   └── src/
│   │       └── example_app.py
│   │
│   └── advanced_project/               # 進階項目示例（待完成）
│       ├── Dockerfile
│       ├── kubernetes/
│       │   └── deployment.yaml
│       └── tests/
│           └── integration_tests.py
│
├── tests/                              # 框架測試
│   ├── __init__.py
│   ├── test_orchestrator.py            # 編排引擎測試（待完成）
│   ├── test_agents.py                  # Agent 測試（待完成）
│   └── test_workflows.py               # 工作流測試（待完成）
│
├── docs/                               # 文檔
│   ├── ADR.md                          # 架構決策記錄（已完成）
│   ├── ARCHITECTURE.md                 # 架構文檔（待完成）
│   ├── API.md                          # API 文檔（待完成）
│   └── TROUBLESHOOTING.md              # 故障排除指南（待完成）
│
├── logs/                               # 日誌目錄（運行時創建）
│   ├── ai_harness.log
│   ├── developer_agent.log
│   ├── tester_agent.log
│   ├── sre_agent.log
│   └── architect_agent.log
│
└── output/                             # 輸出目錄（運行時創建）
    ├── reports/
    ├── artifacts/
    └── metrics/
```

## 📌 關鍵文件說明

### 配置文件

#### `config/agents.config.yaml`
定義所有 agents 的全局配置，包括：
- LLM 提供商和模型選擇
- 每個 agent 的能力和配置
- 通信協議（消息隊列、事件總線）
- 監控和告警配置

**何時修改:** 
- 切換 LLM 模型（GPT-4 → Claude）
- 調整 agent 的超參數（temperature、max_tokens）
- 配置新的 agents

#### `config/loop_config.yaml`
定義 overnight 循環的所有參數：
- 循環調度（間隔、禁用時間段）
- 每個循環階段的配置
- 質量門檻和失敗處理
- 資源限制和成本限制

**何時修改:**
- 改變循環頻率
- 調整質量門檻
- 配置部署策略

#### `config/llm_config.yaml`
LLM 特定配置（待實現）
- 模型參數微調
- Prompt 模板
- Token 使用統計

### Agent 規則文件

每個 agent 都有對應的 `agents/rules/{agent_name}.rules.yaml`：

```
developer_agent.rules.yaml     - 代碼開發規則（850+ 行）
tester_agent.rules.yaml         - 測試規則（700+ 行）
sre_agent.rules.yaml            - 部署規則（850+ 行）
architect_agent.rules.yaml      - 審查規則（650+ 行）
```

這些文件定義了每個 agent 的：
- 觸發條件
- 執行工作流（多個步驟）
- 約束和限制
- 錯誤處理
- 學習和優化

### 工作流文件

#### `workflows/e2e_workflow.yaml`
定義完整的 E2E SDLC 工作流：
- 9 個階段（從問題分析到報告）
- 每個階段的 actor 和 actions
- 條件分支（特性、bug、重構等）
- 手動批准門檻

### GitHub Actions 工作流

#### `.github/workflows/e2e-sdlc.yml`
E2E SDLC 工作流的自動化：
- 響應 issue 創建事件
- 響應 PR 事件
- 執行完整的 7 階段工作流
- 生成報告和通知

#### `.github/workflows/overnight-loop.yml`
Overnight 循環的自動化：
- 每 6 小時執行一次
- 支持多個迭代
- 完整的失敗處理
- 質量門檻驗證

### 核心框架代碼

#### `core/orchestrator.py`
工作流編排引擎：
- `Orchestrator` 類：協調所有 agents
- `WorkflowRun` 類：追蹤工作流執行
- `LoopManager` 類：管理 overnight 循環

#### `core/base_agent.py`
Agent 基類實現：
- `BaseAgent` 抽象類
- 四個具體 Agent 類（Developer、Tester、SRE、Architect）
- Agent 通用接口

## 🔄 工作流執行流程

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
    │ (循環最多 3 次)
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

## 🔁 Overnight 循環流程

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
  ├─ Promote to Production (如果通過)
  └─ Notify Team
    ↓
Wait 6 Hours
```

## 📊 完成狀態

### ✅ 已完成

- [x] 項目結構和文件組織
- [x] README 完整文檔
- [x] QUICKSTART 快速指南
- [x] 四大 Agent 規則文件（2000+ 行配置）
- [x] E2E 工作流定義
- [x] Overnight 循環配置
- [x] GitHub Actions 工作流（2 個）
- [x] 核心編排引擎
- [x] Agent 基類和實現骨架
- [x] Requirements.txt
- [x] ADR 架構決策記錄

### ⏳ 待完成

- [ ] Agent 具體實現（接入 GitHub Copilot API）
- [ ] LLM 通信模塊
- [ ] 消息隊列集成（RabbitMQ）
- [ ] 狀態機管理
- [ ] Dashboard Web UI
- [ ] 自動化測試
- [ ] 完整的 API 文檔
- [ ] 使用示例和教程
- [ ] 性能基準測試
- [ ] 安全加固

## 🎯 下一步建議

1. **配置 GitHub Copilot 集成**
   - 實現 LLM 通信模塊
   - 集成 GitHub Copilot API
   - 測試代碼生成能力

2. **實現 Agent 核心邏輯**
   - 完成四個 Agent 類的具體實現
   - 集成 GitHub API
   - 實現命令執行

3. **設置本地開發環境**
   - 啟動 RabbitMQ（消息隊列）
   - 啟動 Redis（狀態緩存）
   - 啟動 PostgreSQL（歷史記錄）

4. **測試和驗證**
   - 編寫單元測試
   - 集成測試
   - End-to-end 測試

5. **部署和監控**
   - 設置 GitHub Actions secrets
   - 配置 Slack 通知
   - 設置監控和告警

## 💡 關鍵特性總結

✨ **AI-Driven SDLC**
- 自動代碼生成
- 自動測試生成
- 自動部署
- 自動監控

🤖 **Multi-Agent 協作**
- Developer: 代碼編寫
- Tester: 測試生成和執行
- SRE: 部署和監控
- Architect: 審查和決策

🔄 **Overnight 無人值守**
- 24/7 自動循環
- 支持多次迭代
- 質量門檻驗證
- 自動回滾

📊 **完整的可觀測性**
- 詳細的日誌
- 性能指標
- 可視化儀錶板
- 事後報告

🔒 **企業級安全**
- API 簽名驗證
- 敏感信息加密
- 審計日誌
- 關鍵操作需要人工確認

---

**現在您已經有了一個完整的 AI Harness Engineering 框架模板！** 🚀
