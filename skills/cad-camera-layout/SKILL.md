---
name: cad-camera-layout
description: Bố trí camera giám sát chỗ trống (2/3/6 ô) cho bãi xe tầng hầm trên AutoCAD theo quy tắc chủ dự án đã dạy. Dùng sau khi đã có khung 01/02/03 SPACE, khi đặt camera hàng loạt hoặc rà độ phủ.
---

# Bố trí camera giám sát bãi xe

File này chỉ chứa **quy tắc đang hiệu lực**. Lịch sử đính chính, ví dụ tọa độ DRC607/CT5 nằm ở `BAI-HOC-CAMERA.md` (chỉ tra cứu, không làm theo khi khác file này).

Khung SPACE phải xong trước (`../cad-parking-layout/SKILL.md`). Tên block: `../TEN-BLOCK-EBS.md` (bản mới `EBS-CAMERA-02/03/06-SPACE`, bản cũ `cmr 2 dtt`, `cmr 3 dtt`, `cmr 6dtt`). Gặp trường hợp chưa có quy tắc thì hỏi chủ dự án, không suy đoán.

## 1. Hỏi trước khi bố trí
- Số lượng camera từng loại theo bill có bị khóa không. Nếu được đổi số lượng thì giữ tiêu chí nào (CT5: giá trị hạng mục gần bill, phủ đủ, không dồn cụm).
- Phạm vi thiết kế. Chủ dự án hay chỉnh tay giữa các lượt: đọc lại bản vẽ ngay trước khi sửa.

## 2. Loại camera

| Loại | Số mặt | Số chỗ phủ | Tầm dọc lane từ tâm camera |
| --- | --- | --- | --- |
| 6 ô | hai mặt | 2 đến 6, phải có ô ở **cả hai phía** lối xe | ±3800 |
| 3 ô | một mặt | 2 đến 3 | ±3800 |
| 2 ô | một mặt | 1 đến 2 | ±2550 |

Tia quét nằm sẵn trong block, không vẽ thêm. Giá tăng dần: 2 ô < 3 ô < 6 ô; hai camera 2 ô đắt hơn một camera 3 ô. Không ghi số tiền vào repo (repo công khai); cần tính tiền thì lấy bảng giá chủ dự án cung cấp riêng.

## 3. Trục đặt camera (line tim lane)
- **Mọi camera nằm đúng trên line tim lane**, kể cả camera một mặt và tuyến xiên.
- Line do chủ dự án kẻ. Kiểm layer và màu thật trên bản vẽ, không lọc cứng: DRC607 dùng line xanh ACI 3 trên `C-PRKG`/`E-SEC`; CT5 dùng `EBS-SMART-PARKING-DRIVEWAY` (lấy từ polyline HIDDEN layer `KL-A-ROAD` của mặt bằng).
- Chưa có line: đo bề rộng lane giữa hai ranh đối diện (mép khung phía lối xe, tường hoặc kết cấu), line = trung điểm (6000 → 3000 mỗi bên; 7600 → 3800; 5000 → 2500). Dim để chủ dự án kiểm, duyệt rồi mới đặt hàng loạt.
- Lane chỉ có khung một phía: theo tim đoạn liền kề cùng đường. Không có đoạn tham chiếu thì hỏi; nếu chủ dự án cho tạm dùng 3000 thì ghi rõ là giả định.
- Phía lối xe của khung lấy từ đèn `C-PRKG` hoặc từ block ô xe (xem skill khung), không đoán.
- Line vẽ nghiêng hoặc lệch so với khung (vài chục mm trở lên): báo chủ dự án sửa trước.
- Đoạn lane đầu dốc: không kẻ chéo qua ô đỗ. Từ line ngang đáy lane kẻ đoạn đứng ở trung điểm lane tới đường tường đầu dốc, rồi rẽ xiên cùng góc dãy khung lên line trên. Line cùng trục nối nhau, dừng ở giao điểm, không bắc qua lõi thang hay khu kỹ thuật.
- Khung không có line lane gần (CT5): camera 2 ô phía lối xe, giữa khung, tâm cách mép khung 3000 đến 3400 (2500 chấp nhận được).

## 4. Chọn loại và vị trí
Ưu tiên: **6 ô cho chỗ đối xứng hai phía → gộp 3 ô cho phần còn lại → 2 ô cho 1 đến 2 chỗ lẻ**. Trong các phương án phủ đủ thì chọn phương án rẻ nhất; không dùng loại lớn khi thừa tầm.

### Camera 6 ô
- Cặp 03 đối 03: căn giữa nhịp (3 ô = 7600, bước 8200). Ô không có khung vẫn tính trong nhịp.
- Cặp 02 đối 02: đặt đúng tâm cặp, không căn theo nhịp 7600.
- 03 một phía, phía đối diện còn khung bất kỳ chồng lên nhịp > 60 mm (kể cả 01 lệch lưới): đổi camera 3 ô thành 6 ô, giữ tâm nhịp 03.
- 02 + cặp 01 đối diện: đặt giữa khoảng bao của cả nhóm (lối dọc lệch nhau cũng vậy).
- Khung không lọt trọn tầm 6 ô (vắt ngang hai nhịp, lọt mép ngoài 400 mm): bổ sung camera 2 ô căn giữa khung đó.

