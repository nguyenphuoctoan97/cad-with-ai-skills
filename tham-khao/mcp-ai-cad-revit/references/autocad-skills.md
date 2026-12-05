# Danh mục skill AutoCAD (84)

Trạng thái: **Tool** = AI thao tác bằng tool; **Hướng dẫn** = chỉ đọc dữ liệu và lập hướng dẫn, KHÔNG sửa mô hình/bản vẽ.


## Chung

### Tự động chọn  `cad-tu-dong-chon` · Tool
- Tool: (chọn theo yêu cầu)
- Quy trình: Đọc yêu cầu, chọn skill phù hợp nhất trong danh mục AutoCAD; nếu không rõ thì hỏi 1 câu. Luôn gọi cad_status trước.

### Thông tin DWG hiện hành  `cad-thong-tin-dwg-hien-hanh` · Tool
- Tool: `cad_status`, `cad_drawing_summary`
- Quy trình: cad_status → cad_drawing_summary.

### Danh sách đối tượng  `cad-danh-sach-doi-tuong` · Tool
- Tool: `cad_list_entities`, `cad_get_entity`
- Quy trình: cad_list_entities(layer, type) → cad_get_entity cho đối tượng cần xem.

### Thuộc tính theo handle  `cad-thuoc-tinh-theo-handle` · Tool
- Tool: `cad_get_entity`, `cad_list_entities`
- Quy trình: cad_get_entity(handles) → cad_list_entities nếu cần ngữ cảnh.

### Tổng hợp bản vẽ  `cad-tong-hop-ban-ve` · Tool
- Tool: `cad_drawing_summary`, `cad_layer_entity_report_v5`, `cad_count_block_references`
- Quy trình: cad_drawing_summary → cad_layer_entity_report_v5 → cad_count_block_references.


## QA/QC

### Tìm LINE trùng  `cad-tim-line-trung` · Tool
- Tool: `cad_find_duplicate_lines`, `cad_list_entities`
- Quy trình: cad_find_duplicate_lines(tolerance) → báo số nét trùng → hỏi rồi mới cad_delete_entities(delete_candidates).

### Tìm nét rất ngắn  `cad-tim-net-rat-ngan` · Tool
- Tool: `cad_find_short_lines_v5`, `cad_status`
- Quy trình: cad_status → cad_find_short_lines_v5(min_length).

### Polyline còn hở  `cad-polyline-con-ho` · Tool
- Tool: `cad_open_polyline_report`, `cad_get_entity`
- Quy trình: cad_open_polyline_report → cad_get_entity các đối tượng gần kín.

### TEXT quá nhỏ  `cad-text-qua-nho` · Tool
- Tool: `cad_find_small_text_v5`, `cad_status`
- Quy trình: cad_status → cad_find_small_text_v5(min_height = chiều cao in × tỉ lệ).

### Dimension bị override  `cad-dimension-bi-override` · Tool
- Tool: `cad_dim_overrides_report_v5`
- Quy trình: cad_dim_overrides_report_v5 → liệt kê text ghi đè/DIMSCALE lệch.

### Kiểm tra layer tổng thể  `cad-kiem-tra-layer-tong-the` · Tool
- Tool: `cad_list_layers`, `cad_layer_entity_report_v5`
- Quy trình: cad_list_layers → cad_layer_entity_report_v5 → layer rỗng, layer tắt/khóa, đối tượng ở layer 0.

### Kiểm tra block và attribute  `cad-kiem-tra-block-va-attribute` · Tool
- Tool: `cad_count_block_references`, `cad_get_block_attributes`
- Quy trình: cad_count_block_references → cad_get_block_attributes (attribute trống).

### Kiểm tra kết cấu DWG sơ bộ  `cad-kiem-tra-ket-cau-dwg-so-bo` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_status`, `cad_count_block_references`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary + cad_status + cad_count_block_references → nhận xét layer/ký hiệu/DIM kết cấu.

