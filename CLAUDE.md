# 记账工具 (Finance Tracker)

一个基于 Python + Streamlit + SQLite3 的个人记账 Web 应用。

## 功能

- **添加账目**：填写金额、分类、日期、备注
- **查看列表**：按月份和分类筛选，表格展示
- **删除账目**：按 ID 删除
- **分类统计**：柱状图 + 统计汇总表

## 技术栈

- Python 3.x
- Streamlit（Web UI 框架）
- SQLite3（轻量数据库）

## 项目结构

```
finance_cli/
├── app.py                  # 主入口，侧边栏导航
├── database.py             # 数据库初始化与连接
├── crud.py                 # 增删查操作
├── statistics.py           # 统计查询
├── components/             # UI 组件
│   ├── __init__.py
│   ├── add_form.py         # 添加表单
│   ├── record_table.py     # 列表表格
│   ├── delete_form.py      # 删除表单
│   └── stat_charts.py      # 统计图表
├── CLAUDE.md               # 本文件
└── finance.db              # SQLite 数据库（自动生成）
```

## 数据库结构

**表名：records**

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键，自增 |
| amount | REAL | 金额 |
| category | TEXT | 分类（餐饮/交通/购物/娱乐/居住/其他） |
| date | TEXT | 日期，格式 YYYY-MM-DD |
| note | TEXT | 备注 |

## 预设分类

餐饮、交通、购物、娱乐、居住、其他

## 启动方式

```bash
# 安装依赖
pip install streamlit

# 启动应用
streamlit run app.py
```

## 开发约定

- 数据库操作统一通过 `database.py` 获取连接
- 业务逻辑在 `crud.py` 和 `statistics.py` 中
- UI 组件在 `components/` 目录下，每个组件一个文件
- 每个函数添加中文注释，方便编程新手理解
