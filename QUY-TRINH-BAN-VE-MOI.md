# Quy trình triển khai cho bản vẽ bãi xe MỚI (chưa có khung, chưa có camera)

Bản tóm tắt cho AI/người mới. Chi tiết từng ca: `skills/cad-parking-layout/SKILL.md` và `skills/cad-camera-layout/SKILL.md`. Mọi con số 3000 / 3800 / 7600 / 8200 dưới đây lấy từ dự án DRC607; **dự án khác phải đo lại từ hình học CAD**.

## 0. Chuẩn bị
1. Mở AutoCAD với đúng DWG, Bridge xanh (`AIBRIDGE`), chạy `cad_status` xác nhận tên file, đơn vị mm.
2. Bản vẽ mới phải có sẵn **block mẫu**: `01 SPACE`, `02 SPACE`, `03 SPACE` và camera `cmr 6dtt`, `cmr 3 dtt`, `cmr 2 dtt`. Chưa có thì chép từ DWG mẫu (Ctrl+C / Ctrl+Shift+V hoặc Insert block). Không dựng block mới theo ảnh.
3. Không bao giờ tự lưu. Nhắc người dùng Ctrl+S sau mỗi đợt.

## 1. Đặt khung ô đỗ xe (làm trước)
- 1 ô = `01 SPACE`, 2 ô liền = `02 SPACE`, 3 ô liền = `03 SPACE`. Khung sâu 5000, ký hiệu tròn xanh ở mép phía lối xe, số ký hiệu = số ô.
- Không gộp qua cột/tường/khe. Ô xe lăn: `01 SPACE` chuẩn rộng 2600 đặt giữa ô. Dãy nghiêng xoay theo góc thật.
- Kiểm kê khung đã có trước khi đặt, để không trùng. Rà lại số block, số ký hiệu, góc xoay sau mỗi vùng.

## 2. Chuẩn bị trục camera
- Người dùng kẻ **line xanh lá (ACI 3)** trên tim các tuyến đường (layer `C-PRKG`/`E-SEC`). Đó là trục đặt camera. Đọc chúng bằng `cad_list_entities` type Line, kiểm màu bằng `cad_get_entity`.
# Quy trình triển khai cho bản vẽ bãi xe MỚI (chưa có khung, chưa có camera)

Bản tóm tắt cho AI/người mới. Chi tiết từng ca: `skills/cad-parking-layout/SKILL.md` và `skills/cad-camera-layout/SKILL.md`. Mọi con số 3000 / 3800 / 7600 / 8200 dưới đây lấy từ dự án DRC607; **dự án khác phải đo lại từ hình học CAD**.

## 0. Chuẩn bị
1. Mở AutoCAD với đúng DWG, Bridge xanh (`AIBRIDGE`), chạy `cad_status` xác nhận tên file, đơn vị mm.
2. Bản vẽ mới phải có sẵn **block mẫu**: `01 SPACE`, `02 SPACE`, `03 SPACE` và camera `cmr 6dtt`, `cmr 3 dtt`, `cmr 2 dtt`. Chưa có thì chép từ DWG mẫu (Ctrl+C / Ctrl+Shift+V hoặc Insert block). Không dựng block mới theo ảnh.
3. Không bao giờ tự lưu. Nhắc người dùng Ctrl+S sau mỗi đợt.

## 1. Đặt khung ô đỗ xe (làm trước)
- 1 ô = `01 SPACE`, 2 ô liền = `02 SPACE`, 3 ô liền = `03 SPACE`. Khung sâu 5000, ký hiệu tròn xanh ở mép phía lối xe, số ký hiệu = số ô.
- Không gộp qua cột/tường/khe. Ô xe lăn: `01 SPACE` chuẩn rộng 2600 đặt giữa ô. Dãy nghiêng xoay theo góc thật.
- Kiểm kê khung đã có trước khi đặt, để không trùng. Rà lại số block, số ký hiệu, góc xoay sau mỗi vùng.

## 2. Chuẩn bị trục camera
- Người dùng kẻ **line xanh lá (ACI 3)** trên tim các tuyến đường (layer `C-PRKG`/`E-SEC`). Đó là trục đặt camera. Đọc chúng bằng `cad_list_entities` type Line, kiểm màu bằng `cad_get_entity`.
- Cách xác định line: **đo bề rộng lane giữa hai mép khung đối diện**, tim = trung điểm (6000 → 3000 mỗi bên, 7600 → 3800 mỗi bên). Camera 2 mặt đặt trên tim này để cân đối hai phía.
- Chưa có line thì dùng tim đo được; chỉ khi không có khung đối diện nào để đo thì mới giả định mép khung ± 3000 và hỏi người dùng. Lối rộng 7600 thì tim = giữa hai mép, cách mép 3800. Chờ người dùng xác nhận trục trước khi vẽ hàng loạt.
- Phía lối xe của khung lấy từ đèn `C-PRKG`, không đoán.
- Báo người dùng các line vẽ lệch/nghiêng để họ sửa trước.

