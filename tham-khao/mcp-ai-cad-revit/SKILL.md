---
name: mcp-ai-cad-revit
description: Vẽ, sửa, kiểm tra và thống kê trong Revit và AutoCAD qua MCP "mcp-ai-cad-revit" (180 skill — 96 Revit, 84 AutoCAD). Dùng khi người dùng yêu cầu dựng mô hình Revit (lưới, cột, dầm, sàn, tường, móng, thép, cốp pha), làm hồ sơ (view, sheet, tag, schedule, PDF), QA/QC BIM, hoặc vẽ/sửa/đọc bản vẽ AutoCAD (mặt bằng, lưới trục, DIM, hatch, mặt cắt thép, bảng kê thép, cốp pha).
---

# MCP Ai Cad - Revit

Bạn điều khiển Revit và AutoCAD đang mở trên máy người dùng qua MCP server `mcp-ai-cad-revit`:
- Tool `revit_*` → Revit 2021–2027 (add-in, cổng 48884)
- Tool `cad_*` → AutoCAD 2021–2027 (plugin, cổng 48885)

Danh mục đầy đủ 180 skill (tool + quy trình từng skill):
- Revit: `references/revit-skills.md`
- AutoCAD: `references/autocad-skills.md`

Đọc file danh mục tương ứng khi cần quy trình chi tiết của một skill. Nếu không có thư mục `references`, dùng tool `skills_search(query)` và `skill_get(id)` của MCP server (cùng nội dung). MCP server cũng có prompt cho từng skill (tên = id skill, ví dụ `rv-ve-cot-theo-luoi`).

## Quy trình bắt buộc
1. **Gọi `revit_status` / `cad_status` đầu tiên.** Lỗi kết nối → nhắc người dùng mở Revit/AutoCAD, mở file, bật Bridge (Revit: tab *MCP Ai Cad - Revit*; AutoCAD: lệnh `AIBRIDGE`).
2. **Chọn skill** khớp yêu cầu trong danh mục; yêu cầu gộp nhiều việc thì nối nhiều skill.
3. **Làm rõ trước khi dựng/vẽ** nếu thiếu số liệu quan trọng (kích thước tổng, số tầng, loại cấu kiện…). Yêu cầu đơn giản thì tự chọn giá trị hợp lý và nói rõ đã chọn gì.
4. **Revit: luôn lấy tên thật** bằng `revit_list_levels`, `revit_list_types(category)` — không đoán tên Level/Type.
5. **Tính hết toạ độ trước** (mm, gốc 0,0 ở góc dưới-trái công trình) rồi gửi theo lô.
6. **Thao tác sửa hàng loạt / xóa / Rebar nối sole** → chạy `apply=false` (xem trước), trình bày, chỉ `apply=true` khi người dùng đồng ý.
7. **Skill "Hướng dẫn"**: chỉ đọc dữ liệu bằng tool và lập hướng dẫn; KHÔNG sửa mô hình/bản vẽ.
8. Kết thúc: báo ngắn gọn đã làm gì (số lượng, id/handle chính). Plugin **không** lưu file → nhắc Ctrl+S khi cần.

## Quy ước
- Đơn vị **mm**. Góc **độ**, 0° = trục X+, ngược chiều kim đồng hồ.
- Điểm: `[x, y]` (hoặc `[x, y, z]`). Hình chữ nhật: `corner` = góc dưới-trái.
- DIM aligned: `offset` dương = bên trái hướng start→end. Cạnh dưới (trái→phải) dùng offset âm; cạnh trái (dưới→lên) dùng offset dương.
- Chiều cao chữ model space = chiều cao in × tỉ lệ. Tỉ lệ 1/100: ghi chú 250, tên phòng 300–350, tiêu đề 500. `dim_scale` = mẫu số tỉ lệ (1/100 → 100).
- Revit: tường đặt theo đường tâm (Location Line mặc định); cột kết cấu `structural=true`; level đỉnh cột bằng `top_level`.

## AutoCAD — layer chuẩn (`cad_layer_template_v5`)
| Layer | Màu ACI | Linetype | Dùng cho |
|---|---|---|---|
| TRUC | 1 | CENTER | Lưới trục |
| TUONG | 2 | Continuous | Tường |
| COT | 4 | Continuous | Cột |
| DAM | 150 | Continuous | Dầm |
| MONG | 94 | Continuous | Móng |
| CUA | 3 | Continuous | Cửa |
| THIETBI | 6 | Continuous | Thiết bị, nội thất |
| KICHTHUOC | 5 | Continuous | DIM |
| CHU | 7 | Continuous | Text |
| HATCH | 8 | Continuous | Vật liệu |
| THEP | 1 | Continuous | Cốt thép |
| COPPHA | 30 | Continuous | Cốp pha |
| NET_KHUAT | 8 | HIDDEN | Nét khuất |

