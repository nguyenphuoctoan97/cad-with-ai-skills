# Danh mục skill Revit (96)

Trạng thái: **Tool** = AI thao tác bằng tool; **Hướng dẫn** = chỉ đọc dữ liệu và lập hướng dẫn, KHÔNG sửa mô hình/bản vẽ.


## Chung

### Tự động chọn  `rv-tu-dong-chon` · Tool
- Tool: (chọn theo yêu cầu)
- Quy trình: Đọc yêu cầu, chọn skill phù hợp nhất trong danh mục; nếu không rõ thì hỏi 1 câu. Luôn gọi revit_status trước.

### Tổng quan dự án  `rv-tong-quan-du-an` · Tool
- Tool: `revit_get_model_info`, `revit_bim_model_scope_v5`
- Quy trình: revit_status → revit_bim_model_scope_v5 → tóm tắt: tầng, lưới, view/sheet, link, cảnh báo, top category.

### Đối tượng đang chọn  `rv-doi-tuong-dang-chon` · Tool
- Tool: `revit_get_selection`, `revit_bim_selected_details_v5`
- Quy trình: Nhắc người dùng chọn đối tượng trong Revit → revit_bim_selected_details_v5 → trình bày bảng type/level/Mark/khối lượng.

### Tra cứu Element ID  `rv-tra-cuu-element-id` · Tool
- Tool: `revit_bim_inspect_elements`, `revit_get_element_parameters`, `revit_bim_element_bounding_boxes`
- Quy trình: revit_bim_inspect_elements(ids) → nếu cần chi tiết revit_get_element_parameters → revit_bim_element_bounding_boxes cho vị trí.

### Tìm cấu kiện theo tham số  `rv-tim-cau-kien-theo-tham-so` · Tool
- Tool: `revit_bim_find_by_parameter`, `revit_bim_inspect_elements`
- Quy trình: revit_bim_find_by_parameter(parameter, op, value, category) → revit_bim_inspect_elements các id tìm được → đề nghị revit_select_elements.

### Duyệt Family và Type  `rv-duyet-family-va-type` · Tool
- Tool: `revit_list_types`, `revit_bim_type_usage`
- Quy trình: revit_list_types(category) → revit_bim_type_usage(category) để biết type nào đang dùng.

### Phân tích lựa chọn theo tầng  `rv-phan-tich-lua-chon-theo-tang` · Tool
- Tool: `revit_bim_level_counts`, `revit_bim_selected_details_v5`
- Quy trình: revit_bim_selected_details_v5 → gom theo level; so với revit_bim_level_counts.


## BIM QA/QC

### Cảnh báo mô hình  `rv-canh-bao-mo-hinh` · Tool
- Tool: `revit_bim_warning_report`, `revit_get_warnings`
- Quy trình: revit_bim_warning_report → nhóm nghiêm trọng trước; revit_get_warnings để lấy id; đề nghị revit_select_elements để xem.

### Kiểm tra Mark trùng  `rv-kiem-tra-mark-trung` · Tool
- Tool: `revit_bim_check_duplicate_marks`, `revit_bim_inspect_elements`
- Quy trình: revit_bim_check_duplicate_marks(category) → revit_bim_inspect_elements nhóm trùng → đề xuất revit_bim_batch_set_marks (xem trước).

### Kiểm tra tham số trống  `rv-kiem-tra-tham-so-trong` · Tool
- Tool: `revit_bim_parameter_coverage_v5`, `revit_get_element_parameters`
- Quy trình: Hỏi category + danh sách tham số → revit_bim_parameter_coverage_v5 → liệt kê id thiếu; chi tiết bằng revit_get_element_parameters.

### Tìm va chạm sơ bộ  `rv-tim-va-cham-so-bo` · Tool
- Tool: `revit_bim_bbox_clash_candidates`, `revit_bim_element_bounding_boxes`
- Quy trình: revit_bim_bbox_clash_candidates(category_a, category_b, tolerance_mm) → revit_bim_element_bounding_boxes cặp nghi ngờ. Nói rõ là sơ bộ theo bbox.

