import logging
import os
import time
# 原来的fh = logging.FileHandler(log_path, encoding="utf-8") 已经是utf-8了，不用改
# 额外加：强制控制台输出UTF-8（解决CMD乱码）
logging.basicConfig(
    level=logging.INFO,
    encoding='utf-8',   # ⭐关键
    format='%(asctime)s - %(levelname)s - %(message)s'
)


class LogUtil:
    def __init__(self):
        # 日志文件夹
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.mkdir(log_dir)

        # 日志文件名（按天生成）
        log_name = time.strftime("%Y-%m-%d") + ".log"
        log_path = os.path.join(log_dir, log_name)

        # 日志格式
        self.logger = logging.getLogger("api_auto_test")
        self.logger.setLevel(logging.INFO)
        self.logger.handlers.clear()

        # 文件输出
        fh = logging.FileHandler(log_path, encoding="utf-8")
        fh.setLevel(logging.INFO)

        # 控制台输出
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)

        # 格式
        formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)s -> %(message)s"
        )
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)

        self.logger.addHandler(fh)
        self.logger.addHandler(ch)

    def info(self, msg):
        self.logger.info(msg)


log = LogUtil()
