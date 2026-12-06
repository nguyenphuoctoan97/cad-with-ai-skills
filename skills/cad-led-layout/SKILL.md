# Bố trí LED chỉ hướng chỗ trống trong hầm (đang học, DRC607 Basement 1)

Làm sau khi khung SPACE và camera đã xong. Cần line xanh (ACI 3, layer `C-PRKG` và `E-SEC`) làm trục đường đi. Xác nhận bằng ảnh từng bước với chủ dự án.

## Block và kích thước (lấy từ mẫu chủ dự án đặt, hầm 1)
- LED 2 hướng (ngã ba): block `LAYER 2-2`, tỉ lệ 1.1989, layer `THIET BI`, kích thước khoảng 3787 x 784. Tâm bảng lệch khỏi điểm chèn: tại rot 0 tâm = điểm chèn + (312794.5, -114100.4); rot 90 tâm = điểm chèn + (114100.4, 312794.5).
- LED 3 hướng (ngã tư): block `LED 3 LAYER`, tỉ lệ 1.3356, layer `THIET BI`, màu 2, kích thước khoảng 5923 x 873. Tâm = điểm chèn + (235341.9, -62255.2) tại rot 0; (62255.2, 235341.9) tại rot 90.
- Mũi tên kiểm tra hướng: block `MUI TEN HUONG LED` (dài 3000, tạo bằng entmake, màu ByBlock), đặt cách tâm LED 900 theo hướng mặt LED quay vào mắt người lái, màu 1, cùng layer.
- Offset tâm phải đo lại ở bản vẽ khác (đo bằng extents của mẫu).
- Vị trí tâm lấy từ block-origin + offset, không đo bằng extents của block khác.

## Quy tắc chủ dự án xác nhận
- LED một mặt: mỗi hướng xe tới cần một mặt riêng, mặt quay vào mắt người lái.
- Ngã ba (3 hướng) dùng LED 2 hướng (2 mũi tên); ngã tư (4 hướng) dùng LED 3 hướng (3 mũi tên). Số mũi tên bằng số lựa chọn phía trước.
- Nút = điểm giao của line xanh (giao điểm line ở trung điểm lối). Gồm cả chỗ hai line cắt nhau ở giữa đoạn.
- Hai đoạn đứng lệch nhau khoảng 1.6 m (khúc gấp của lane) là MỘT nút, không phải hai.
- Mẫu ngã ba (chủ dự án đặt): hai nhánh thẳng có hai bảng sát lưng nhau ngay giao điểm (tâm mỗi bảng cách line nhánh ngang 392 mm, quay ra hai phía); nhánh cụt có bảng cách giao điểm 4800 mm (mẫu đầu lối cụt sát cuối lối cách 8025 mm).
- Ngã tư: mỗi hướng một bảng LED 3 hướng cách giao điểm 4800 mm, vuông góc hướng đó.
- Quay bảng: vuông góc với hướng nhánh (nhánh ngang rot 90, nhánh dọc rot 0).

## Giảm số lượng (chủ dự án muốn tối ưu chi phí)
- Phương án A: mọi hướng mọi nút = 124 mặt (quá dày, bị chê).
- Phương án D (đã chọn): hai chiều dọc các lane thẳng, nhánh cụt chỉ mặt hướng ramp: khoảng 100 mặt.
- Phương án E2 (đã chọn): với cụm nút liên tiếp cách nhau không quá 17.5 m trên cùng lane, mặt LED dọc lane chỉ giữ ở nút đầu và nút cuối cụm; mặt nhánh ngang vẫn giữ ở mọi nút: giảm thêm 14 mặt.
- Lane cụt (nhánh xe không đi từ đầu cụt vào): bỏ mặt LED trên nhánh đó (chủ dự án bỏ nhánh đông ngã tư (375779,-71147) và nhánh nam (70579,-71147)). Nhánh cụt dài khoảng 66 m vẫn giữ. Nhánh về ramp luôn giữ.
- Luồng xe: ramp vào hầm 1 ở vùng (105954..119779, -42036..-21779), điểm nối với lane tại nút (112379,-54747). Chủ dự án giả định hai chiều: xe vào từ ramp và xe trong hầm đi ra tìm chỗ khác.
- Muốn tiết kiệm hơn nữa cần luồng một chiều (hỏi chủ dự án).

## Cách tính nút (script, bài học)
- Lấy các đoạn line xanh (LINE, LWPOLYLINE) màu 3 trên `C-PRKG` và `E-SEC`, đầu mút gần nhau dưới 60 mm là một nút, thêm giao điểm giữa các cặp đoạn.
- LỖI ĐÃ GẶP: khoảng cách tới đoạn phải kẹp t trong [0,1]. Đoạn thẳng hàng nhưng không nối nhau KHÔNG được tính là đi xuyên qua nút (làm ngã ba thành ngã tư).
- LỖI ĐÃ GẶP: chỉ lấy đầu mút bỏ sót chỗ hai line cắt nhau ở giữa đoạn; phải tính cả giao điểm.
- Hướng "về phía ramp" tính bằng duyệt đồ thị (BFS) từ nút gần ramp; mỗi nút lấy nhánh dẫn về ramp.
- Dùng script để dựng danh sách, rồi cad_draw_entities (tối đa 500 đối tượng một lần). Xóa bằng cad_delete_entities theo handle.
- Đừng ZOOM bằng lisp có dấu nháy '(x y): dùng (list x y) để khỏi kẹt dòng lệnh.

## Việc còn lại
- Áp dụng cho hầm 2 sau khi hầm 1 được duyệt hoàn toàn (cần mặt bằng, ramp và line xanh của hầm 2).
- Chưa có block LED 2 hướng riêng ngoài `LAYER 2-2`; xác nhận tên khi sang hầm 2.
- Nhớ nhắc Ctrl+S, plugin không lưu file.
