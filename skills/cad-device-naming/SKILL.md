---
name: cad-device-naming
description: Gán tủ rack (vòng 40 m), đặt tên thiết bị PLxx-ITC/LED/LEDOUT/KIOSK-yy, xếp nhãn không chồng, tổng hợp số cổng switch theo tủ, sau khi đã làm camera, LED và kiosk
---

# Đặt tên thiết bị theo tủ rack và tổng hợp cổng mạng

Làm sau camera, LED, kiosk. Mục tiêu: mỗi thiết bị nối về tủ có tên `PL<tủ>-<loại>-<số>`, nhãn gọn không chồng, và bảng số cổng mỗi tủ.

## 1. Tủ rack và vòng 40 m
- Block `RACK PLOT` (layer `C-PRKG`) chứa sẵn: vòng tròn bán kính 40000 mm (layer `0`), chữ `LOCAL RACK 6U-D600`, switch 24 port, ODF. Vòng 40 m là phạm vi đường thẳng cho thiết bị nối CAT6 về tủ (cáp thực đi vòng nên dài hơn, giới hạn 90 đến 100 m).
- Tâm vòng = điểm chèn trừ (113422, 29031). Điểm chèn của block rất xa hình học, luôn tính bằng tâm vòng, không dùng điểm chèn.
- Nhãn tên tủ là MText `PARKING LOT 01` (màu vàng, layer `ELV-DAY IBS`, căn giữa-trên), đặt ngay dưới dòng `LOCAL RACK` của tủ: lệch (+5, -863) so với tâm vòng. Sao chép MText mẫu rồi đổi số; không sửa block.
- Đánh số tủ từ tây sang đông, cùng cột thì từ trên xuống dưới. Tủ 01 là tủ tây-bắc.

## 2. Thiết bị nằm ở đâu
- Mặt bằng thật (xref) và các bản sao thiết bị (CCTV, ZCU, màn hình...) có thể nằm ở các khung khác nhau lệch hàng trăm mét theo X. Trước khi tính khoảng cách phải biết thiết bị đang nằm trên mặt bằng nào. Người dùng có thể đã đưa thiết bị về mặt bằng thật. Khung màu vàng, đỏ, xanh (layer `Defpoints`) chia các bản sao; thiết bị trong khung người dùng nói "không phải của mình" thì bỏ qua.
- Muốn biết độ lệch giữa hai bản sao: thử nhiều độ lệch và đếm thiết bị rơi vào vòng của các tủ đã có. Chỉ tin khi có đỉnh rõ ràng; hai tủ cùng phía chưa đủ.
- Vị trí thiết bị: luôn dùng tâm khung bao (vla-getboundingbox) hoặc hình học thật, không dùng điểm chèn (block base xa hình học).
- Camera `cmr 2 dtt`, `cmr 3 dtt`, `cmr 6dtt`: khung bao gồm cả vùng quét nên lệch. Dùng khung thân camera (icon) tính từ khung bao cục bộ của các thực thể layer `ME-E-Text-VN` rồi biến đổi theo điểm chèn, tỉ lệ, góc quay và điểm gốc block (hàm của block). Không dùng tâm ba chấm vàng, vì ở các loại khác nhau nó nằm ở các đầu khác nhau.
- LED (`LAYER 2-2` ngã ba, `LED 3 LAYER` ngã tư): tính cả hai loại. Số LED bằng số mũi tên `MUI TEN HUONG LED`. `FT-COT LED` là LED ngoài trời, tách riêng (`LEDOUT`).

