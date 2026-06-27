"""
账目列表表格组件，支持按月份和分类筛选。
"""

import streamlit as st
from crud import get_records
from database import CATEGORIES
from statistics import get_all_months


def render():
    """渲染账目列表 + 筛选控件"""
    st.subheader("📋 账目列表")

    # ---- 筛选控件 ----
    col1, col2 = st.columns(2)
    with col1:
        # 月份选择：全部 / 具体月份
        months = get_all_months()
        month_options = ["全部"] + months
        selected_month = st.selectbox("按月份筛选", month_options)
    with col2:
        # 分类选择：全部 / 具体分类
        category_options = ["全部"] + CATEGORIES
        selected_category = st.selectbox("按分类筛选", category_options)

    # ---- 查询数据 ----
    month_filter = None if selected_month == "全部" else selected_month
    cat_filter = None if selected_category == "全部" else selected_category
    records = get_records(month=month_filter, category=cat_filter)

    # ---- 展示表格 ----
    if not records:
        st.info("暂无记录，快去添加一笔吧！")
    else:
        st.caption(f"共 {len(records)} 条记录")
        # 转换为更适合展示的格式
        table_data = []
        for r in records:
            table_data.append({
                "ID": r["id"],
                "金额": f"¥{r['amount']:.2f}",
                "分类": r["category"],
                "日期": r["date"],
                "备注": r["note"]
            })
        st.dataframe(table_data, use_container_width=True, hide_index=True)
