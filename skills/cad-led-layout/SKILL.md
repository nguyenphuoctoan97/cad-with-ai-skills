---
name: cad-led-layout
description: Đặt bảng LED chỉ hướng chỗ trống (2 và 3 hướng) kèm mũi tên tại các nút giao của line tim lane trong bãi xe tầng hầm, sau khi đã làm khung SPACE và camera.
---

# Bố trí LED chỉ hướng chỗ trống trong hầm (đang học, số liệu DRC607)

Tên block bản mới: xem `../TEN-BLOCK-EBS.md`.

## Hỏi trước khi tính
- Cửa vào và luồng xe (không tự giả định).
- Số bảng 2 hướng và 3 hướng theo bill. Có khóa số lượng thì giữ mọi nút có mặt hướng xe đi từ cửa vào, rồi thêm mặt chiều ngược ở nút nhiều ô (cách làm CT5). Không khóa thì đề xuất phương án D + E2 (DRC607) và chờ duyệt.

Làm sau khi khung SPACE và camera đã xong. Cần line tim lane làm trục đường đi. Kiểm layer và màu thật: DRC607 là line xanh ACI 3 trên `C-PRKG`/`E-SEC`, CT5 trên `EBS-SMART-PARKING-DRIVEWAY`. Xác nhận bằng ảnh từng bước với chủ dự án.

## Block và kích thước (lấy từ mẫu chủ dự án đặt, hầm 1)
- LED 2 hướng (ngã ba): block `LAYER 2-2`, tỉ lệ 1.1989, layer `THIET BI`, kích thước khoảng 3787 x 784. Tâm bảng lệch khỏi điểm chèn: tại rot 0 tâm = điểm chèn + (312794.5, -114100.4); rot 90 tâm = điểm chèn + (114100.4, 312794.5).
- LED 3 hướng (ngã tư): block `LED 3 LAYER`, tỉ lệ 1.3356, layer `THIET BI`, màu 2, kích thước khoảng 5923 x 873. Tâm = điểm chèn + (235341.9, -62255.2) tại rot 0; (62255.2, 235341.9) tại rot 90.
- Mũi tên kiểm tra hướng: block `MUI TEN HUONG LED` (dài 3000, tạo bằng entmake, màu ByBlock), đặt cách tâm LED 900 theo hướng mặt LED quay vào mắt người lái, màu 1, cùng layer.
- Offset tâm phải đo lại ở bản vẽ khác (đo bằng extents của mẫu).
- Vị trí tâm lấy từ block-origin + offset, không đo bằng extents của block khác.
- LED bị mirror (xscale âm): công thức offset không đúng, tính tâm bằng khung bao AutoCAD của chính block đó.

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
- Lấy các đoạn line tim lane (LINE, LWPOLYLINE) trên đúng layer và màu của bản vẽ (xem đầu file), đầu mút gần nhau dưới 60 mm là một nút, thêm giao điểm giữa các cặp đoạn.
- LỖI ĐÃ GẶP: khoảng cách tới đoạn phải kẹp t trong [0,1]. Đoạn thẳng hàng nhưng không nối nhau KHÔNG được tính là đi xuyên qua nút (làm ngã ba thành ngã tư).
- LỖI ĐÃ GẶP: chỉ lấy đầu mút bỏ sót chỗ hai line cắt nhau ở giữa đoạn; phải tính cả giao điểm.
- Hướng "về phía ramp" tính bằng duyệt đồ thị (BFS) từ nút gần ramp; mỗi nút lấy nhánh dẫn về ramp.
- Dùng script để dựng danh sách, rồi cad_draw_entities (tối đa 500 đối tượng một lần). Xóa bằng cad_delete_entities theo handle.
- Đừng ZOOM bằng lisp có dấu nháy '(x y): dùng (list x y) để khỏi kẹt dòng lệnh.

## Hai cửa vào (nhiều gốc BFS)
- Luồng vào hầm có thể có nhiều cửa. Mỗi cửa là một gốc BFS; duyệt đa nguồn, mỗi nút lấy nhánh dẫn về cửa gần nhất.
- Nhánh dẫn về cửa là nhánh bảng "nhánh cụt chỉ mặt hướng ramp" giữ lại. Khi thêm cửa, nhánh này đổi ở một số nút chữ T: xóa mặt cũ, thêm mặt mới (cặp ±392 và ngã tư không đổi).
- Hầm 1 có hai cửa vào: trạm 1 (nút (112379,-54747)) và trạm 2 (nút (433179,-38348), đám mây x 431..444k). Đám mây x 122..142k, y -64..-76k là dốc xuống hầm 2, không phải cửa vào.
- Đã sửa hầm 1 theo hai cửa: bỏ 3 mặt (375779,-87347), (294479,-5547), (433179,-54597); thêm 2 mặt (294479,-38348), (294479,-54597), cách nút 4800 hướng đông.
- Hầm 2 có hai dốc ("trạm 1" phía tây x 128..152k và "trạm 2" phía đông x 397..422k) cùng làn y=-71147. Xe từ hầm 1 xuống: dốc tây ra ở đầu đông, dốc đông ra ở đầu tây. Gốc là đầu làn xanh chạm ra khỏi dốc: (144574,-71147) và (398764,-71147). Đầu còn lại là lối lên hầm 1, không tính cửa vào.
- Khi chủ dự án chỉnh khoảng hở làn xanh hoặc nối/cắt nhánh, phải dựng lại danh sách nút rồi so với block đang có (đọc ssget "X" INSERT layer THIET BI vào file), chỉ xóa/thêm phần chênh.
- Xe VN đi bên tay phải nhưng LED vẫn đặt giữa tim đường (đường xanh), không dịch sang làn.
- Hầm 2: chỉ có ngã ba (không ngã tư) nên chỉ dùng `LAYER 2-2` (hệ số 1.1989, cùng offset như hầm 1). Hai nút lệch 160 mm gộp một nút. Nhánh cụt ngắn hơn 40 m không có LED, trừ nhánh dẫn về cửa. Kết quả hầm 2: 76 LED kèm 76 mũi tên.

## Bài học dự án CT5
- **Hỏi cửa vào trước khi tính LED.** Lần đầu giả định sai đầu lane, phải bố trí lại toàn bộ; chủ dự án sau đó khoanh cửa vào bằng đám mây.
- **Bám số lượng bill** (số bảng 2 lớp và 3 lớp) ngay từ đầu. Cách đã làm: mọi nút giữ mặt hướng xe đi từ cửa vào, rồi thêm mặt chiều ngược ở các nút có nhiều ô.
- Ngã tư (X) nhiều mặt: kiểm các bảng có đè nhau không.

## Việc còn lại
- Nhớ nhắc Ctrl+S, plugin không lưu file.