## 3. Quy tắc đặt tên (chủ dự án)
- Camera: `PL01-ITC-01` (ITC là camera giám sát chỗ trống và nhận diện biển số). LED chỉ hướng: `PL01-LED-01`. LED ngoài trời: `PL05-LEDOUT-01`. Kiosk: `PL01-KIOSK-01`. `PLxx` là tủ, số cuối đánh tịnh tiến 01, 02, 03... trong mỗi tủ.
- Gán thiết bị cho tủ gần nhất (khoảng cách tâm vòng). Thiết bị ngoài vòng 40 m vẫn gán tủ gần nhất, số tiếp nối sau số cuối của tủ; báo người dùng danh sách các thiết bị đó.
- Đánh số: từ tây sang đông, cùng cột thì từ trên xuống. Nếu người dùng đã đặt một nhãn mẫu thì nhãn mẫu giữ số 01 của tủ đó.
- Nhãn là `TEXT` (DBText), layer `RH-FA-CABLE (ADDRESSABLE)` (DRC607). Bản vẽ không có lớp đó (vd CT5-GLC) thì dùng lớp riêng của bộ `EBS-SMART-PARKING-DEVICE-NAME` (đã có sẵn trong template, màu 6, nhãn ByLayer), không tạo lớp RH mới. Font `RH-TEXT-ARIAL`, cao 249.24, màu THEO LAYER (ByLayer, group 62 = 256). Mẫu căn lề phải, giữa dọc (72 = 2, 73 = 2). Sao chép nhãn mẫu của người dùng bằng entget/entmake, bỏ nhóm -1, 5, 330 và đặt lại nhóm 10, 11 (căn phải) và 1. Nhãn tạo bằng entmake có thể bị màu cố định, sau đó đặt lại `vla-put-color` = 256.

## 4. Bố trí nhãn gọn
- Mẫu "đúng chốt": nhãn nằm ngay trên thân thiết bị, chừa khe khoảng 56 mm, căn giữa theo thân. Tham số: tâm nhãn = (tâm thân X, cạnh trên thân + 56 + nửa cao chữ).
- Nếu cạnh trên bị vướng: xuống dưới thân; rồi dịch ngang theo bậc 600 mm; rồi dịch xa dần theo bậc 330 mm. Giải theo thứ tự thiết bị đông nhất trước.
- Chướng ngại: khung thân camera, khung bao LED, mũi tên, kiosk, LED ngoài trời, nhãn `PARKING LOT`, và các nhãn đã đặt. Chừa lề 30 đến 40 mm.
- Đừng đặt nhãn theo hướng vùng quét: dễ lệch và xa thân. Đừng đặt nhãn LED ở phía đối diện mũi tên mà không kiểm tra, dễ đè thiết bị khác.
- Sau khi dời, đo lại số nhãn chồng thiết bị và số cặp nhãn chồng nhau (phải về 0). Việc đo bằng số liệu không thay được việc nhìn bản vẽ: nhờ người dùng xem vài cụm đông và gửi ảnh nếu còn xấu.
- Chưa kiểm tra được tường, cột, đường xanh, vùng quét: nói rõ với người dùng.

## 4b. LED đè lên camera: giữ camera, dịch LED
- Kiểm tra khung bao từng LED (`LAYER 2-2`, `LED 3 LAYER`, rộng 784 x cao 3787 hoặc xoay) với khung thân camera. Chủ dự án chốt: GIỮ NGUYÊN CAMERA, DỊCH CHUYỂN LED.
- LED đi thành cặp liền kề (hai mặt tại một nút giao). Cặp đè một camera: đặt hai LED đối xứng hai bên camera theo trục vuông góc với tấm (tâm cặp trùng tâm camera, mỗi LED cách mép camera khoảng 700 mm). LED đơn: đẩy ra khỏi camera theo trục vuông góc, chừa 300 mm.
- Mũi tên `MUI TEN HUONG LED` đi cùng LED (ghép mỗi LED với mũi tên gần nhất, một-một) và dịch cùng một đoạn.
- Dùng `vla-move` cho dịch chuyển. Sau đó đo lại: không LED nào đè camera, kiosk hay LED khác; rồi xếp lại toàn bộ nhãn (bước 4).
- Cẩn thận khi chuyển giữa hai bản vẽ: lệnh `vla-activate` có thể chưa kịp đổi, và lệnh dịch chuyển theo handle sẽ chạy sai bản vẽ. Luôn đọc cad_status (đường dẫn file) ngay trước khi nạp lisp sửa bản vẽ. Mọi lệnh dịch tương đối chỉ chạy MỘT lần, đo lại trước khi chạy lại.
- Người dùng có thể đã tự dời LED sau khi đặt tên: khi ghép nhãn với LED, ghép một-một theo khoảng cách (tham lam), không dùng toạ độ cũ.

