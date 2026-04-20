# Bangumi Archive 数据结构描述

## 1. 条目 (Subject)

**表名**: `subject`

| 字段 | 类型 | 含义 |
|------|------|------|
| `id` | integer | 条目 ID |
| `type` | integer | 作品类型：1=漫画, 2=动画, 3=音乐, 4=游戏, 6=三次元 |
| `name` | string | 条目名 |
| `name_cn` | string | 条目简体中文名 |
| `infobox` | string | 原始 **wiki** 字符串，用户在编辑页面填写的原始内容 |
| `platform` | integer | 条目平台，如剧场版/TV/Anime 等 |
| `summary` | string | 条目简介 |
| `nsfw` | boolean | 是否为 NSFW（含有成人内容） |
| `date` | string (ISO date) | 发行日期 |
| `favorite` | object | 收藏状态统计，包含：`wish`(想看), `done`(看过), `doing`(在看), `on_hold`(搁置), `dropped`(抛弃) |
| `series` | boolean | 是否为系列作品（单行本等） |
| `tags` | array of objects | 用户标签，每个标签包含 `name` 和 `count` |
| `meta_tags` | array of strings | 公共标签（由维基人管理） |
| `score` | number | 评分（1-10） |
| `score_details` | object | 评分细节，键为评分等级（1-10），值为该等级的投票数 |
| `rank` | integer | 类别内排名 |

**示例**:
```json
{
  "id": 1,
  "type": 1,
  "name": "第一次的親密接觸",
  "name_cn": "第一次的亲密接触",
  "infobox": "{{Infobox animanga/Novel\r\n|中文名= 第一次的亲密接触\r\n...}}",
  "platform": 1002,
  "summary": "风靡華人世界的網戀小說經典...",
  "nsfw": false,
  "tags": [{"name": "痞子蔡", "count": 24}, ...],
  "meta_tags": [],
  "score": 7.7,
  "score_details": {"1": 1, "2": 0, ...},
  "rank": 1885,
  "date": "1998-09-25",
  "favorite": {"wish": 53, "done": 128, "doing": 6, "on_hold": 7, "dropped": 2},
  "series": false
}
```

---

## 2. 人物 (Person)

**表名**: `person`

| 字段 | 类型 | 含义 |
|------|------|------|
| `id` | integer | 人物 ID |
| `name` | string | 人物名 |
| `type` | integer | 类型：1=个人, 2=公司, 3=组合 |
| `career` | array of strings | 人物职业列表（如 `artist`, `seiyu`, `producer`） |
| `infobox` | string | 原始 **wiki** 字符串 |
| `summary` | string | 人物简介 |
| `comments` | integer | 评论/吐槽数 |
| `collects` | integer | 收藏数 |

**示例**:
```json
{
  "id": 1,
  "name": "水樹奈々",
  "type": 1,
  "career": ["artist", "seiyu"],
  "infobox": "{{Infobox Crt\r\n|简体中文名= 水树奈奈\r\n...}}",
  "summary": "原名 近藤 奈々，日本女性声优兼歌手...",
  "comments": 3,
  "collects": 14
}
```

---

## 3. 角色 (Character)

**表名**: `character`

| 字段 | 类型 | 含义 |
|------|------|------|
| `id` | integer | 角色 ID |
| `role` | integer | 角色类型：1=角色, 2=机体, 3=组织, 4=... |
| `name` | string | 角色名 |
| `infobox` | string | 原始 **wiki** 字符串 |
| `summary` | string | 角色简介 |
| `comments` | integer | 评论/吐槽数 |
| `collects` | integer | 收藏数 |

**示例**:
```json
{
  "id": 1,
  "role": 1,
  "name": "ルルーシュ・ランペルージ",
  "infobox": "{{Infobox Crt\r\n|简体中文名= 鲁路修·兰佩路基\r\n...}}",
  "summary": "鲁路修·兰佩洛基是日本动画《Code Geass 反叛的鲁路修》中的主角。...",
  "comments": 183,
  "collects": 1214
}
```

---

## 4. 章节 (Episode)

**表名**: `episode`

| 字段 | 类型 | 含义 |
|------|------|------|
| `id` | integer | 章节 ID |
| `name` | string | 章节名称 |
| `name_cn` | string | 章节简体中文名 |
| `description` | string | 章节介绍 |
| `airdate` | string (date) | 播出时间 |
| `disc` | integer | 该章节存在于第几张光盘 |
| `duration` | string | 播放时长（如 `"24m"`） |
| `subject_id` | integer | 所属作品 ID |
| `sort` | integer | 序话，该章节是第几集 |
| `type` | integer | 类型：0=正篇, 1=特别篇, 2=OP, 3=ED, 4=Trailer, 5=MAD, 6=其他 |

