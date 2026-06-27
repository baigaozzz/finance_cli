"""
统计查询层：提供分类汇总统计功能。
"""

from database import get_connection, CATEGORIES


def get_category_stats():
    """
    按分类统计：每个分类的金额合计、笔数和占比。
    返回：列表，每项包含 category, total_amount, count, percentage
    """
    conn = get_connection()
    cursor = conn.cursor()

    # 查询总金额（用于计算占比）
    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM records")
    grand_total = cursor.fetchone()[0]

    # 按分类统计
    cursor.execute("""
        SELECT category,
               SUM(amount) AS total_amount,
               COUNT(*) AS count
        FROM records
        GROUP BY category
        ORDER BY total_amount DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    results = []
    for row in rows:
        cat = row[0]
        total = row[1]
        count = row[2]
        percentage = (total / grand_total * 100) if grand_total > 0 else 0
        results.append({
            "category": cat,
            "total_amount": round(total, 2),
            "count": count,
            "percentage": round(percentage, 1)
        })

    return results


def get_all_months():
    """
    获取数据库中所有出现过的月份列表（YYYY-MM 格式）。
    用于筛选下拉框。
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT DISTINCT strftime('%Y-%m', date) AS month
        FROM records
        ORDER BY month DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return [row[0] for row in rows]