## 5. Tổng hợp cổng mạng
- **PoE chỉ cấp nguồn cho camera PoE.** LED trong nhà và ngoài trời dùng nguồn 100-240 VAC riêng lấy từ tủ rack gần nhất, cổng mạng chỉ truyền dữ liệu: vẫn tính cổng switch và sợi CAT6, không tính vào công suất PoE.
- Camera, LED chỉ hướng, kiosk: mỗi thiết bị 1 cổng (xác nhận kiosk với người dùng). **LED ngoài trời: số cổng mạng bằng số hầm** (2 hầm: 2 cổng; 3 hầm: 3 cổng; 4 hầm: 4 cổng). Màn hình hiển thị và ZCU không tính khi chưa gán tủ.
- Bảng theo tủ: số camera, LED, kiosk, LEDOUT (kèm số cổng của nó), tổng cổng, số switch 24 cổng (nhãn tủ ghi `SWITCH 24 Port`) và số switch 48 cổng. Chưa trừ cổng switch có sẵn trong block và chưa chừa dự phòng; hỏi người dùng tỉ lệ dự phòng (thường 10 đến 20%).
- Hầm 1 DRC607 (tham khảo, không sao chép sang dự án khác): 15 tủ, 360 camera, 83 LED, 10 kiosk, 2 LEDOUT, tổng 455 cổng (bảng cũ tính mỗi LEDOUT 1 cổng, đếm lại theo quy tắc trên trước khi dùng); PL05 và PL10 vừa 24 cổng, các tủ còn lại cần hơn 24.

## 6. Kỹ thuật MCP đã dùng
- Nhiều đối tượng: viết lisp ra file `.lsp` trong scratchpad rồi `(load "đường/dẫn.lsp")` qua cad_run_command, tránh gửi chuỗi dài. Lệnh chạy bất đồng bộ, đọc lại kết quả sau vài giây.
- Xuất dữ liệu bằng lisp ghi file rồi đọc bằng Python; không có `cad_find_text` với toạ độ nên dùng cad_get_entity khi cần.
- Chuyển giữa các bản vẽ: `vla-activate` trên tài liệu có tên chứa `BASEMENT 1` hoặc `BASEMENT 2`, rồi kiểm tra bằng cad_status (có thể trễ một nhịp).
- `t` là hằng số trong AutoLISP: không dùng làm tên biến.
- Chụp màn hình qua computer-use chỉ thấy cửa sổ AutoCAD khi nó đang ở trước; không bấm thêm vào các cửa sổ khác của người dùng.
- Nhắc Ctrl+S sau khi sửa; phân biệt phiên AutoCAD và DWG đã lưu.

## 7. Bài học thêm
- LED bị mirror có xscale âm: tính tâm bằng khung bao AutoCAD, không tính từ điểm chèn và offset.
- LED ngoài trời nhiều lớp (mỗi hầm một lớp): một thiết bị, một nhãn `PLxx-LEDOUT-01`, số cổng bằng số hầm.
- LED lấy 100-240 VAC trực tiếp (chủ dự án chốt 2026-12-25, thay cách cấp nguồn LED qua PoE đã dùng ở DRC607).
- Camera 2/3/6 chỗ có hai giải pháp nguồn: PoE từ switch (không đặt bộ nguồn), hoặc không PoE, dùng bộ nguồn `PS 220V 54V 120W` (`EBS-PSU-54V-120W`). Hỏi chủ dự án dùng giải pháp nào. Giải pháp không PoE dùng mã camera khác (không đuôi POE), nối tầng qua cáp mạng: xem `skills/cad-device-block/BANG-THIET-BI.md`. 1 bộ nguồn cấp tối đa 4 camera. Mỗi chuỗi tính 1 cổng switch và 1 sợi CAT6 về tủ, cộng các sợi nối giữa camera.
- Nhiều hầm: đánh số tủ theo hầm (hầm 1 từ PL01, hầm sau nối tiếp), trong hầm từ tây sang đông.
