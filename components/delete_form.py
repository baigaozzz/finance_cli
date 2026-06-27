"""
删除账目表单组件。
"""

import streamlit as st
from crud import delete_record, get_records


def render():
    """渲染删除账目的输入表单"""
    st.subheader("🗑️ 删除账目")

    # 先展示最近的记录，方便用户确认 ID
    st.caption("最近的记录（确认要删除的 ID）：")
    recent = get_records()[:5]  # 取最近 5 条
    if recent:
        preview = []
        for r in recent:
            preview.append({
                "ID": r["id"],
                "金额": f"¥{r['amount']:.2f}",
                "分类": r["category"],
                "日期": r["date"]
            })
        st.dataframe(preview, use_container_width=True, hide_index=True)
    else:
        st.info("暂无记录")

    # 删除操作
    with st.form("delete_form"):
        record_id = st.number_input("输入要删除的记录 ID", min_value=1, step=1)
        submitted = st.form_submit_button("确认删除", type="primary", use_container_width=True)

        if submitted:
            success = delete_record(record_id)
            if success:
                st.success(f"✅ 记录 {record_id} 已删除")
            else:
                st.error(f"❌ 未找到 ID 为 {record_id} 的记录")
