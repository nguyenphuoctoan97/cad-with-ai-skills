---
name: cad-parking-layout
description: Bố trí và rà soát block khung 01/02/03 SPACE trên mặt bằng bãi đỗ xe AutoCAD theo mẫu đã được chủ dự án duyệt.
---

# Bố trí khung chỗ đỗ xe

Đọc `../../BAN-GIAO-AI-CAD.md` để biết đường dẫn DWG và trạng thái lưu. Xem bốn ảnh mẫu khung SPACE trong `../../tham-khao/vi-du/` trước khi bố trí. Tệp `../../TOM-TAT-TOAN-BO-CUOC-TRO-CHUYEN.md` ghi bối cảnh và các quyết định của chủ dự án. Quy tắc camera nằm ở skill khác, không áp dụng cho khung SPACE.

> **Bắt buộc đọc thêm:** `BAI-HOC-HAM-2.md` (cùng thư mục) — công thức khung 0°/90°/xiên, các lỗi đã gặp ở hầm 2 và quy trình kiểm tra. Đọc trước khi dựng hàng loạt.

## Kết quả cần tạo

Mỗi cụm đỗ xe hợp lệ được bao bởi một khung đỏ có nhãn trắng `01 SPACE`, `02 SPACE` hoặc `03 SPACE`. Số ký hiệu tròn xanh trên mép phía lối xe bằng số chỗ đỗ trong khung. Dùng block/layer/kiểu chữ/màu/tỷ lệ đã có trong DWG làm chuẩn; không dựng mẫu mới theo ảnh nếu có thể sao chép block hiện hữu.

## Khảo sát trước khi đặt block

1. Xác nhận AutoCAD và MCP đang kết nối với đúng DWG, đúng Model Space; đọc đơn vị, layer, block definition/reference liên quan. Chụp hoặc xem vùng làm việc.
2. Kiểm kê các khung đã tồn tại để tránh đặt trùng. Xác định các dãy chỗ đỗ dựa trên đường phân ô, ký hiệu xanh, lối xe, tường/cột và ranh chức năng. Ảnh chỉ thể hiện quy ước; tọa độ và kích thước phải lấy từ CAD.
3. Xác định phía lối xe và trục dãy. Với dãy nghiêng, dùng góc thực của đường phân ô để xoay block. Với dãy đối diện nhau, mỗi bên có mép đặt ký hiệu xanh riêng.

## Chọn khung và đặt

1. Một ô riêng lẻ dùng `01 SPACE`; hai ô liên tiếp dùng `02 SPACE`; ba ô liên tiếp dùng `03 SPACE`. Chỉ gộp các ô cùng dãy, cùng hướng và liền nhau theo mẫu. Không gộp qua cột, tường, khe chức năng hoặc chỗ ngắt dãy.
2. Chọn block mẫu đúng số space, tính điểm chèn/góc xoay từ hình học CAD, rồi đặt khung ôm đúng cụm. Đảm bảo nhãn đọc được và ký hiệu xanh nằm ở mép giáp lối xe, tương ứng từng ô. Cần nhìn cả block trước/sau chỗ ngắt dãy để tránh chồng hoặc bỏ sót.
3. Ô xe lăn: quy tắc hiện hành là block `01 SPACE KT` rộng 3600 (xem mục cuối). Quy tắc ban đầu (`01 SPACE` 2,6 m đặt giữa ô) đã được thay. Hai ô dọc cạnh khu trả khách: giữ khung chuẩn sâu 5 m dù vượt ranh ô ngắn.
4. Không suy một ký hiệu xanh đơn lẻ là một ô đỗ nếu không có đường ô phù hợp. Ký hiệu tại khoảng `(92589.1195, -15446.7266)` cạnh góc phòng đã được loại trừ trong lần rà trước.

## Rà và báo cáo

- Sau mỗi vùng, kiểm tra số block, số space, hình bao, góc xoay, vị trí nhãn và ký hiệu xanh. Mỗi block mới phải chứa đúng số ký hiệu đỗ xe theo nhãn; không có block chồng nhau hoặc phủ vùng không phải ô đỗ.
- Rà toàn mặt bằng theo dãy để tìm vùng còn thiếu và các ô đặc biệt. Dùng ảnh/vùng nhìn CAD để người dùng kiểm tra các trường hợp đại diện.
- Ghi số lượng trước/sau và ngoại lệ. Lần trước **đã báo cáo** thêm 411 block (74 `01`, 98 `02`, 239 `03`), tổng 554 khung trên E-SEC; phải đếm lại trong bản vẽ hiện tại, vì chưa xác nhận DWG đã được lưu.
- Tách rõ: thao tác đã áp dụng trong phiên AutoCAD, kiểm tra đã chạy, và DWG đã ghi xuống đĩa. Không tuyên bố hoàn tất trên file nếu chưa xác minh lưu thành công.