### Kiểm tra tổng hợp nhiều lỗi  `cad-kiem-tra-tong-hop-nhieu-loi` · Tool
- Tool: `cad_find_duplicate_lines`, `cad_find_short_lines_v5`, `cad_open_polyline_report`, `cad_find_small_text_v5`, `cad_dim_overrides_report_v5`
- Quy trình: Chạy cad_find_duplicate_lines, cad_find_short_lines_v5, cad_open_polyline_report, cad_find_small_text_v5, cad_dim_overrides_report_v5 → bảng lỗi + đề xuất sửa.


## Vẽ 2D

### Vẽ đường LINE  `cad-ve-duong-line` · Tool
- Tool: `cad_status`, `cad_draw_line`
- Quy trình: cad_status → cad_draw_line (nhiều nét: cad_draw_entities).

### Vẽ POLYLINE  `cad-ve-polyline` · Tool
- Tool: `cad_status`, `cad_draw_polyline`
- Quy trình: cad_status → cad_draw_polyline(points, closed).

### Vẽ hình chữ nhật  `cad-ve-hinh-chu-nhat` · Tool
- Tool: `cad_status`, `cad_draw_rectangle`
- Quy trình: cad_status → cad_draw_rectangle(x, y, width, height).

### Vẽ đường tròn  `cad-ve-duong-tron` · Tool
- Tool: `cad_status`, `cad_draw_circle`
- Quy trình: cad_status → cad_draw_circle.

### Vẽ ARC  `cad-ve-arc` · Tool
- Tool: `cad_status`, `cad_draw_arc`
- Quy trình: cad_status → cad_draw_arc(center, radius, start_angle, end_angle).

### Hatch Polyline kín  `cad-hatch-polyline-kin` · Tool
- Tool: `cad_hatch_polyline`, `cad_get_entity`
- Quy trình: cad_get_entity xác nhận kín → cad_hatch_polyline(handles, pattern, scale).

### Ghi TEXT một dòng  `cad-ghi-text-mot-dong` · Tool
- Tool: `cad_add_text`, `cad_status`
- Quy trình: cad_status → cad_add_text (chiều cao = cao in × tỉ lệ, 1/100: 250).

### Ghi MTEXT nhiều dòng  `cad-ghi-mtext-nhieu-dong` · Tool
- Tool: `cad_add_mtext`, `cad_status`
- Quy trình: cad_status → cad_add_mtext(position, text, height, width).

### Chèn block có sẵn  `cad-chen-block-co-san` · Tool
- Tool: `cad_list_blocks`, `cad_insert_block`
- Quy trình: cad_list_blocks → cad_insert_block(name, x, y, scale, rotation_deg).


## Chỉnh sửa

### Di chuyển theo vector  `cad-di-chuyen-theo-vector` · Tool
- Tool: `cad_move_entities`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_move_entities(handles, vector).

### Copy đối tượng  `cad-copy-doi-tuong` · Tool
- Tool: `cad_copy_entities`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_copy_entities(handles, vector, count).

### Xoay đối tượng  `cad-xoay-doi-tuong` · Tool
- Tool: `cad_rotate_entities`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_rotate_entities(handles, base, angle).

### Đối xứng Copy  `cad-doi-xung-copy` · Tool
- Tool: `cad_mirror_copy`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_mirror_copy(handles, p1, p2).

### Thay tỷ lệ hình học  `cad-thay-ty-le-hinh-hoc` · Tool
- Tool: `cad_scale_entities`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_scale_entities(handles, base, factor).

### OFFSET đường  `cad-offset-duong` · Tool
- Tool: `cad_offset_entities`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_offset_entities(handles, distance).

### Chuyển layer cho đối tượng  `cad-chuyen-layer-cho-doi-tuong` · Tool
- Tool: `cad_set_entity_layer`, `cad_list_layers`, `cad_get_entity`
- Quy trình: cad_list_layers → cad_set_entity_layer(handles, layer).

### Đổi màu đối tượng  `cad-doi-mau-doi-tuong` · Tool
- Tool: `cad_set_entity_color`, `cad_get_entity`
- Quy trình: cad_get_entity → cad_set_entity_color(handles, color ACI).