### Kiểm tra cao độ Level  `rv-kiem-tra-cao-do-level` · Tool
- Tool: `revit_bim_level_elevations_v5`, `revit_bim_level_counts`
- Quy trình: revit_bim_level_elevations_v5 → báo chiều cao tầng bất thường, trùng tên/cao độ; revit_bim_level_counts để xem level rỗng.

### Kiểm tra lưới trục  `rv-kiem-tra-luoi-truc` · Tool
- Tool: `revit_bim_grid_spacing_report`, `revit_get_model_info`
- Quy trình: revit_bim_grid_spacing_report → báo khoảng cách lẻ, trùng tên, trục cong; đối chiếu revit_get_model_info.

### Kiểm tra Revit Link & CAD Import  `rv-kiem-tra-revit-link-cad-import` · Tool
- Tool: `revit_bim_list_linked_models`, `revit_bim_model_scope_v5`
- Quy trình: revit_bim_list_linked_models → cảnh báo CAD import (không link), link chưa load; revit_bim_model_scope_v5 tóm tắt.

### Kiểm tra View Template  `rv-kiem-tra-view-template` · Tool
- Tool: `revit_bim_view_template_index_v5`, `revit_bim_sheet_index`
- Quy trình: revit_bim_view_template_index_v5 → template không dùng, view không template; revit_bim_sheet_index để biết view nào đã ra sheet.

### Kiểm tra Sheet và View  `rv-kiem-tra-sheet-va-view` · Tool
- Tool: `revit_bim_sheet_index`, `revit_bim_view_template_index_v5`
- Quy trình: revit_bim_sheet_index → sheet rỗng, số sheet trùng, view chưa đặt sheet; revit_bim_view_template_index_v5.

### Rà soát Type không sử dụng  `rv-ra-soat-type-khong-su-dung` · Tool
- Tool: `revit_bim_type_usage`, `revit_list_types`
- Quy trình: revit_bim_type_usage(category) → liệt kê type 0 instance; KHÔNG tự xóa, hướng dẫn Purge Unused.

### Báo cáo chất lượng tổng hợp  `rv-bao-cao-chat-luong-tong-hop` · Tool
- Tool: `revit_bim_warning_report`, `revit_bim_check_duplicate_marks`, `revit_bim_parameter_coverage_v5`, `revit_bim_model_scope_v5`, `revit_bim_level_elevations_v5`
- Quy trình: Chạy lần lượt revit_bim_warning_report, revit_bim_check_duplicate_marks, revit_bim_parameter_coverage_v5 (Mark, Comments), revit_bim_model_scope_v5, revit_bim_level_elevations_v5 → bảng điểm Đạt/Không đạt.


## Kết cấu

### Dựng khung BTCT theo tầng  `rv-dung-khung-btct-theo-tang` · Tool
- Tool: `revit_create_building_frame`, `revit_get_model_info`, `revit_list_types`
- Quy trình: revit_get_model_info → revit_list_types (StructuralColumns, StructuralFraming, Floors) → xác nhận type + level → revit_create_building_frame (có thể kèm x_spacings/y_spacings để tạo lưới).

### Vẽ cột theo lưới  `rv-ve-cot-theo-luoi` · Tool
- Tool: `revit_place_columns_at_grids`, `revit_list_types`, `revit_bim_grid_spacing_report`
- Quy trình: revit_bim_grid_spacing_report → revit_list_types StructuralColumns → revit_place_columns_at_grids(column_type, base_level, top_level).

### Vẽ dầm theo lưới  `rv-ve-dam-theo-luoi` · Tool
- Tool: `revit_create_beams_on_grids`, `revit_list_types`, `revit_bim_grid_spacing_report`
- Quy trình: revit_bim_grid_spacing_report → revit_list_types StructuralFraming → revit_create_beams_on_grids(beam_type, level).

### Vẽ móng đơn dưới cột  `rv-ve-mong-don-duoi-cot` · Tool
- Tool: `revit_place_isolated_foundations`, `revit_list_types`, `revit_bim_selected_details_v5`
- Quy trình: revit_list_types StructuralFoundation → (chọn cột hoặc lọc level) → revit_place_isolated_foundations.

