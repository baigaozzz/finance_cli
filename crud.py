"""
业务逻辑层：提供账目的增、删、查操作。
"""

from database import get_connection


def add_record(amount, category, date, note):
    """
    添加一条账目记录。
    参数：
        amount (float): 金额
        category (str): 分类（必须是预设分类之一）
        date (str): 日期，格式 YYYY-MM-DD
        note (str): 备注
    返回：新记录的 ID
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO records (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note)
    )
    conn.commit()
    record_id = cursor.lastrowid
    conn.close()
    return record_id


def get_records(month=None, category=None):
    """
    查询账目列表，支持按月份和分类筛选。
    参数：
        month (str or None): 筛选月份，格式 YYYY-MM，None 表示不筛选
        category (str or None): 筛选分类，None 表示全部
    返回：记录列表（按日期倒序排列）
    """
    conn = get_connection()
    cursor = conn.cursor()

    sql = "SELECT * FROM records WHERE 1=1"
    params = []

    if month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(month)

    if category:
        sql += " AND category = ?"
        params.append(category)

    sql += " ORDER BY date DESC, id DESC"
    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_record(record_id):
    """
    按 ID 删除一条账目记录。
    参数：
        record_id (int): 要删除的记录 ID
    返回：是否删除成功（True/False）
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM records WHERE id = ?", (record_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted
