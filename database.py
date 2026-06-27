"""
数据库层：负责 SQLite 数据库的初始化、建表和连接管理。
"""

import sqlite3
import os

# 数据库文件路径（放在项目根目录）
DB_PATH = os.path.join(os.path.dirname(__file__), "finance.db")

# 预设的 6 个记账分类
CATEGORIES = ["餐饮", "交通", "购物", "娱乐", "居住", "其他"]


def get_connection():
    """获取数据库连接（自动创建 finance.db 如果不存在）"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # 让查询结果支持按列名访问
    return conn


def init_db():
    """初始化数据库：创建 records 表（如果不存在）"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            note TEXT DEFAULT ''
        )
    """)
    conn.commit()
    conn.close()
