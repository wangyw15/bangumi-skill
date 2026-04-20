# bangumi-skill

> 让大模型为你查询/推荐番剧

# 依赖

- [DuckDB](https://github.com/duckdb/duckdb)
  - 用于查询和生成数据库文件
- [uv](https://github.com/astral-sh/uv)
  - Python环境管理器

# 使用

## 生成数据库

```shell
# 下载数据
uv sync  # 安装依赖
uv run main.py  # 自动下载数据并准备sql文件

# 生成数据库
cd archive
duckdb -f generate.sql
```

## 准备SKILL

将`archive/bangumi.db`文件复制到`bangumi`目录中，此时目录结构如下

```
╭───┬────────────────────┬──────┬────────╮
│ # │        name        │ type │  size  │
├───┼────────────────────┼──────┼────────┤
│ 0 │ DATA_STRUCTURES.md │ file │ 7.4 kB │
│ 1 │ SKILL.md           │ file │  565 B │
│ 2 │ bangumi.db         │ file │ 1.1 GB │
│ 3 │ duckdb.sql         │ file │  592 B │
╰───┴────────────────────┴──────┴────────╯
```

将`bangumi`目录复制到各个Agent的`skills`目录中

# 数据来源

[bangumi/Archive](https://github.com/bangumi/Archive)