### Vẽ móng băng/tường  `rv-ve-mong-bang-tuong` · Tool
- Tool: `revit_create_wall_foundations`, `revit_list_types`
- Quy trình: revit_list_types StructuralFoundation (Wall Foundation) → revit_create_wall_foundations(foundation_type, wall_ids|level).

### Vẽ sàn theo lưới  `rv-ve-san-theo-luoi` · Tool
- Tool: `revit_create_floor_by_grids`, `revit_list_types`, `revit_bim_grid_spacing_report`
- Quy trình: revit_bim_grid_spacing_report → revit_list_types Floors → revit_create_floor_by_grids(level, floor_type, offset_mm).

### Vẽ sàn theo biên  `rv-ve-san-theo-bien` · Tool
- Tool: `revit_create_floor`, `revit_create_floors`, `revit_list_types`
- Quy trình: Tính đường bao (mm) → revit_list_types Floors → revit_create_floor (1 sàn) hoặc revit_create_floors (nhiều sàn).

### Đánh giá cấu kiện kết cấu  `rv-danh-gia-cau-kien-ket-cau` · Tool
- Tool: `revit_bim_category_summary`, `revit_bim_type_usage`, `revit_bim_inspect_elements`
- Quy trình: revit_bim_category_summary → revit_bim_type_usage cho cột/dầm/móng → revit_bim_inspect_elements mẫu; nhận xét tiết diện, đồng bộ type.

### Thống kê thép theo Host  `rv-thong-ke-thep-theo-host` · Tool
- Tool: `revit_bim_rebar_host_report`, `revit_bim_inspect_elements`
- Quy trình: revit_bim_rebar_host_report → revit_bim_inspect_elements host thiếu thép.

### Tách khối lượng BTCT  `rv-tach-khoi-luong-btct` · Tool
- Tool: `revit_calculate_quantities`, `revit_bim_category_summary`
- Quy trình: revit_calculate_quantities(category, group_by level_type) cho StructuralColumns, StructuralFraming, StructuralFoundation, Floors → tổng m³; revit_bim_category_summary đối chiếu.


## Kiến trúc

### Vẽ tường theo trục  `rv-ve-tuong-theo-truc` · Tool
- Tool: `revit_create_walls_on_grids`, `revit_list_types`, `revit_bim_grid_spacing_report`
- Quy trình: revit_bim_grid_spacing_report → revit_list_types Walls → revit_create_walls_on_grids(level, wall_type, height_mm).

### Vẽ tường phòng chữ nhật  `rv-ve-tuong-phong-chu-nhat` · Tool
- Tool: `revit_create_rect_walls`, `revit_list_types`
- Quy trình: revit_list_types Walls → revit_create_rect_walls(corner, width, depth, level, wall_type, height_mm).

### Lên mặt bằng nhiều phòng  `rv-len-mat-bang-nhieu-phong` · Tool
- Tool: `revit_create_room_layout`, `revit_create_rooms`, `revit_list_types`
- Quy trình: Tính toạ độ từng phòng (corner, width, depth) → revit_list_types Walls → revit_create_room_layout → nếu thiếu phòng revit_create_rooms.

### Đặt cửa đi/cửa sổ  `rv-dat-cua-di-cua-so` · Tool
- Tool: `revit_place_doors_windows`, `revit_list_types`
- Quy trình: revit_list_types Doors/Windows → revit_list_elements Walls lấy wall_id → revit_place_doors_windows(items) (offset tính từ đầu tường).

### Tạo mái  `rv-tao-mai` · Tool
- Tool: `revit_create_roof`, `revit_list_types`
- Quy trình: revit_list_types Roofs → revit_create_roof(level, points, slope_deg, overhang_mm).

### Tạo trần  `rv-tao-tran` · Tool
- Tool: `revit_create_ceiling`, `revit_list_types`
- Quy trình: revit_list_types Ceilings → revit_create_ceiling(level, points, height_mm) — cần Revit 2022+.