**示例**:
```json
{
  "id": 2,
  "name": "ギアス 狩り",
  "name_cn": "Geass 狩猎",
  "description": "シナリオ/大河内 一楼...",
  "airdate": "2008-07-12",
  "disc": 0,
  "duration": "24m",
  "subject_id": 8,
  "sort": 14,
  "type": 0
}
```

---

## 5. 条目之间的关联 (Subject-relations)

**表名**: `subject_relations`

| 字段 | 类型 | 含义 |
|------|------|------|
| `subject_id` | integer | 作品 ID |
| `relation_type` | integer | 关联类型（如 1=前传, 4002=平台, 4006=衍生等） |
| `related_subject_id` | integer | 关联作品 ID |
| `order` | integer | 关联排序 |

**示例**:
```json
{
  "subject_id": 1,
  "relation_type": 1,
  "related_subject_id": 296317,
  "order": 0
}
```

---

## 6. 条目与角色的关联 (Subject-characters)

**表名**: `subject_characters`

| 字段 | 类型 | 含义 |
|------|------|------|
| `character_id` | integer | 角色 ID |
| `subject_id` | integer | 作品 ID |
| `type` | integer | 角色类型：1=主角, 2=配角, 3=客串 |
| `order` | integer | 作品角色列表排序：按 (`type`, `order`) 排序，不保证 `order` 连续 |

**示例**:
```json
{
  "character_id": 68911,
  "subject_id": 2,
  "type": 1,
  "order": 0
}
```

---

## 7. 条目与人物的关联 (Subject-persons)

**表名**: `subject_persons`

| 字段 | 类型 | 含义 |
|------|------|------|
| `person_id` | integer | 人物 ID |
| `subject_id` | integer | 作品 ID |
| `position` | integer | 担任职位（如 2004=作者, 2001=原作, 3001=声优 等） |
| `appear_eps` | string | 参与章节（可能为空字符串） |

**示例**:
```json
{
  "person_id": 45228,
  "subject_id": 1,
  "position": 2004,
  "appear_eps": ""
}
```

---

## 8. 人物与角色的关联 (Person-characters)

**表名**: `person_characters`

| 字段 | 类型 | 含义 |
|------|------|------|
| `person_id` | integer | 人物 ID |
| `subject_id` | integer | 条目 ID（作品 ID） |
| `character_id` | integer | 对应条目中的角色 ID |
| `type` | integer | 关联类型（如 0=配音/演绎） |
| `summary` | string | 概要说明 |

**示例**:
```json
{
  "person_id": 1,
  "subject_id": 292,
  "character_id": 296,
  "type": 0,
  "summary": ""
}
```

---

## 9. 人物之间或角色之间的关联 (Person-relations)

**表名**: `person_relations`

| 字段 | 类型 | 含义 |
|------|------|------|
| `person_type` | string | 实体类型：`"prsn"`=现实人物, `"crt"`=虚拟角色 |
| `person_id` | integer | 人物/角色 ID |
| `related_person_id` | integer | 关联人物/角色 ID |
| `relation_type` | integer | 关联类型（如 2006=同学, 2025=恋人 等） |
| `spoiler` | boolean | 是否剧透 |
| `ended` | boolean | 是否已结束 |

**示例**:
```json
{
  "person_type": "crt",
  "person_id": 1,
  "related_person_id": 21808,
  "relation_type": 2006,
  "spoiler": false,
  "ended": false
}
```

---

## 补充说明

- **wiki 原始字符串的语法与解析方式**，可参照:
  - [`bangumi/wiki-parser-go`](https://github.com/bangumi/wiki-parser-go)
  - [`bangumi/wiki-parser`](https://github.com/bangumi/wiki-parser)
  - [`wiki-parser-py`](https://github.com/bangumi/wiki-parser-py)
  - [`bangumi/wiki-syntax-spec`](https://github.com/bangumi/wiki-syntax-spec)

- **relation, platform, staff 等常量对应关系**的 yaml 文件见 [`bangumi/common`](https://github.com/bangumi/common)。

- 数据更新频率：**每周三凌晨五点 (GMT+8)**。

- 当前数据版本：`dump-2026-04-14.210430Z`。