### Đóng Polyline hở  `cad-dong-polyline-ho` · Tool
- Tool: `cad_open_polyline_report`, `cad_close_polylines_v5`
- Quy trình: cad_open_polyline_report → cad_close_polylines_v5(apply=false) → duyệt → apply=true.

### Thay TEXT hàng loạt  `cad-thay-text-hang-loat` · Tool
- Tool: `cad_find_text`, `cad_replace_text_batch`
- Quy trình: cad_find_text(query) → cad_replace_text_batch(apply=false) → duyệt → apply=true.

### Sửa Attribute block  `cad-sua-attribute-block` · Tool
- Tool: `cad_get_block_attributes`, `cad_set_block_attribute`
- Quy trình: cad_get_block_attributes → cad_set_block_attribute(tag, value, name|handles).


## Kết cấu 2D

### Vẽ lưới trục công trình  `cad-ve-luoi-truc-cong-trinh` · Tool
- Tool: `cad_status`, `cad_draw_grid`, `cad_create_layer`
- Quy trình: cad_status → cad_layer_template_v5 → cad_draw_grid(x_spacings, y_spacings) — trục dọc số, ngang chữ, có DIM.

### Vẽ cột theo trục  `cad-ve-cot-theo-truc` · Tool
- Tool: `cad_draw_grid`, `cad_draw_columns_on_grid`, `cad_status`
- Quy trình: cad_draw_grid (nếu chưa có) → cad_draw_columns_on_grid(b, h, cùng spacings hoặc đọc layer TRUC).

### Sơ đồ thép sàn hai phương  `cad-so-do-thep-san-hai-phuong` · Tool
- Tool: `cad_draw_slab_rebar_scheme`, `cad_status`
- Quy trình: cad_status → cad_draw_slab_rebar_scheme(corner, width, height, bar_x, bar_y) cho từng ô sàn.

### Đo nhịp và vị trí cột  `cad-do-nhip-va-vi-tri-cot` · Tool
- Tool: `cad_distance_between_points`, `cad_draw_grid`, `cad_status`
- Quy trình: cad_distance_between_points giữa các giao trục/cột → bảng nhịp; cad_draw_grid nếu cần vẽ lại.

### Mặt bằng bố trí móng  `cad-mat-bang-bo-tri-mong` · Tool
- Tool: `cad_draw_grid`, `cad_draw_rectangle`, `cad_create_layer`
- Quy trình: cad_draw_grid → cad_draw_entities (rect móng layer MONG + cột) → DIM bằng cad_chain_dimensions.

### Ký hiệu vị trí dầm  `cad-ky-hieu-vi-tri-dam` · Tool
- Tool: `cad_draw_line`, `cad_draw_polyline`, `cad_create_layer`
- Quy trình: cad_layer_template_v5 → cad_draw_entities (2 line dầm layer DAM + text tên dầm).


## Layer & chuẩn

### Tạo layer riêng  `cad-tao-layer-rieng` · Tool
- Tool: `cad_create_layer`, `cad_list_layers`
- Quy trình: cad_list_layers → cad_create_layer(name, color).

### Áp bộ layer chuẩn Khorevit  `cad-ap-bo-layer-chuan-khorevit` · Tool
- Tool: `cad_layer_template_v5`, `cad_list_layers`
- Quy trình: cad_layer_template_v5 → cad_list_layers.

### Đếm đối tượng theo layer  `cad-dem-doi-tuong-theo-layer` · Tool
- Tool: `cad_layer_entity_report_v5`, `cad_list_layers`
- Quy trình: cad_layer_entity_report_v5.

### Định vị đối tượng sai layer  `cad-dinh-vi-doi-tuong-sai-layer` · Tool
- Tool: `cad_list_entities`, `cad_get_entity`, `cad_layer_entity_report_v5`
- Quy trình: cad_layer_entity_report_v5 → cad_list_entities(layer) → cad_get_entity → đề xuất cad_set_entity_layer.


## Ghi chú & DIM