### Tạo lỗ mở sàn  `rv-tao-lo-mo-san` · Tool
- Tool: `revit_create_floor_opening`, `revit_get_selection`
- Quy trình: Chọn sàn (revit_get_selection) → revit_create_floor_opening(floor_id, points).

### Tạo lỗ mở tường  `rv-tao-lo-mo-tuong` · Tool
- Tool: `revit_create_wall_opening`, `revit_get_selection`
- Quy trình: Chọn tường (revit_get_selection) → revit_create_wall_opening(wall_id, start_mm, width_mm, sill_mm, height_mm).

### Bố trí Family thiết bị  `rv-bo-tri-family-thiet-bi` · Tool
- Tool: `revit_place_family`, `revit_list_types`
- Quy trình: revit_list_types category thiết bị → revit_place_family từng vị trí (hoặc lặp nhiều lần).

### Phân phòng và Tag  `rv-phan-phong-va-tag` · Tool
- Tool: `revit_create_rooms`, `revit_tag_rooms`, `revit_tag_elements`
- Quy trình: revit_create_rooms(level) → mở mặt bằng tầng đó → revit_tag_rooms → revit_tag_elements nếu cần tag khác.


## Hồ sơ

### Tạo mặt bằng theo tầng  `rv-tao-mat-bang-theo-tang` · Tool
- Tool: `revit_create_plan_views`, `revit_bim_level_elevations_v5`
- Quy trình: revit_bim_level_elevations_v5 → revit_create_plan_views(levels, kind floor|structural|ceiling).

### Tạo mặt cắt  `rv-tao-mat-cat` · Tool
- Tool: `revit_create_section`, `revit_get_model_info`
- Quy trình: revit_get_model_info (cao độ) → revit_create_section(start, end, bottom_mm, top_mm, depth_mm).

### Tạo View 3D  `rv-tao-view-3d` · Tool
- Tool: `revit_create_3d_view`, `revit_set_view_properties`
- Quy trình: revit_create_3d_view(name, isolate_ids/section_box_ids) → revit_set_view_properties (detail, display_style).

### Tạo Sheet  `rv-tao-sheet` · Tool
- Tool: `revit_create_sheet`, `revit_bim_sheet_index`
- Quy trình: revit_bim_sheet_index (tránh trùng số) → revit_create_sheet(number, name, titleblock, view_ids).

### Ghi kích thước lưới  `rv-ghi-kich-thuoc-luoi` · Tool
- Tool: `revit_dimension_grids`, `revit_bim_grid_spacing_report`
- Quy trình: Mở mặt bằng trong Revit → revit_bim_grid_spacing_report → revit_dimension_grids(offset_mm, total).

### Tag cấu kiện  `rv-tag-cau-kien` · Tool
- Tool: `revit_tag_elements`, `revit_get_selection`
- Quy trình: revit_get_selection hoặc category → revit_tag_elements(ids|category, leader).

### Tạo ghi chú  `rv-tao-ghi-chu` · Tool
- Tool: `revit_create_text_note`
- Quy trình: revit_create_text_note(text, position) trên view hiện hành.

### Tạo Schedule  `rv-tao-schedule` · Tool
- Tool: `revit_create_schedule`, `revit_bim_category_summary`
- Quy trình: revit_bim_category_summary → revit_create_schedule(category, fields).

### Xuất bản vẽ PDF  `rv-xuat-ban-ve-pdf` · Tool
- Tool: `revit_export_pdf`, `revit_bim_sheet_index`
- Quy trình: revit_bim_sheet_index → xác nhận sheet → revit_export_pdf(sheet_ids, folder, combine) — Revit 2022+.

### Trình bày màu theo loại  `rv-trinh-bay-mau-theo-loai` · Tool
- Tool: `revit_color_elements`, `revit_bim_category_summary`
- Quy trình: revit_bim_category_summary → revit_color_elements(category|ids, color) theo từng nhóm; reset=true để bỏ.

### Cô lập cấu kiện để kiểm tra  `rv-co-lap-cau-kien-de-kiem-tra` · Tool
- Tool: `revit_isolate_in_view`, `revit_select_elements`
- Quy trình: revit_isolate_in_view(ids, mode isolate) → revit_select_elements; mode reset khi xong.