## Ảnh mẫu đã được duyệt

- `ca3e68ec-22a0-409e-b22a-e3380d38d72a.png`: một dãy có ví dụ `01`, `02`, `03 SPACE`, vị trí ký hiệu xanh ở cạnh lối xe.
- `72c9f919-c103-4c3c-a747-aab7ff4ee70d.png`: hai `01 SPACE` sát vùng xe lăn.
- `9b9ffaa5-9cea-4385-8a63-d03672304818.png`: hai khung `01 SPACE` tại khu ô xe lăn rộng.
- `3f4adfb2-b750-4bd2-811e-c15415251e67.png`: hai cụm `03 SPACE` liền dãy, ba ký hiệu xanh mỗi cụm.

Nếu bộ MCP hiện có `skills_search`/`skill_get`, tra công cụ thao tác block phù hợp. Tên và khả năng công cụ phải kiểm tra trong phiên đang làm. Không dùng lưu gián tiếp để vượt một quyết định từ chối lưu đè DWG gốc.

## Dựng khung từ block ô xe trong mặt bằng (dự án CT5, 2 hầm chung 1 DWG)

Dùng khi mặt bằng đã bind và mỗi ô đỗ là một block riêng; nhanh và chắc hơn dò theo đèn.

- Mỗi ô là một block tên đuôi `$0$Xe oto` hoặc `Xe Oto Khuyet Tat`, kích thước 2500 x 5000. Tên block khác nhau giữa các mặt bằng: kiểm lại trước.
- Phía lối xe là đầu -Y cục bộ của block `Xe oto` (đã khớp 532 đèn của thiết kế cảm biến cũ).
- Block ô khuyết tật có thể quay ngược đầu so với `Xe oto`: xác định phía lối xe theo line tim lane gần nhất.
- Tim lane lấy từ polyline nét HIDDEN, layer `KL-A-ROAD`, nằm trong block mặt bằng.
- Xem bằng mắt các vị trí lạ: đã có một "ô" hóa ra là cầu thang, phải bỏ cả khung và camera.

## Khung ô khuyết tật `01 SPACE KT` (hầm 1 DRC607, do chủ dự án tạo)

- Ô khuyết tật rộng **3600 mm** (gồm dải xám lối xuống xe ~1000 mm), sâu 5000; khung `01 SPACE` thường chỉ rộng 2600.
- Chủ dự án đã tạo block **`01 SPACE KT`** (đo lại từ extents của handle `1A687F`: rộng 3600 × sâu 5000, màu đỏ, layer `C-PRKG`, đặt xoay 60° ở tuyến xiên trái hầm 1). Dùng block này cho mọi ô có biểu tượng xe lăn, không dùng `01 SPACE` 2600.
- Khi tính độ phủ camera, khung KT rộng hơn 1000 mm nên đo khoảng cách theo tâm khung KT; không dựng lại khung 01 cho ô khuyết tật.
- Điểm chèn và hướng dải xám lấy từ khung mẫu đã đặt tay, đừng đoán.

### Quy tắc đặt `01 SPACE KT` (rút từ mẫu chủ dự án đặt tay, hầm 1 DRC607)

- Tâm khung KT **trùng tâm khung `01 SPACE` cũ** (dải 1000 mm chia đều 2 bên, ±500), cùng góc xoay, cùng chiều sâu 5000. Chỉ rộng hơn: 3600 thay vì 2600.
- Tâm cục bộ của block KT (tính từ điểm chèn): k = (−102925.593, −12451.857). Điểm chèn = tâm khung − R(góc)·k, scale 1.
- Ô khuyết tật = block `...3500_Disabled...` trong mặt bằng; tâm khung 01 nằm cách điểm gốc block đó đúng 2500 mm. Đây là cách nhận diện khung 01 cần đổi.
- Bài học: đừng dùng lệnh xóa theo cửa sổ chọn khi bản vẽ đang zoom ở vùng khác (chọn nhầm đối tượng đang hiển thị); xóa theo handle hoặc theo bộ lọc rõ ràng.
