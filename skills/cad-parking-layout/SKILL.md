---
name: cad-parking-layout
description: Đọc và bố trí block 01/02/03 SPACE cho bãi xe tầng hầm AutoCAD theo mẫu dự án, kiểm tra hình học và báo trạng thái lưu DWG.
---

# Bố trí SPACE trong bản vẽ bãi xe

Đọc `../../BAN-GIAO-AI-CAD.md` để biết DWG và trạng thái; đọc `../../TOM-TAT-TOAN-BO-CUOC-TRO-CHUYEN.md` khi cần bối cảnh; xem ảnh trong `../../tham-khao/vi-du/` khi cần mẫu hình ảnh.

1. Xác nhận đúng DWG đang mở, Bridge/MCP hoạt động, đơn vị, layer và block mẫu. Không dùng ảnh chụp để đo tọa độ.
2. Nhận diện cụm một, hai hoặc ba ô đỗ từ hình học và ký hiệu đỗ xe; đặt block chuẩn `01/02/03 SPACE`, xoay theo dãy, ký hiệu xanh ở mép phía lối xe. Tránh chồng khung và vùng không phải ô đỗ.
3. Ô xe lăn dùng `01 SPACE` rộng 2,6 m ở giữa ô. Hai ô dọc cạnh khu trả khách giữ khung sâu 5 m như chủ dự án đã quyết định.
4. Trước khi nhân rộng, kiểm tra vùng mẫu hoặc dùng mẫu đã được chủ dự án duyệt. Rà toàn bản vẽ bằng đối chiếu số space của block với số ký hiệu đỗ xe bên trong.
5. Báo số lượng trước/sau, vùng còn thiếu, ngoại lệ, ảnh kiểm tra và trạng thái lưu DWG. Việc đã sửa trong phiên AutoCAD không đồng nghĩa đã lưu vào file.

Ảnh camera thuộc ngữ cảnh bố trí camera riêng; không áp quy tắc camera cho khung `SPACE`. Khi cần thao tác CAD, dùng công cụ MCP thực tế đang có; tra `skills_search`/`skill_get` của bộ cài nếu xuất hiện. Không giả định công cụ hoặc kết nối tồn tại chỉ vì tài liệu nói có.
