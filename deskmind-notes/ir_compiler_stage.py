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