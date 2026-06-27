"""
分类统计组件：柱状图 + 统计汇总表。
"""

import streamlit as st
import pandas as pd
from statistics import get_category_stats


def render():
    """渲染分类统计的柱状图和汇总表"""
    st.subheader("📊 分类统计")

    stats = get_category_stats()

    if not stats:
        st.info("暂无数据，先添加一些账目吧！")
        return

    # 转为 DataFrame，便于绘图和展示
    df = pd.DataFrame(stats)

    # ---- 柱状图 ----
    st.subheader("💰 各分类金额合计")
    chart_data = df.set_index("category")[["total_amount"]]
    chart_data.columns = ["金额合计"]
    st.bar_chart(chart_data, use_container_width=True)

    # ---- 统计汇总表 ----
    st.subheader("📋 统计汇总")
    display_df = pd.DataFrame({
        "分类": df["category"],
        "金额合计": df["total_amount"].apply(lambda x: f"¥{x:.2f}"),
        "笔数": df["count"],
        "占比": df["percentage"].apply(lambda x: f"{x}%")
    })
    st.dataframe(display_df, use_container_width=True, hide_index=True)