### Ghi kích thước một đoạn  `cad-ghi-kich-thuoc-mot-doan` · Tool
- Tool: `cad_add_aligned_dimension`, `cad_distance_between_points`
- Quy trình: cad_distance_between_points → cad_add_aligned_dimension(start, end, offset, dim_scale).

### Ghi kích thước chuỗi  `cad-ghi-kich-thuoc-chuoi` · Tool
- Tool: `cad_chain_dimensions`, `cad_status`
- Quy trình: cad_status (DIMSCALE) → cad_chain_dimensions(points, direction, offset, total).

### Tìm nội dung TEXT  `cad-tim-noi-dung-text` · Tool
- Tool: `cad_find_text`
- Quy trình: cad_find_text(query, regex).

### Chuẩn hóa cỡ chữ  `cad-chuan-hoa-co-chu` · Hướng dẫn
- Tool: `cad_find_small_text_v5`, `cad_find_text`
- Quy trình: CHỈ HƯỚNG DẪN: cad_find_small_text_v5 + cad_find_text → đề xuất chiều cao chuẩn theo tỉ lệ, text style.

### Kiểm tra tỷ lệ ghi kích thước  `cad-kiem-tra-ty-le-ghi-kich-thuoc` · Hướng dẫn
- Tool: `cad_dim_overrides_report_v5`, `cad_status`
- Quy trình: CHỈ HƯỚNG DẪN: cad_dim_overrides_report_v5 + cad_status → hướng dẫn DIMSCALE/annotative.


## Block

### Thống kê block insert  `cad-thong-ke-block-insert` · Tool
- Tool: `cad_count_block_references`, `cad_list_blocks`
- Quy trình: cad_count_block_references → cad_list_blocks.

### Kiểm tra Attribute  `cad-kiem-tra-attribute` · Tool
- Tool: `cad_get_block_attributes`, `cad_count_block_references`
- Quy trình: cad_get_block_attributes → cad_count_block_references.

### Đọc block theo tên  `cad-doc-block-theo-ten` · Tool
- Tool: `cad_list_blocks`, `cad_get_block_attributes`
- Quy trình: cad_list_blocks → cad_get_block_attributes(name).


## Thống kê

### Bóc chiều dài đường theo layer  `cad-boc-chieu-dai-duong-theo-layer` · Tool
- Tool: `cad_layer_length_report`, `cad_status`
- Quy trình: cad_status → cad_layer_length_report(layers).

### Bóc diện tích Polyline/Hatch  `cad-boc-dien-tich-polyline-hatch` · Tool
- Tool: `cad_measure_entities`, `cad_get_entity`, `cad_status`
- Quy trình: cad_list_entities → cad_measure_entities(handles|layer) → tổng m².

### Đo nhiều đối tượng  `cad-do-nhieu-doi-tuong` · Tool
- Tool: `cad_measure_entities`, `cad_list_entities`
- Quy trình: cad_list_entities → cad_measure_entities.

### Đếm số block  `cad-dem-so-block` · Tool
- Tool: `cad_count_block_references`, `cad_list_blocks`
- Quy trình: cad_count_block_references(name).

### Đo khoảng cách hai điểm  `cad-do-khoang-cach-hai-diem` · Tool
- Tool: `cad_distance_between_points`, `cad_status`
- Quy trình: cad_distance_between_points(p1, p2).

### Bảng tổng hợp DWG  `cad-bang-tong-hop-dwg` · Tool
- Tool: `cad_drawing_summary`, `cad_layer_entity_report_v5`, `cad_layer_length_report`, `cad_count_block_references`
- Quy trình: cad_drawing_summary + cad_layer_entity_report_v5 + cad_layer_length_report + cad_count_block_references → 1 bảng.


## Hướng dẫn chuyên sâu

### Triển khai thép dầm/cột/móng TCVN  `cad-trien-khai-thep-dam-cot-mong-tcvn` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_status`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary → quy trình mặt cắt/mặt đứng/bảng thép; có thể dùng cad_column_section_v8, cad_beam_elevation_v9, cad_rebar_bbs_table_v10.

