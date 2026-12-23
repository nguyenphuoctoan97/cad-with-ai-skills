# Quy trình triển khai cho bản vẽ bãi xe MỚI (chưa có khung, chưa có camera)

Bản tóm tắt cho AI/người mới. Chi tiết nằm trong `skills/`. Tên block: `skills/TEN-BLOCK-EBS.md` (bản mới dùng tên `EBS-`). Mọi con số 3000 / 3800 / 7600 / 8200 dưới đây lấy từ dự án DRC607; **dự án khác phải đo lại từ hình học CAD**.

## 0. Chuẩn bị
1. Mở AutoCAD với đúng DWG, Bridge xanh (`AIBRIDGE`), chạy `cad_status` xác nhận tên file, đơn vị mm.
2. Bản vẽ mới phải có sẵn **block mẫu**: `EBS-01/02/03-SPACE` và camera `EBS-CAMERA-02/03/06-SPACE` (bản cũ: `0N SPACE`, `cmr N dtt`). Chưa có thì chép từ DWG mẫu (Ctrl+C / Ctrl+Shift+V hoặc Insert block). Không dựng block mới theo ảnh.
3. Không bao giờ tự lưu. Nhắc người dùng Ctrl+S sau mỗi đợt.

## 0b. Hỏi chủ dự án trước khi bố trí (bài học dự án CT5)
1. **Phạm vi thiết kế:** khu nào làm, khu nào giai đoạn này không làm.
2. **Số lượng theo BOQ/bill:** số camera 2/3/6 ô và số LED 2/3 lớp có bị khóa không. Nếu được đổi số lượng từng loại thì phải giữ tiêu chí nào (ví dụ giá trị hạng mục camera gần bill).
3. **Cửa vào và luồng xe:** chốt trước khi tính LED, không tự giả định.
4. **Kiosk tìm xe:** dự án có dùng không.
5. Chủ dự án hay chỉnh tay giữa các lượt: đọc lại bản vẽ ngay trước khi sửa.

## 1. Đặt khung ô đỗ xe (làm trước)
- 1 ô = `01 SPACE`, 2 ô liền = `02 SPACE`, 3 ô liền = `03 SPACE`. Khung sâu 5000, ký hiệu tròn xanh ở mép phía lối xe, số ký hiệu = số ô.
- Không gộp qua cột/tường/khe. Ô xe lăn: dùng block `01 SPACE KT` (rộng 3600, xem skill khung); quy tắc cũ "`01 SPACE` 2600 đặt giữa ô" chỉ còn khi bản vẽ không có block KT và chủ dự án đồng ý. Dãy nghiêng xoay theo góc thật.
- Kiểm kê khung đã có trước khi đặt, để không trùng. Rà lại số block, số ký hiệu, góc xoay sau mỗi vùng.

## 2. Camera
Làm theo `skills/cad-camera-layout/SKILL.md` (trục line tim lane, chọn loại, cách đặt block, quét độ phủ). Duyệt một vị trí thử trước khi đặt hàng loạt.

## 3. Các bước sau camera
Mỗi bước đọc SKILL.md tương ứng, chủ dự án duyệt rồi mới sang bước sau:
1. LED chỉ hướng: `skills/cad-led-layout`
2. Kiosk tìm xe (nếu dự án dùng): `skills/cad-kiosk-layout`
3. Đặt tên thiết bị theo tủ rack: `skills/cad-device-naming`
4. Sơ đồ nguyên lý: `skills/cad-schematic-layout`

Báo rõ ba việc tách biệt: đã thao tác, đã kiểm tra, đã lưu.

## Lưu ý khi dựng khung SPACE hàng loạt

Đọc `skills/cad-parking-layout/BAI-HOC-HAM-2.md` trước: xác định vùng làm việc, bind/explode xref hoặc chụp ảnh để biết phía ô đỗ, không đoán, và chạy đủ bước kiểm tra độ phủ sau mỗi lần sửa hàng loạt.
