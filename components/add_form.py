"""
添加账目表单组件。
"""

import streamlit as st
from crud import add_record
from database import CATEGORIES


def render():
    """渲染添加账目的表单页面"""
    st.subheader("📝 添加账目")

    # 表单：金额、分类、日期、备注
    amount = st.number_input("金额（元）", min_value=0.01, step=0.01, format="%.2f")
    category = st.selectbox("分类", CATEGORIES)
    date = st.date_input("日期")
    note = st.text_input("备注", placeholder="选填")

    if st.button("添加", type="primary", use_container_width=True):
        if amount <= 0:
            st.error("金额必须大于 0")
        else:
            record_id = add_record(
                amount=amount,
                category=category,
                date=str(date),
                note=note
            )
            st.success(f"✅ 添加成功！记录 ID：{record_id}")
            st.balloons()
