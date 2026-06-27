"""
记账工具主入口 —— 侧边栏导航，组装各功能模块。
使用 streamlit run app.py 启动。
"""

import streamlit as st

# 初始化数据库（首次运行时自动建表）
from database import init_db
init_db()

# 导入各 UI 组件
from components.add_form import render as render_add_form
from components.record_table import render as render_record_table
from components.delete_form import render as render_delete_form
from components.stat_charts import render as render_stat_charts


# ---- 页面配置 ----
st.set_page_config(
    page_title="记账工具",
    page_icon="💰",
    layout="wide"
)

st.title("💰 个人记账工具")

# ---- 侧边栏导航 ----
st.sidebar.markdown("## 功能导航")
page = st.sidebar.radio(
    "选择功能",
    ["📝 添加账目", "📋 查看列表", "🗑️ 删除账目", "📊 分类统计"],
    label_visibility="collapsed"
)

st.sidebar.divider()
st.sidebar.caption("技术栈：Python + Streamlit + SQLite3")
st.sidebar.caption("预设分类：餐饮、交通、购物、娱乐、居住、其他")

# ---- 路由到对应页面 ----
st.divider()

if page == "📝 添加账目":
    render_add_form()
elif page == "📋 查看列表":
    render_record_table()
elif page == "🗑️ 删除账目":
    render_delete_form()
elif page == "📊 分类统计":
    render_stat_charts()