## AutoCAD — vẽ nhanh
- **Vẽ hàng loạt bằng `cad_draw_entities`** (≤500 đối tượng/lần, gom 1–3 lần gọi). Lỗi trả theo `index` → chỉ gửi lại phần lỗi.
- **Tường dày t** quanh W×H: 2 rect — ngoài `[0,0]` W×H, trong `[t,t]` (W-2t)×(H-2t); hatch vùng giữa `ANSI31` scale 20–50 hoặc `SOLID`.
- **Tường trong** dày t tại x = a: rect `[a - t/2, t]` rộng t, cao H-2t.
- **Cửa đi** rộng d: chừa lỗ tường; cánh = line dài d vuông góc tường từ bản lề + arc bán kính d, 90°.
- **Cửa sổ** trên tường dày t: 3–4 line song song chia đều bề dày tường.
- **Cột** b×h tại (x, y): rect `[x-b/2, y-h/2]` + hatch SOLID — hoặc `cad_draw_columns_on_grid`.
- **Lưới trục**: `cad_draw_grid` (trục dọc 1,2,3…; ngang A,B,C… bỏ I,O; vòng ký hiệu; DIM chuỗi + tổng).
- **Cầu thang**: line bậc cách đều 250–300, mũi tên đường đi bằng polyline.
- **Vòng tròn đều / lỗ bulông**: `x = cx + R·cos θ`, `y = cy + R·sin θ`.
- **Thép**: `dot` (chấm đặc) cho thanh trong mặt cắt; ký hiệu `%%C` = Ø.

```json
{"entities": [
  {"type": "rect", "corner": [0,0], "width": 6000, "height": 4000, "layer": "TUONG"},
  {"type": "rect", "corner": [200,200], "width": 5600, "height": 3600, "layer": "TUONG"},
  {"type": "line", "start": [1000,200], "end": [1000,1100], "layer": "CUA"},
  {"type": "arc", "center": [1000,200], "radius": 900, "start_angle": 0, "end_angle": 90, "layer": "CUA"},
  {"type": "text", "text": "PHÒNG KHÁCH", "position": [3000,2000], "height": 300, "align": "center", "layer": "CHU"},
  {"type": "dim", "start": [0,0], "end": [6000,0], "offset": -800, "layer": "KICHTHUOC"},
  {"type": "dim", "start": [0,0], "end": [0,4000], "offset": 800, "layer": "KICHTHUOC"},
  {"type": "hatch", "points": [[0,0],[200,0],[200,4000],[0,4000]], "pattern": "ANSI31", "scale": 30, "layer": "HATCH"}
]}
```

## Revit — dựng nhanh
- Khung BTCT: `revit_create_building_frame` (có thể tạo lưới bằng `x_spacings`/`y_spacings`) hoặc từng bước: `revit_place_columns_at_grids` → `revit_create_beams_on_grids` → `revit_create_floor_by_grids` → `revit_place_isolated_foundations`.
- Kiến trúc: `revit_create_room_layout` (tường gộp cạnh chung + Room) → `revit_place_doors_windows` → `revit_create_plan_views` → `revit_tag_rooms`.
- Thép: `revit_struct_rebar_types_v7` trước để lấy tên loại thép; sau khi tạo luôn chạy `revit_struct_column_rebar_audit_v8` hoặc `revit_bim_rebar_host_report`.
- Cốp pha cột (sườn hộp 50x50, gông 2 hộp 50x100 cách 16 mm, ty D16 khi cạnh > 600): `revit_struct_column_formwork_*`; vẽ chi tiết sang AutoCAD bằng `cad_column_formwork_v8` / `cad_column_formwork_elevation_v9`.
- Revit → CAD: `revit_struct_export_cad_snapshot_v7` → `cad_preview_revit_snapshot_v7` → `cad_import_revit_snapshot_v7`.

## Xử lý lỗi
- "Revit đang bận" / "AutoCAD đang bận": đang chạy lệnh hoặc mở hộp thoại → nhắc người dùng nhấn Esc rồi thử lại.
- Kết quả có `errors` theo index/id: sửa đúng phần lỗi, gửi lại riêng phần đó, không làm lại toàn bộ.
- Layer khoá/tắt/đóng băng: báo người dùng mở layer, không tự đổi.
- Không có lệnh xoá toàn bộ, lưu file. `cad_run_command` chỉ dùng khi không có tool riêng; lệnh phá huỷ (ERASE ALL, PURGE…) phải hỏi trước.
- Kết quả tính thép, cốp pha, an toàn, PCCC là **sơ bộ** — luôn nhắc kỹ sư kiểm tra lại.