### Camera 3 ô và 2 ô
- Đặt trên line, căn giữa nhóm khung, quay mặt vào khung.
- Gộp thành một camera 3 ô khi: cùng phía, cùng line, tổng ≤ 3 chỗ, khoảng bao ≤ 7900.
- 01 đứng riêng: camera 2 ô căn giữa khung (suy từ ảnh, chưa được xác nhận bằng lời; 01 sát camera sẵn có hoặc lối lệch tim thì hỏi).

### Tuyến xiên (60°/300°)
- Không áp công thức gom cứng: dựa vào ô đỗ thực tế, đủ góc quét, không sót ô, chọn loại rẻ nhất vẫn đủ.
- Camera xoay cùng góc khung, nằm trên line, cách mép phía lối xe 3000 theo phương vuông góc.
- Ví dụ đã duyệt: cặp `01 + 01` = một camera 3 ô; `01` lẻ = 2 ô; `02` đứng riêng = 2 ô; `02 + 01` kề (bao ≤ 8200) có thể là một camera 3 ô.
- Khung 01 xiên cách nhau khoảng 4100 đến 5400 (tâm đến tâm) nên một camera 3 ô thường chỉ phủ 2 khung.

### Ô khuyết tật `01 SPACE KT` (rộng 3600)
- Tính độ phủ theo tâm khung KT. Camera dùng chung không đủ tầm: (1) nhích dọc lane, vẫn trên line, không làm hụt khung bên; (2) nếu hụt nhiều thì tách thành hai camera 2 ô, mỗi cái đúng tâm một khung.
- Hụt dưới khoảng 330 mm mà chủ dự án xem ảnh thấy đủ thì giữ nguyên.
- Hai ô KT liền nhau (CT5): một camera 3 ô giữa cặp, trên line, dù cách mép khung 4000 đến 4900. Mới duyệt một vị trí, hỏi trước khi áp hàng loạt.

## 5. Đặt block trên MCP
**Tâm camera = điểm chèn + R(góc) · k**, với k là tâm cục bộ lấy từ một camera mẫu cùng loại: `k = R(−góc_mẫu) · (tâm_mẫu − điểm_chèn_mẫu)`. Điểm chèn nằm rất xa hình học.

- **Không dùng tâm extents** để đo camera cách line: quạt quét chỉ về một phía nên lệch khoảng 1170 mm. Extents chỉ dùng để so một bản mới đặt với bản mẫu cùng loại, cùng góc, cùng tỷ lệ.
- **Tỷ lệ lấy từ mẫu của chính bản vẽ**, không dùng 1 (DRC607: 6 và 2 ô 2.8283215, 3 ô 2.81769; CT5: 2.843841).
- Hai cách đã chạy được:
  1. `cad_copy_entities` từ mẫu (luôn `count=1`, count nhân vector) rồi `cad_rotate_entities` quanh tâm camera. Tối đa khoảng 10 lệnh song song, 20 lệnh trở lên làm AutoCAD treo.
  2. `cad_draw_entities` type `block` (≤ 100/lần) khi truyền đúng tỷ lệ, góc và điểm chèn tính theo công thức trên. Đặt thử một cái, kiểm trước rồi mới chạy loạt.
- Hướng so với mẫu quay xuống: lên +180°, trái −90°, phải +90°.
- Trước khi đặt, quét camera đã có quanh vị trí (chủ dự án có thể đã đặt tay).
- Camera chủ dự án đã đặt hoặc chỉnh tay là chuẩn: không tự dời; thấy lệch thì báo.

## 6. Quét độ phủ (chạy sau mỗi đợt sửa)
- Hướng quay mặt: f = góc `(rot − rot_mẫu − 90°)`.
- Khung được phủ khi có camera: khoảng cách vuông góc từ tâm camera tới cạnh lối xe của khung trong [2400, 4300]; camera 2/3 ô phải quay mặt về khung (f · n < −0.9); và `|u| + nửa bề rộng khung ≤ tầm + 400`.
- Phải đạt: 0 khung chưa phủ, 0 cặp camera cùng loại và hướng cách < 1500 mm, không camera dư.
- Camera một mặt lệch line quá 8 mm: kiểm nó phục vụ đúng khung thuộc line đó (tránh nhầm line vuông góc) rồi mới dời, chỉ dời vuông góc với line (camera chủ dự án đặt tay thì hỏi).
- Khung xiên 01 có thể bị báo "chưa phủ" sai: cần xem hình.
- Khung còn báo chưa phủ: khoanh trên layer không in (`EBS-SMART-PARKING-REVIEW`) cho chủ dự án xem, xóa vòng sau khi duyệt.
- Báo số lượng theo loại, các vị trí chưa khớp quy tắc, và tách ba việc: đã thao tác, đã kiểm tra, đã lưu (nhắc Ctrl+S).

## Ảnh ca mẫu
- `../../tham-khao/camera/ca-01-6-o-doi-xung-3-moi-ben.png`: camera 6 ô giữa hai dãy 3 ô đối xứng.
- `../../tham-khao/camera/ca-02-camera-3-o-1-mat-va-2-mat.png`: camera 3 ô một mặt và camera hai mặt.
- `../../tham-khao/camera/ca-03-camera-2-o-va-3-o-mot-mat.png`: camera 2 ô cạnh camera 3 ô.