## Thống kê

### Thống kê danh mục  `rv-thong-ke-danh-muc` · Tool
- Tool: `revit_bim_category_summary`, `revit_bim_model_scope_v5`
- Quy trình: revit_bim_category_summary → revit_bim_model_scope_v5 → bảng số lượng/m³/m².

### Thống kê theo Level  `rv-thong-ke-theo-level` · Tool
- Tool: `revit_bim_level_counts`, `revit_bim_category_summary`
- Quy trình: revit_bim_level_counts(category) → revit_bim_category_summary.

### Thống kê Family/Type  `rv-thong-ke-family-type` · Tool
- Tool: `revit_bim_type_usage`, `revit_list_types`
- Quy trình: revit_bim_type_usage(category) → revit_list_types.

### Xuất khối lượng CSV  `rv-xuat-khoi-luong-csv` · Tool
- Tool: `revit_calculate_quantities`, `revit_export_quantities_csv`
- Quy trình: revit_calculate_quantities (xem trước) → revit_export_quantities_csv(category, group_by, path) → báo đường dẫn file.

### Thống kê hồ sơ Sheet  `rv-thong-ke-ho-so-sheet` · Tool
- Tool: `revit_bim_sheet_index`
- Quy trình: revit_bim_sheet_index → bảng sheet/view.

### Kiểm đếm cốt thép  `rv-kiem-dem-cot-thep` · Tool
- Tool: `revit_bim_rebar_host_report`
- Quy trình: revit_bim_rebar_host_report → tổng thanh, chiều dài theo host.


## Chỉnh sửa

### Đổi Family Type  `rv-doi-family-type` · Tool
- Tool: `revit_change_type`, `revit_list_types`, `revit_get_selection`
- Quy trình: revit_get_selection → revit_list_types cùng category → xác nhận → revit_change_type(ids, type).

### Di chuyển cấu kiện  `rv-di-chuyen-cau-kien` · Tool
- Tool: `revit_move_elements`, `revit_get_selection`
- Quy trình: revit_get_selection → revit_move_elements(ids, vector [dx,dy,dz] mm).

### Sao chép cấu kiện  `rv-sao-chep-cau-kien` · Tool
- Tool: `revit_copy_elements`, `revit_get_selection`
- Quy trình: revit_get_selection → revit_copy_elements(ids, vector, count).

### Xoay đối tượng  `rv-xoay-doi-tuong` · Tool
- Tool: `revit_rotate_elements`, `revit_get_selection`
- Quy trình: revit_get_selection → revit_rotate_elements(ids, angle_deg, center).

### Đối xứng đối tượng  `rv-doi-xung-doi-tuong` · Tool
- Tool: `revit_mirror_elements`, `revit_get_selection`
- Quy trình: revit_get_selection → revit_mirror_elements(ids, p1, p2, copy).

### Đổi thông số Parameter  `rv-doi-thong-so-parameter` · Tool
- Tool: `revit_set_parameter`, `revit_get_element_parameters`
- Quy trình: revit_get_element_parameters(id) → kiểm tra không chỉ đọc → revit_set_parameter(id, name, value).

### Tạo Type mới  `rv-tao-type-moi` · Tool
- Tool: `revit_duplicate_type`, `revit_list_types`
- Quy trình: revit_list_types → revit_duplicate_type(type, new_name, parameters [b,h mm]).

### Đánh số Mark tự động  `rv-danh-so-mark-tu-dong` · Tool
- Tool: `revit_auto_number`, `revit_bim_check_duplicate_marks`
- Quy trình: revit_auto_number(category|ids, prefix, start, sort, apply=false) xem trước → apply=true → revit_bim_check_duplicate_marks.

### Đánh Mark hàng loạt có xem trước  `rv-danh-mark-hang-loat-co-xem-truoc` · Tool
- Tool: `revit_bim_batch_set_marks`, `revit_bim_check_duplicate_marks`
- Quy trình: Lập items {id,value} → revit_bim_batch_set_marks(apply=false) → người dùng duyệt → apply=true → revit_bim_check_duplicate_marks.

