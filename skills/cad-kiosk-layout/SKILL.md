---
name: cad-kiosk-layout
description: Đặt kiosk tìm xe (block KIOSK - LOCATION CAR) cạnh các cụm thang máy trong bản vẽ bãi xe, sau khi đã làm camera và LED
---

# Kiosk tìm xe cạnh cụm thang máy

Người dùng xuống bằng thang máy rồi nhập biển số tại kiosk để tìm xe nhanh.

## Dữ liệu (hầm 1 DRC607)
- Block `KIOSK - LOCATION CAR`, layer `RH-ELEC-SWITCH BOARD`. Điểm chèn của block nằm rất xa hình học; muốn tính vị trí phải dùng tâm khung bao (vla-getboundingbox) và độ lệch cục bộ. Tốt nhất là sao chép block mẫu bằng cad_copy_entities rồi xoay bằng cad_rotate_entities, không vẽ mới bằng cad_draw_entities (vẽ mới ra sai tỉ lệ và màu).
- Cụm thang máy nằm trong xref mặt bằng nên không đọc được từ model space. Người dùng khoanh mỗi cụm bằng một hình chữ nhật 12656 x 8480 trên layer `C-PRKG` (chọn rồi cad_get_selection). Khung này CHỈ để xác định cụm, không khít với thang.

## Quy tắc (chủ dự án)
- Kiosk nằm NGOÀI tường và NGOÀI mặt bằng thang máy, không được đè lên chúng.
- Cụm thẳng (4 thang, hành lang giữa, trục song song trục bản vẽ): 2 kiosk, đối xéo hai bên: một kiosk bên trái thang dưới (quay 270°), một bên phải thang trên (quay 90°).
- Cụm nghiêng khoảng 30° (hai cụm ở hai đầu): 1 kiosk ở phía dưới bên ngoài cụm, quay theo hướng cụm (30° hoặc 330°).
- Cụm đối xứng gương: lấy kiosk của cụm gốc, sao chép tịnh tiến, rồi xoay 180° quanh tâm kiosk.

## Hầm 1 (đã làm xong, 11 kiosk ở 7 cụm)
- Cụm tâm khoảng (521,6) và (175645,341): 1 kiosk mỗi cụm; (385238,1741) và (530930,630): 1 kiosk mỗi cụm.
- Cụm tâm khoảng (87301,-56561), (278206,-57157) và (452296,-56209): 2 kiosk mỗi cụm.
- Ngoài ra có 1 kiosk lẻ ở (-90420,-32630) quay 0 ngoài các cụm, chưa xác định mục đích.

## Bài học
- LỖI ĐÃ GẶP: sao chép theo vector giữa các khung chữ nhật làm kiosk đè lên thang ở các cụm nghiêng (khung không khít cụm). Cụm thẳng thì tịnh tiến đúng.
- Sau khi đặt phải zoom từng cụm (ZOOM W, rồi chụp ảnh), xem có đè không; chủ dự án chỉnh tay xong thì lấy vị trí đó làm mẫu cho cụm cùng loại.
- Hầm khác: quét lại cụm thang máy (xref), xác nhận số cụm, cụm nào cần 1 hay 2, đừng sao chép tọa độ của DRC607.
- Nhớ nhắc Ctrl+S.