### Bản vẽ cốp pha thi công  `cad-ban-ve-cop-pha-thi-cong` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_list_layers`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary + cad_list_layers → trình tự bản vẽ cốp pha; có thể dùng cad_column_formwork_v8 / _elevation_v9.

### Giàn giáo & biện pháp  `cad-gian-giao-bien-phap` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_status`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary + cad_status → nội dung bản vẽ biện pháp giàn giáo.

### Phân tích tải trọng kết cấu  `cad-phan-tich-tai-trong-ket-cau` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_status`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary → hướng dẫn tổ hợp tải TCVN 2737; không thay thế tính toán.

### Bản vẽ kiến trúc hoàn thiện  `cad-ban-ve-kien-truc-hoan-thien` · Hướng dẫn
- Tool: `cad_list_entities`, `cad_list_layers`
- Quy trình: CHỈ HƯỚNG DẪN: cad_list_entities + cad_list_layers → checklist bản vẽ hoàn thiện.

### Bản vẽ MEP điện/nước/HVAC  `cad-ban-ve-mep-dien-nuoc-hvac` · Hướng dẫn
- Tool: `cad_list_layers`, `cad_drawing_summary`
- Quy trình: CHỈ HƯỚNG DẪN: cad_list_layers + cad_drawing_summary → chuẩn layer/ký hiệu MEP.

### Hệ thống hạ tầng, đường, thoát nước  `cad-he-thong-ha-tang-duong-thoat-nuoc` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_status`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary + cad_status → nội dung bản vẽ hạ tầng.

### Dựng block mới có Attribute  `cad-dung-block-moi-co-attribute` · Hướng dẫn
- Tool: `cad_list_blocks`, `cad_count_block_references`
- Quy trình: CHỈ HƯỚNG DẪN: cad_list_blocks + cad_count_block_references → hướng dẫn BLOCK/ATTDEF/BATTMAN (tool không tạo block).

### Purge/Overkill/audit DWG  `cad-purge-overkill-audit-dwg` · Hướng dẫn
- Tool: `cad_find_duplicate_lines`, `cad_layer_entity_report_v5`
- Quy trình: CHỈ HƯỚNG DẪN: cad_find_duplicate_lines + cad_layer_entity_report_v5 → hướng dẫn PURGE, OVERKILL, AUDIT (người dùng tự chạy).

### Quản lý Xref và Sheet Set  `cad-quan-ly-xref-va-sheet-set` · Hướng dẫn
- Tool: `cad_status`, `cad_list_entities`
- Quy trình: CHỈ HƯỚNG DẪN: cad_status + cad_list_entities → hướng dẫn XREF, SSM.

### Xuất PDF/DXF/DWG hàng loạt  `cad-xuat-pdf-dxf-dwg-hang-loat` · Hướng dẫn
- Tool: `cad_status`, `cad_drawing_summary`
- Quy trình: CHỈ HƯỚNG DẪN: cad_status + cad_drawing_summary → hướng dẫn PUBLISH/plot (plugin không in/lưu file).

### So sánh 2 bản vẽ DWG  `cad-so-sanh-2-ban-ve-dwg` · Hướng dẫn
- Tool: `cad_drawing_summary`, `cad_list_entities`
- Quy trình: CHỈ HƯỚNG DẪN: cad_drawing_summary + cad_list_entities của từng bản → hướng dẫn DWG Compare.

### Đọc Revit và đồng bộ AutoCAD  `cad-doc-revit-va-dong-bo-autocad` · Hướng dẫn
- Tool: `cad_status`, `cad_drawing_summary`
- Quy trình: CHỈ HƯỚNG DẪN: cad_status + cad_drawing_summary; luồng tự động: revit_struct_export_cad_snapshot_v7 → cad_import_revit_snapshot_v7.

### Lập bảng thống kê Excel  `cad-lap-bang-thong-ke-excel` · Hướng dẫn
- Tool: `cad_layer_length_report`, `cad_count_block_references`
- Quy trình: CHỈ HƯỚNG DẪN: cad_layer_length_report + cad_count_block_references → trình bày bảng để dán Excel / DATAEXTRACTION.

