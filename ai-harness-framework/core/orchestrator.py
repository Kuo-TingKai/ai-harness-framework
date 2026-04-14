"""
AI Harness Framework - Core Orchestrator
負責協調多個 AI agents 完成 E2E SDLC 工作流
"""

import json
import logging
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
import yaml

logger = logging.getLogger(__name__)


class AgentRole(Enum):
    """Agent 角色定義"""
    DEVELOPER = "developer"
    TESTER = "tester"
    SRE = "sre"
    ARCHITECT = "architect"


@dataclass
class WorkflowStage:
    """工作流階段"""
    stage_id: int
    name: str
    description: str
    actor: AgentRole
    timeout: int
    status: str = "pending"  # pending, running, completed, failed
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    result: Optional[Dict] = None
    error: Optional[str] = None


@dataclass
class WorkflowRun:
    """工作流運行記錄"""
    run_id: str
    issue_number: int
    stages: List[WorkflowStage]
    status: str = "pending"  # pending, running, completed, failed
    created_at: str = None
    completed_at: Optional[str] = None
    metrics: Dict = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.utcnow().isoformat()
        if self.metrics is None:
            self.metrics = {}


class Orchestrator:
    """協調所有 agents 的編排引擎"""
    
    def __init__(self, config_path: str = "config/agents.config.yaml"):
        """
        初始化編排引擎
        
        Args:
            config_path: Agent 配置文件路徑
        """
        self.config = self._load_config(config_path)
        self.agents = {}
        self.workflow_runs = {}
        self._initialize_agents()
    
    def _load_config(self, config_path: str) -> Dict:
        """加載配置文件"""
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    
    def _initialize_agents(self):
        """初始化所有 agents"""
        for agent_config in self.config.get("agents", []):
            if agent_config.get("enabled"):
                agent_name = agent_config["name"]
                logger.info(f"初始化 Agent: {agent_name}")
                # TODO: 動態加載 agent 類
                self.agents[agent_name] = {
                    "config": agent_config,
                    "status": "ready"
                }
    
    def execute_workflow(self, issue_number: int, workflow_name: str = "e2e_workflow") -> WorkflowRun:
        """
        執行完整的工作流
        
        Args:
            issue_number: GitHub issue 編號
            workflow_name: 工作流名稱
        
        Returns:
            WorkflowRun 對象
        """
        run_id = f"run-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{issue_number}"
        
        # 加載工作流定義
        workflow = self._load_workflow(workflow_name)
        
        # 創建工作流運行
        stages = [
            WorkflowStage(
                stage_id=s["stage_id"],
                name=s["name"],
                description=s["description"],
                actor=AgentRole(s["actor"]),
                timeout=s.get("timeout", 600)
            )
            for s in workflow["stages"]
        ]
        
        run = WorkflowRun(
            run_id=run_id,
            issue_number=issue_number,
            stages=stages
        )
        
        self.workflow_runs[run_id] = run
        
        # 執行工作流
        self._execute_stages(run, issue_number)
        
        return run
    
    def _load_workflow(self, workflow_name: str) -> Dict:
        """加載工作流定義"""
        workflow_file = f"workflows/{workflow_name}.yaml"
        with open(workflow_file, 'r') as f:
            return yaml.safe_load(f)
    
    def _execute_stages(self, run: WorkflowRun, issue_number: int):
        """執行工作流的所有階段"""
        run.status = "running"
        
        for stage in run.stages:
            logger.info(f"開始階段: {stage.name}")
            stage.status = "running"
            stage.start_time = datetime.utcnow().isoformat()
            
            try:
                # 執行階段
                result = self._execute_stage(stage, issue_number)
                stage.result = result
                stage.status = "completed"
                
            except Exception as e:
                logger.error(f"階段 {stage.name} 失敗: {str(e)}")
                stage.status = "failed"
                stage.error = str(e)
                run.status = "failed"
                break
            
            finally:
                stage.end_time = datetime.utcnow().isoformat()
        
        if run.status != "failed":
            run.status = "completed"
        
        run.completed_at = datetime.utcnow().isoformat()
    
    def _execute_stage(self, stage: WorkflowStage, issue_number: int) -> Dict:
        """
        執行單個階段
        
        Args:
            stage: 工作流階段
            issue_number: issue 編號
        
        Returns:
            階段執行結果
        """
        agent_name = stage.actor.value
        agent = self.agents.get(agent_name)
        
        if not agent:
            raise ValueError(f"Agent {agent_name} 未找到")
        
        logger.info(f"調用 Agent {agent_name} 執行階段 {stage.name}")
        
        # TODO: 實現實際的 agent 調用邏輯
        # 這裡應該調用相應的 agent 方法
        
        return {
            "agent": agent_name,
            "stage": stage.name,
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def publish_event(self, event_type: str, data: Dict):
        """
        發布事件給其他 agents
        
        Args:
            event_type: 事件類型
            data: 事件數據
        """
        logger.info(f"發布事件: {event_type}")
        logger.debug(f"事件數據: {json.dumps(data)}")
        
        # TODO: 實現消息隊列/事件總線邏輯
    
    def subscribe_event(self, agent_name: str, event_type: str, callback):
        """
        訂閱事件
        
        Args:
            agent_name: Agent 名稱
            event_type: 事件類型
            callback: 回調函數
        """
        logger.info(f"Agent {agent_name} 訂閱事件: {event_type}")
        
        # TODO: 實現消息隊列訂閱邏輯
    
    def get_workflow_status(self, run_id: str) -> Dict:
        """獲取工作流運行狀態"""
        run = self.workflow_runs.get(run_id)
        if not run:
            return None
        
        return {
            "run_id": run.run_id,
            "issue_number": run.issue_number,
            "status": run.status,
            "stages": [
                {
                    "id": s.stage_id,
                    "name": s.name,
                    "status": s.status,
                    "duration": self._calculate_duration(s.start_time, s.end_time)
                }
                for s in run.stages
            ],
            "metrics": run.metrics,
            "created_at": run.created_at,
            "completed_at": run.completed_at
        }
    
    @staticmethod
    def _calculate_duration(start_time: str, end_time: str) -> Optional[int]:
        """計算持續時間（秒）"""
        if not start_time or not end_time:
            return None
        
        start = datetime.fromisoformat(start_time)
        end = datetime.fromisoformat(end_time)
        return int((end - start).total_seconds())


class LoopManager:
    """管理 overnight 循環"""
    
    def __init__(self, config_path: str = "config/loop_config.yaml", orchestrator: Orchestrator = None):
        """
        初始化循環管理器
        
        Args:
            config_path: 循環配置文件路徑
            orchestrator: 編排引擎實例
        """
        self.config = self._load_config(config_path)
        self.orchestrator = orchestrator or Orchestrator()
        self.loop_history = []
    
    def _load_config(self, config_path: str) -> Dict:
        """加載循環配置"""
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    
    def run_overnight_loop(self, max_iterations: int = None):
        """
        運行 overnight 循環
        
        Args:
            max_iterations: 最大迭代次數（如果不提供則使用配置）
        """
        loop_config = self.config.get("overnight_loop", {})
        
        if not loop_config.get("enabled"):
            logger.warning("Overnight 循環已禁用")
            return
        
        max_iterations = max_iterations or self.config.get("cycle", {}).get("max_iterations_per_cycle", 3)
        
        logger.info(f"啟動 Overnight 循環，最多 {max_iterations} 次迭代")
        
        for iteration in range(1, max_iterations + 1):
            logger.info(f"開始迭代 {iteration}/{max_iterations}")
            
            try:
                self._run_iteration(iteration)
            except Exception as e:
                logger.error(f"迭代 {iteration} 失敗: {str(e)}")
                # 基於配置決定是否繼續或中斷
                if not self.config.get("failure_handling", {}).get("task_failure", {}).get("retry"):
                    break
            
            # 迭代間延遲
            delay = self.config.get("iterations", {}).get("delay_between_iterations", 300)
            logger.info(f"等待 {delay} 秒後進行下一迭代")
        
        logger.info("Overnight 循環完成")
    
    def _run_iteration(self, iteration_num: int):
        """
        運行單個迭代
        
        Args:
            iteration_num: 迭代編號
        """
        # TODO: 實現完整的迭代邏輯
        # 1. 收集未完成的 issues
        # 2. 為每個 issue 執行工作流
        # 3. 收集指標
        # 4. 檢查質量門檻
        pass
    
    def collect_unfinished_work(self) -> List[Dict]:
        """收集未完成的 issues"""
        # TODO: 實現從 GitHub 收集 issues 的邏輯
        pass


if __name__ == "__main__":
    # 示例用法
    logging.basicConfig(level=logging.INFO)
    
    orchestrator = Orchestrator()
    
    # 執行工作流
    # run = orchestrator.execute_workflow(issue_number=123)
    # print(f"工作流運行 ID: {run.run_id}")
    # print(f"狀態: {run.status}")
    
    # 啟動 overnight 循環
    # loop_manager = LoopManager(orchestrator=orchestrator)
    # loop_manager.run_overnight_loop()