### Cập nhật Comments hàng loạt  `rv-cap-nhat-comments-hang-loat` · Tool
- Tool: `revit_bim_batch_set_comments`, `revit_bim_find_by_parameter`
- Quy trình: revit_bim_find_by_parameter lấy id → revit_bim_batch_set_comments(apply=false) → duyệt → apply=true.

### Kiểm tra và Join geometry  `rv-kiem-tra-va-join-geometry` · Tool
- Tool: `revit_join_geometry`, `revit_bim_bbox_clash_candidates`
- Quy trình: revit_bim_bbox_clash_candidates → revit_join_geometry(category_a, category_b, apply=false) → duyệt → apply=true.


## Hướng dẫn chuyên sâu

### Thiết kế thép theo TCVN  `rv-thiet-ke-thep-theo-tcvn` · Hướng dẫn
- Tool: `revit_bim_rebar_host_report`, `revit_bim_inspect_elements`
- Quy trình: CHỈ HƯỚNG DẪN: đọc revit_bim_inspect_elements (tiết diện, chiều dài) + revit_bim_rebar_host_report → hướng dẫn hàm lượng, neo/nối, lớp bảo vệ theo TCVN 5574:2018; KHÔNG sửa mô hình.

### Triển khai bản vẽ thép cột/dầm/móng  `rv-trien-khai-ban-ve-thep-cot-dam-mong` · Hướng dẫn
- Tool: `revit_bim_rebar_host_report`, `revit_bim_category_summary`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_rebar_host_report + revit_bim_category_summary → quy trình view/sheet/tag/schedule thép.

### Cốp pha móng/cột/dầm/sàn/vách  `rv-cop-pha-mong-cot-dam-san-vach` · Hướng dẫn
- Tool: `revit_bim_category_summary`, `revit_bim_inspect_elements`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_category_summary + revit_bim_inspect_elements → biện pháp cốp pha; với cột có thể dùng revit_struct_column_formwork_bill_v9.

### Giàn giáo Ringlock/nêm/H  `rv-gian-giao-ringlock-nem-h` · Hướng dẫn
- Tool: `revit_bim_model_scope_v5`, `revit_bim_inspect_elements`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_model_scope_v5 (chiều cao tầng) + revit_bim_inspect_elements → khuyến nghị bước giáo, giằng, tải.

### Đào đất và cừ Larsen  `rv-dao-dat-va-cu-larsen` · Hướng dẫn
- Tool: `revit_bim_model_scope_v5`, `revit_bim_inspect_elements`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_model_scope_v5 + móng (revit_bim_inspect_elements) → quy trình đào, mái dốc, cừ, hạ mực nước.

### Hệ thống MEP  `rv-he-thong-mep` · Hướng dẫn
- Tool: `revit_bim_model_scope_v5`, `revit_bim_bbox_clash_candidates`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_model_scope_v5 + revit_bim_bbox_clash_candidates (Ducts/Pipes vs StructuralFraming) → quy trình phối hợp MEP.

### Phối hợp BIM các bộ môn  `rv-phoi-hop-bim-cac-bo-mon` · Hướng dẫn
- Tool: `revit_bim_list_linked_models`, `revit_bim_bbox_clash_candidates`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_list_linked_models + revit_bim_bbox_clash_candidates → quy trình BEP/clash/issue.

### Chuyển mô hình Revit sang DWG  `rv-chuyen-mo-hinh-revit-sang-dwg` · Hướng dẫn
- Tool: `revit_bim_model_scope_v5`, `revit_bim_sheet_index`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_model_scope_v5 + revit_bim_sheet_index → thiết lập Export DWG; hoặc dùng revit_struct_export_cad_snapshot_v7 + cad_import_revit_snapshot_v7.

### Xuất IFC và chuẩn dữ liệu  `rv-xuat-ifc-va-chuan-du-lieu` · Hướng dẫn
- Tool: `revit_bim_parameter_coverage_v5`, `revit_bim_model_scope_v5`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_parameter_coverage_v5 + revit_bim_model_scope_v5 → mapping IFC, tham số bắt buộc.