### Lập trình AutoLISP/.NET tùy biến  `cad-lap-trinh-autolisp-net-tuy-bien` · Hướng dẫn
- Tool: `cad_status`, `cad_list_layers`
- Quy trình: CHỈ HƯỚNG DẪN: cad_status + cad_list_layers → viết mẫu LISP/.NET theo yêu cầu.


## Trao đổi Revit-CAD

### Xem trước snapshot Revit kết cấu  `cad-xem-truoc-snapshot-revit-ket-cau` · Tool
- Tool: `cad_status`, `cad_preview_revit_snapshot_v7`
- Quy trình: cad_status → cad_preview_revit_snapshot_v7.

### Nhập sơ đồ 2D từ Revit  `cad-nhap-so-do-2d-tu-revit` · Tool
- Tool: `cad_status`, `cad_preview_revit_snapshot_v7`, `cad_import_revit_snapshot_v7`
- Quy trình: cad_status → cad_preview_revit_snapshot_v7 → cad_layer_template_v5 → cad_import_revit_snapshot_v7(origin, include).


## Kết cấu 2D

### Mặt cắt thép cột V8  `cad-mat-cat-thep-cot-v8` · Tool
- Tool: `cad_status`, `cad_column_section_v8`
- Quy trình: cad_status → cad_column_section_v8(b, h, bars_x, bars_y, bar_dia, stirrup_dia).


## Biện pháp thi công

### Sơ đồ cốp pha cột V8  `cad-so-do-cop-pha-cot-v8` · Tool
- Tool: `cad_status`, `cad_column_formwork_v8`
- Quy trình: cad_status → cad_column_formwork_v8(b, h) — ván 18, sườn 50x50, gông 2 hộp 50x100 cách 16, ty D16 khi cạnh > 600.


## Kết cấu 2D

### Lưới thép móng đơn V8  `cad-luoi-thep-mong-don-v8` · Tool
- Tool: `cad_status`, `cad_foundation_rebar_plan_v8`
- Quy trình: cad_status → cad_foundation_rebar_plan_v8(length, width, bar_x, bar_y).


## Thống kê

### Bảng kê cắt thép nhập thủ công V8  `cad-bang-ke-cat-thep-nhap-thu-cong-v8` · Tool
- Tool: `cad_status`, `cad_rebar_cutlist_v8`
- Quy trình: Hỏi danh sách thanh (mark, Ø, dài, SL) → cad_rebar_cutlist_v8(rows, stock_length 11700).


## Kết cấu 2D

### Triển khai mặt đứng thép cột V9  `cad-trien-khai-mat-dung-thep-cot-v9` · Tool
- Tool: `cad_status`, `cad_column_elevation_v9`
- Quy trình: cad_status → cad_column_elevation_v9(height, b, h, bar_dia, end_spacing, mid_spacing).

### Triển khai mặt đứng dầm V9  `cad-trien-khai-mat-dung-dam-v9` · Tool
- Tool: `cad_status`, `cad_beam_elevation_v9`
- Quy trình: cad_status → cad_beam_elevation_v9(span, h, top_bars, bottom_bars).


## Biện pháp thi công

### Mặt đứng cốp pha cột V9  `cad-mat-dung-cop-pha-cot-v9` · Tool
- Tool: `cad_status`, `cad_column_formwork_elevation_v9`
- Quy trình: cad_status → cad_column_formwork_elevation_v9(height, face_width).


## Bóc tách · Shopdrawing V10

### Chèn bảng kê thép BBS sơ bộ  `cad-chen-bang-ke-thep-bbs-so-bo` · Tool
- Tool: `cad_rebar_bbs_table_v10`
- Quy trình: Hỏi/đọc danh sách thanh → cad_rebar_bbs_table_v10(rows).


## Kết cấu · Shopdrawing V10

### Vẽ mặt cắt móng đơn 2D  `cad-ve-mat-cat-mong-don-2d` · Tool
- Tool: `cad_footing_section_v10`
- Quy trình: cad_status → cad_footing_section_v10(width, thickness, column_b, bar).