## 3. Đặt camera (ưu tiên 6 ô trước)
1. Camera 6 ô hai mặt (250 USD) cho các chỗ đối xứng hai phía, phủ 2–6 chỗ, tầm ±3800 quanh tâm. Cặp 03/03 căn giữa nhịp; cặp 02/02 căn đúng tâm cặp.
2. Phần còn lại: camera 3 ô (200 USD, 2–3 chỗ một chiều) hoặc 2 ô (185 USD, 1–2 chỗ). Gộp hai camera 2 ô cùng phía thành một camera 3 ô khi tổng ≤ 3 chỗ và khoảng bao ≤ 7900.
3. Mọi camera nằm trên trục (line xanh), cả camera 1 mặt.
4. Dãy xoay 60°/300°: camera 3 ô xoay cùng góc khung, cách mép 3000 vuông góc, ≤ 3 chỗ mỗi camera.

## 4. Cách đặt block camera trên MCP
- Không dùng `cad_draw_entities` để chèn block. Dùng `cad_copy_entities` (luôn `count=1`) từ camera mẫu bằng vector, rồi `cad_rotate_entities` quanh tâm camera. Camera quay xuống là mẫu gốc; hướng lên xoay 180°; lối dọc xoay ±90°.
- Kiểm tâm nguồn bằng extents (`cad_get_entity`) trước khi copy hàng loạt. Tối đa ~10 lệnh song song, nhiều hơn làm AutoCAD treo.
- Làm thử một vị trí, chụp cho người dùng duyệt, rồi mới nhân rộng.

## 5. Rà soát cuối
- Quét toàn bộ block, kiểm mỗi khung nằm trong tầm một camera (dung sai ≤ 400 mm), kiểm camera trùng (cùng loại, cách < 400–1500 mm), tính tổng chi phí theo loại × giá.
- Người dùng hay tự đặt/sửa tay camera trong lúc làm: luôn quét lại trước khi đặt thêm.
- Báo rõ ba việc tách biệt: đã thao tác, đã kiểm tra, đã lưu.
 Lối rộng 7600 thì tim = giữa hai mép, cách mép 3800. Chờ người dùng xác nhận trục trước khi vẽ hàng loạt.
- Phía lối xe của khung lấy từ đèn `C-PRKG`, không đoán.
- Báo người dùng các line vẽ lệch/nghiêng để họ sửa trước.

## 3. Đặt camera (ưu tiên 6 ô trước)
1. Camera 6 ô hai mặt (250 USD) cho các chỗ đối xứng hai phía, phủ 2–6 chỗ, tầm ±3800 quanh tâm. Cặp 03/03 căn giữa nhịp; cặp 02/02 căn đúng tâm cặp.
2. Phần còn lại: camera 3 ô (200 USD, 2–3 chỗ một chiều) hoặc 2 ô (185 USD, 1–2 chỗ). Gộp hai camera 2 ô cùng phía thành một camera 3 ô khi tổng ≤ 3 chỗ và khoảng bao ≤ 7900.
3. Mọi camera nằm trên trục (line xanh), cả camera 1 mặt.
4. Dãy xoay 60°/300°: camera 3 ô xoay cùng góc khung, cách mép 3000 vuông góc, ≤ 3 chỗ mỗi camera.

## 4. Cách đặt block camera trên MCP
- Không dùng `cad_draw_entities` để chèn block. Dùng `cad_copy_entities` (luôn `count=1`) từ camera mẫu bằng vector, rồi `cad_rotate_entities` quanh tâm camera. Camera quay xuống là mẫu gốc; hướng lên xoay 180°; lối dọc xoay ±90°.
- Kiểm tâm nguồn bằng extents (`cad_get_entity`) trước khi copy hàng loạt. Tối đa ~10 lệnh song song, nhiều hơn làm AutoCAD treo.
- Làm thử một vị trí, chụp cho người dùng duyệt, rồi mới nhân rộng.

## 5. Rà soát cuối
- Quét toàn bộ block, kiểm mỗi khung nằm trong tầm một camera (dung sai ≤ 400 mm), kiểm camera trùng (cùng loại, cách < 400–1500 mm), tính tổng chi phí theo loại × giá.
- Người dùng hay tự đặt/sửa tay camera trong lúc làm: luôn quét lại trước khi đặt thêm.
- Báo rõ ba việc tách biệt: đã thao tác, đã kiểm tra, đã lưu.


## Lưu ý khi dựng khung SPACE hàng loạt

Đọc `skills/cad-parking-layout/BAI-HOC-HAM-2.md` trước: xác định vùng làm việc, bind/explode xref hoặc chụp ảnh để biết phía ô đỗ, không đoán, và chạy đủ bước kiểm tra độ phủ sau mỗi lần sửa hàng loạt.