### 4D/5D BIM tiến độ-chi phí  `rv-4d-5d-bim-tien-do-chi-phi` · Hướng dẫn
- Tool: `revit_bim_category_summary`, `revit_calculate_quantities`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_category_summary + revit_calculate_quantities → cấu trúc WBS, gắn tham số tiến độ/chi phí.

### Kiểm tra an toàn kết cấu  `rv-kiem-tra-an-toan-ket-cau` · Hướng dẫn
- Tool: `revit_bim_inspect_elements`, `revit_bim_category_summary`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_inspect_elements + revit_bim_category_summary → nhận xét sơ bộ tiết diện/nhịp; nhấn mạnh cần kỹ sư kiểm toán.

### Kiểm tra quy chuẩn PCCC  `rv-kiem-tra-quy-chuan-pccc` · Hướng dẫn
- Tool: `revit_bim_model_scope_v5`, `revit_bim_inspect_elements`
- Quy trình: CHỈ HƯỚNG DẪN: revit_bim_model_scope_v5 + revit_bim_inspect_elements (cửa, thang, phòng) → đối chiếu QCVN 06; không thay thế thẩm duyệt.


## Cốt thép chuyên sâu

### Tra cứu thép D native trong model  `rv-tra-cuu-thep-d-native-trong-model` · Tool
- Tool: `revit_struct_rebar_types_v7`
- Quy trình: revit_struct_rebar_types_v7 → bảng tên/đường kính/kg/m.

### Tạo 4 thanh dọc cột chữ nhật (cơ bản)  `rv-tao-4-thanh-doc-cot-chu-nhat-co-ban` · Tool
- Tool: `revit_struct_rebar_types_v7`, `revit_struct_column_4bars_v7`, `revit_bim_rebar_host_report`
- Quy trình: revit_struct_rebar_types_v7 → chọn cột → revit_struct_column_4bars_v7(bar_type, cover_mm) → revit_bim_rebar_host_report.

### Thống kê bộ Rebar native theo Host  `rv-thong-ke-bo-rebar-native-theo-host` · Tool
- Tool: `revit_struct_rebar_host_summary_v7`, `revit_bim_rebar_host_report`
- Quy trình: revit_struct_rebar_host_summary_v7 → revit_bim_rebar_host_report.


## Trao đổi Revit-CAD

### Xuất snapshot kết cấu sang AutoCAD  `rv-xuat-snapshot-ket-cau-sang-autocad` · Tool
- Tool: `revit_struct_export_cad_snapshot_v7`, `revit_bim_grid_spacing_report`
- Quy trình: revit_bim_grid_spacing_report → revit_struct_export_cad_snapshot_v7(level) → nhắc sang AutoCAD dùng cad_import_revit_snapshot_v7.


## Cốp pha chuyên sâu

### Tính sơ bộ cốp pha cột theo hộp/gông/ty D16  `rv-tinh-so-bo-cop-pha-cot-theo-hop-gong-ty-d16` · Tool
- Tool: `revit_struct_column_formwork_plan_v7`, `revit_bim_inspect_elements`
- Quy trình: Chọn cột → revit_struct_column_formwork_plan_v7(stud_spacing_mm, yoke_spacing_mm) → revit_bim_inspect_elements.


## Kết cấu nâng cao

### Thép dọc cột nhiều thanh V8  `rv-thep-doc-cot-nhieu-thanh-v8` · Tool
- Tool: `revit_struct_rebar_types_v7`, `revit_struct_column_bars_v8`, `revit_struct_column_rebar_audit_v8`
- Quy trình: revit_struct_rebar_types_v7 → revit_struct_column_bars_v8(bars_x, bars_y, bar_type) → revit_struct_column_rebar_audit_v8.

### Đai cột dạng khung mẫu V8  `rv-dai-cot-dang-khung-mau-v8` · Tool
- Tool: `revit_struct_rebar_types_v7`, `revit_struct_column_stirrups_v8`, `revit_struct_column_rebar_audit_v8`
- Quy trình: revit_struct_rebar_types_v7 → revit_struct_column_stirrups_v8(bar_type, spacing_mm) → revit_struct_column_rebar_audit_v8.

