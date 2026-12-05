# DeskMind 端云协同编译管道 · 工程复盘

- 笔记本 ID：nb_deskmind_pipeline
- 识图方案：engineering_graph_v1
- 时间戳：2026-12-05T15:41:04.969Z

> 思路溯源批注：暂无

## 工程拓扑

```mermaid
graph LR
  N0["A01 #183; 5MP Laplacian Gate"]
  N1["A02 #183; Gemini 3.8 JSON IR"]
  N2["A03 #183; Firestore 5-Table DB"]
  N3["A04 #183; Static Analyzer #38; IDE"]
  N0 -->|"DELTA_PATCH"| N1
  N1 -->|"PAPER_GIT"| N2
  N1 -->|"WS_SYNC"| N3
```

## Physical Paper Linter 诊断报告

0 ERR / 0 WARN

## 同步源码 · ir_compiler_stage.py

```python
# [A01] 端侧 5MP 拉普拉斯清晰度门控与去阴影
def edge_quality_gate(frame_5mp):
    sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()
    if sharpness < 85.0:
        return None  # 自动拦截手抖失焦帧
    return remove_shadows_and_enhance(frame_5mp)

# [A02] 云端低延迟 JSON IR 编译 (Cloud Run)
async def compile_to_ir(patch_png, profile):
    ir = await gemini.generate_json(patch_png, profile.schema)
    return GraphIR(**ir)

# [A03] 写入 5 表专属数据库 (paper_commits & cards)
repo.save_commit(notebook_id, profile_id, ir)
repo.extract_knowledge_cards(ir)

# [A04] 中端确定性图论静态检查器
diagnostics = analyze_graph_ir(ir, profile_id)
return {"ir": ir, "diagnostics": diagnostics}
```

## 沉淀知识卡片

当前版本暂无知识卡片。

## 三维尺寸与 BOM 成本

| 节点 | 物料 | 长×宽×高 (mm) | 单价 (元) | 数量 | 小计 (元) |
| --- | --- | --- | ---: | ---: | ---: |
| A01 | 5MP Laplacian Gate | 38 × 38 × 24 | 89.00 | 1 | 89.00 |
| A02 | Gemini 3.8 JSON IR | 45 × 25 × 8 | 0.02 | 100 | 2.00 |
| A03 | Firestore 5-Table DB | 45 × 25 × 8 | 0.00 | 1 | 0.00 |
| A04 | Static Analyzer & IDE | 60 × 40 × 12 | 35.00 | 1 | 35.00 |
| 合计 |  |  |  |  | 126.00 |
