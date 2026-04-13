"""
AI Harness Framework 初始化
"""

import sys
import logging
from pathlib import Path

# 添加项目到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/ai_harness.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
logger.info("AI Harness Framework 已初始化")