### Rà hiện trạng Rebar cột V8  `rv-ra-hien-trang-rebar-cot-v8` · Tool
- Tool: `revit_struct_column_rebar_audit_v8`, `revit_struct_rebar_host_summary_v7`
- Quy trình: revit_struct_column_rebar_audit_v8 → revit_struct_rebar_host_summary_v7.


## Thi công cốp pha

### Bảng kê hình học cốp pha cột V8  `rv-bang-ke-hinh-hoc-cop-pha-cot-v8` · Tool
- Tool: `revit_struct_column_formwork_detail_v8`, `revit_struct_column_formwork_plan_v7`
- Quy trình: revit_struct_column_formwork_detail_v8 → revit_struct_column_formwork_plan_v7.


## Kết cấu nâng cao

### Thép thẳng dầm 2 lớp V8  `rv-thep-thang-dam-2-lop-v8` · Tool
- Tool: `revit_struct_rebar_types_v7`, `revit_struct_beam_straight_bars_v8`
- Quy trình: revit_struct_rebar_types_v7 → chọn dầm → revit_struct_beam_straight_bars_v8(top/bottom).

### Lưới thép đáy móng đơn V8  `rv-luoi-thep-day-mong-don-v8` · Tool
- Tool: `revit_struct_rebar_types_v7`, `revit_struct_footing_bottom_mesh_v8`
- Quy trình: revit_struct_rebar_types_v7 → chọn móng → revit_struct_footing_bottom_mesh_v8(bar_type, spacing_mm, cover_mm).

### Nối sole cột – phương án V9  `rv-noi-sole-cot-phuong-an-v9` · Tool
- Tool: `revit_struct_rebar_types_v7`, `revit_struct_column_staggered_splice_plan_v9`
- Quy trình: revit_struct_rebar_types_v7 → revit_struct_column_staggered_splice_plan_v9(bar_dia_mm, lap_factor) → bảng (không sửa mô hình).

### Ba vùng đai cột V9  `rv-ba-vung-dai-cot-v9` · Tool
- Tool: `revit_struct_column_tie_zones_v9`
- Quy trình: revit_struct_column_tie_zones_v9(end_spacing_mm, mid_spacing_mm) → bảng vùng đai.


## Biện pháp thi công

### Bảng kê cốp pha bốn mặt V9  `rv-bang-ke-cop-pha-bon-mat-v9` · Tool
- Tool: `revit_struct_column_formwork_bill_v9`
- Quy trình: revit_struct_column_formwork_bill_v9 → tổng m², tấm ván, sườn, gông, ty D16.


## Hồ sơ

### Kiểm tra shopdrawing kết cấu V9  `rv-kiem-tra-shopdrawing-ket-cau-v9` · Tool
- Tool: `revit_struct_shopdrawing_preflight_v9`
- Quy trình: revit_struct_shopdrawing_preflight_v9 → liệt kê mục chưa đạt + cách sửa.


## Kết cấu · Rebar V10

### Rebar native nối sole cột (cần duyệt)  `rv-rebar-native-noi-sole-cot-can-duyet` · Tool
- Tool: `revit_struct_column_native_staggered_bars_v10`
- Quy trình: revit_struct_column_native_staggered_bars_v10(apply=false) → trình bày → CHỈ apply=true khi người dùng đồng ý → revit_struct_column_rebar_audit_v8.


## BPTC · Cốp pha V10

### Bảng cắt ván cột 4 mặt  `rv-bang-cat-van-cot-4-mat` · Tool
- Tool: `revit_struct_column_formwork_cutlist_v10`
- Quy trình: revit_struct_column_formwork_cutlist_v10(sheet_width_mm, sheet_height_mm).


## Kết cấu · Thống kê V10

### Thống kê Rebar theo host  `rv-thong-ke-rebar-theo-host` · Tool
- Tool: `revit_struct_host_rebar_length_summary_v10`
- Quy trình: revit_struct_host_rebar_length_summary_v10 → bảng kg theo Ø và host.
