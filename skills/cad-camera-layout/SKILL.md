---
name: cad-camera-layout
description: Bố trí camera giám sát chỗ trống (2/3/6 ô) cho bãi xe tầng hầm trên AutoCAD theo quy tắc chủ dự án đã dạy, gồm các ca mẫu, đặt hàng loạt, rà độ phủ và bài học từng dự án.
---

# Bố trí camera giám sát bãi xe (đang học)

**Trạng thái:** bản nháp. Chủ dự án dạy từng ca; chỉ ca nào được xác nhận mới ghi vào đây. Không áp quy tắc của một ca cho trường hợp khác khi chưa được dạy, hãy hỏi lại.

**Phụ thuộc:** camera được đặt dựa trên các khung `01/02/03 SPACE` đã có (xem `../cad-parking-layout/SKILL.md`). Khung SPACE phải xong trước. Đọc `../../BAN-GIAO-AI-CAD.md` để biết DWG và trạng thái.

## Nguyên tắc chung (chủ dự án đã nói)

1. Camera đặt ngay **tim đường di chuyển** (lối xe).
2. Góc quét của **mỗi mặt** camera phải bao đủ và đúng các ô cần giám sát: không thiếu, không thừa.
3. Tia quét là hai đường nối mắt camera (chấm vàng ở mép block, phía mặt quét) tới hai đầu của dải ô cần giám sát, ở phía lối xe. Màu tia: xanh lá ở Ca 1, vàng ở Ca 2; chưa rõ quy ước, xem Câu hỏi còn mở.
4. Mọi số đo (tọa độ, kích thước, góc, layer, tên block) đọc từ hình học CAD, không đo từ pixel ảnh.

## Ca 1: 6 ô đối xứng, mỗi bên 3 ô

Ảnh mẫu: `../../tham-khao/camera/ca-01-6-o-doi-xung-3-moi-ben.png`

- Một camera giám sát **6 ô**: 3 ô ở một bên lối xe và 3 ô đối diện ở bên kia. Hai nhóm 3 ô phải **đối xứng nhau qua tim lối xe**.
- Camera nằm trên tim lối xe, ở giữa dải 3 ô theo phương dọc lối xe.
- Mỗi mặt có một cánh quét phủ trọn 3 ô: hai tia đi từ camera tới hai đầu mép phía lối xe của dải 3 ô (nơi có các ký hiệu tròn xanh).
- Camera nằm đúng giữa hai cạnh phía lối xe của hai dải đối diện; không đặt lệch về một bên.

## Ca 2: camera cho dải 3 ô, một mặt và hai mặt

Ảnh mẫu: `../../tham-khao/camera/ca-02-camera-3-o-1-mat-va-2-mat.png`. Chủ dự án nói đây là trường hợp đúng chuẩn của camera loại 3 chỗ trống. Những điểm dưới đây tôi đọc từ ảnh, chưa kiểm chứng trên CAD:

- **Camera một mặt** (màu cyan, chấm vàng chỉ ở một cạnh): dùng khi chỉ một phía lối xe có dải 3 ô. Camera vẫn nằm trên tim lối xe (đường tim đỏ có sẵn trong bản vẽ), căn giữa dải 3 ô, một cánh quét tới hai góc ngoài của khung `03 SPACE`.
- **Camera hai mặt** (màu xanh dương, chấm vàng ở hai cạnh): hai cánh quét về hai phía lối xe, như Ca 1.
- Tia quét xuất phát từ mắt camera (chấm vàng), không phải tâm block, và dừng ở hai góc đầu cuối của dải 3 ô phía lối xe.
- Camera hai mặt trong ảnh được căn theo dải 3 ô đầy đủ (`03 SPACE` phía trên) nên không nằm giữa khung `02 SPACE` phía dưới. Phía dưới, tia vẫn trải hết bề rộng 3 ô, kể cả một ô không có khung đỏ và không có ký hiệu xanh. Chưa rõ ô đó là gì (xem Câu hỏi còn mở).

## Ca 3: camera cho dải 2 ô (một mặt), đặt cạnh camera dải 3 ô

Ảnh mẫu: `../../tham-khao/camera/ca-03-camera-2-o-va-3-o-mot-mat.png`. Chủ dự án dạy đây là cách bố trí camera loại 2 chỗ trống. Điều đọc từ ảnh, chưa kiểm chứng trên CAD:

- Hai khung liền kề qua một cột: `03 SPACE` và `02 SPACE`, mỗi khung có camera riêng. Phía bên kia lối xe không có ô nên cả hai đều là camera một mặt.
- Camera 2 ô nằm trên cùng đường tim lối xe (đường đỏ nằm ngang) với camera 3 ô, và căn giữa khung `02 SPACE` theo phương dọc lối xe.
- Hai tia quét đi từ mắt camera tới hai góc đầu cuối của khung `02 SPACE` ở mép phía lối xe. Cánh quét của hai camera nằm gọn trong khung của mình, không chồng sang khung bên cạnh.
- Hai loại camera khác nhau ở dấu mắt và màu: camera 3 ô màu cyan có 3 chấm vàng, tia vàng; camera 2 ô màu xanh chanh có 2 vòng tròn, tia xanh lá. Chưa chắc đây là quy ước theo số ô hay chỉ là hiển thị (xem Câu hỏi còn mở).
- Trong ảnh có đường đỏ mảnh thẳng đứng đi qua tâm camera và tâm khung. Chưa rõ đó là đường trục có sẵn hay đường dựng; cần kiểm tra trên CAD.

## Cần đọc từ CAD trước khi vẽ (chưa kiểm chứng)

- Các biến thể block camera (một mặt, hai mặt, loại 3 ô với 3 chấm, loại 2 ô với 2 vòng): tên block, layer, màu, có phải cùng một block với thuộc tính khác hay là các block riêng.
- Các đường đỏ thẳng đứng đi qua tâm camera và khung: là đường trục có sẵn hay đường dựng.

- Tên block camera, layer, màu, tỷ lệ, góc xoay (trong ảnh camera là ký hiệu xanh dương có chấm vàng).
- Layer, màu, kiểu đường của tia quét xanh lá.
- Tim lối xe: đã có đường tim sẵn hay phải lấy trung điểm giữa hai mép lối xe.
- Cách nhận biết dải 3 ô khi dải đó gồm nhiều khung (ví dụ khung 02 SPACE cộng thêm một ô của khung kế bên).

## Câu hỏi còn mở (hỏi chủ dự án ở ca sau)

- Ca 2, phía dưới camera hai mặt: ô giữa cột và khung `02 SPACE` không có khung hay ký hiệu xanh là ô gì (ô không tính, lối đi, chỗ chưa làm)? Tia quét có luôn trải hết dải 3 ô giữa hai cột kể cả khi một ô trống không?
- Màu tia quét vàng và xanh lá, màu camera cyan và xanh dương: là quy ước theo loại camera, theo layer, hay chỉ là hiển thị?
- Camera một mặt: có dùng khi phía đối diện không có ô, và khi nào dùng hai mặt?
- Có camera loại 1 chỗ trống không? Cụm có 4 ô trở lên (hoặc khung 02 SPACE kề ô lẻ) thì tách thế nào: mỗi camera tối đa 3 ô?
- Loại camera (3 ô, 2 ô) có quyết định màu tia quét và hình dấu mắt không? Ở Ca 1 camera xanh dương có tia xanh lá, ở Ca 2 camera xanh dương có tia vàng, nên chưa suy ra được quy ước.

- Hai bên không đối xứng (3 ô một bên, 2 ô hoặc 1 ô bên kia) thì đặt thế nào?
- Dải ô bị cột, tường hoặc khu phòng chắn: camera đặt lùi hay dời?
- Giới hạn khoảng cách từ camera tới ô xa nhất; số camera tối đa trên một đoạn lối xe.
- Đầu lối xe hoặc ngã rẽ: quy tắc riêng?

## Quy trình mỗi lần vẽ

1. Xác nhận đúng DWG đang mở và Bridge xanh. Tìm các khung SPACE và lối xe liên quan.
2. Xác định ca (đối chiếu với các ca đã ghi). Nếu không khớp ca nào, dừng và hỏi chủ dự án.
3. Làm thử một vị trí nhỏ, chụp cho chủ dự án duyệt, rồi mới nhân rộng.
4. Báo số lượng camera đã đặt, các vị trí không khớp ca nào, và trạng thái lưu DWG (đã thao tác, đã kiểm tra, đã lưu là ba việc khác nhau).

## Quy tắc đã được xác nhận khi đặt hàng loạt (DRC607, Basement 1)

Ghi từ phiên làm thật; các số lấy từ hình học CAD của dự án này, dự án khác phải đo lại.

### Block camera
- `cmr 6dtt` (hai mặt, 6 ô), `cmr 3 dtt` (một mặt, 3 ô, cyan), `cmr 2 dtt` (một mặt, 2 ô, lime). Tia quét nằm sẵn trong block, không vẽ thêm.
- Không chèn block bằng `cad_draw_entities` (sai tỷ lệ/vị trí). Cách đúng: **copy** một camera mẫu theo vector rồi **xoay** quanh tâm camera. Điểm chèn của block nằm rất xa hình học nên chỉ dùng vector tương đối.
- `cad_copy_entities` luôn `count=1` (count nhân vector, ra bản thừa). Mỗi đợt tối đa khoảng 10 lệnh song song; 20+ lệnh cùng lúc làm AutoCAD treo. Nhắc người dùng Ctrl+S sau mỗi đợt.

### Hình học đặt camera
- Lối xe rộng 6000: camera nằm tim lối xe, cách mép khung 3000. Chiều sâu khung 5000.
- Căn camera theo **nhịp** (3 ô = 7600, bước nhịp 8200), căn giữa nhịp, không căn theo từng khung. Ô không có khung vẫn tính trong nhịp.
- Phía quay mặt của khung xác định bằng đèn C-PRKG (đèn nằm phía lối xe), không đoán.
- Camera 02 + 02 đối diện: dùng một camera 6 ô hai mặt. 02 lẻ: camera 2 ô một mặt.
- Hướng: lối ngang, khung phía dưới = mẫu gốc (quay mặt xuống); khung phía trên = xoay 180° quanh tâm. Lối dọc: khung bên trái quay -90°, bên phải +90°.
- Đường xanh lá là trung điểm tuyến lối xe; tim đã đo từ hình học, không từ ảnh.

### Cách làm (quy trình đã chạy được)
1. Liệt kê toàn bộ block, tính hình chữ nhật thật từ vị trí + góc xoay + bbox cục bộ của khung.
2. Xác định phía lối xe bằng đèn, nhóm theo tim lối xe và nhịp, tính vector từ camera mẫu.
3. Tạo bản mẫu cho từng loại/hướng, kiểm extents bằng `cad_get_entity`, rồi mới copy hàng loạt.
4. Loại riêng các ca mơ hồ (khung xoay 60°/300°, lệch lưới, lối xe rộng, 01 lẻ, nhịp 3 ô hướng lên) và hỏi chủ dự án, không tự đoán.

### Camera 3 ô hướng lên (xác nhận qua ảnh chủ dự án)
- Nhịp 03 SPACE nằm phía trên lối xe ngang, phía dưới là phòng/không có khung: dùng camera cyan `cmr 3 dtt` **xoay 180° quanh tâm camera**, trên tim lối xe, căn giữa nhịp; tia lên hai góc khung. Camera 2 ô lime tương tự: hướng về khung 02 (xuống hoặc lên).
- Quy trình: copy từ camera mẫu quay xuống (`1891EF`) theo vector, rồi `cad_rotate_entities` 180° quanh tâm. Kiểm extents: thân camera lệch +668/-3000 so với tâm theo phương quay mặt.

### 01 SPACE đứng riêng (suy từ ảnh chủ dự án, chưa có xác nhận bằng lời)
- Khung 01 SPACE đơn lẻ (không nằm trong nhịp 03): dùng camera lime `cmr 2 dtt` một mặt, trên tim lối xe, căn giữa khung 01 (2600), quay mặt về khung. Cách đặt như 02 lẻ (copy từ `189608`, xoay 180° nếu khung ở trên, lối dọc dùng bản xoay ±90°).
- Chỉ đặt khi khung 01 cách các 01/02 khác > 4500 (không chồng thân camera). Cụm 01 liền kề, 01 sát camera sẵn có, hoặc lối xe lệch tim (ví dụ y = tim − 250) thì hỏi chủ dự án.

### Đối diện còn ô thì dùng camera 6 ô hai mặt (chủ dự án sửa, lối dọc)
- Khung 03 SPACE ở một phía lối xe mà phía đối diện còn **một ô bất kỳ** (kể cả 01 SPACE lệch, chỉ phủ một phần nhịp), thì **không** dùng camera 3 ô một mặt: dùng `cmr 6dtt` hai mặt, đặt tim lối xe, căn giữa nhịp 03.
- Cách kiểm: với mỗi camera 3 ô, tìm khung 01/02/03 ở phía đối diện (ax ≈ tim lối xe ± 3000) có đoạn chồng lên nhịp 3 ô (> 60 mm). Có thì đổi sang 6dtt. Áp dụng cả lối ngang và lối dọc; chưa kiểm cho camera 2 ô.
- Trước khi copy hàng loạt, kiểm trùng vị trí: chủ dự án có thể đã đặt tay camera tại cùng chỗ.

### Ca khó: cột 01 SPACE đối diện 03/02 (chủ dự án minh họa, lối dọc x=70579)
Ảnh: khung 03/02 một phía; phía đối diện là hai cặp 01 SPACE xen lẫn.
- 03 không có gì đối diện: camera cyan 3 ô một mặt.
- 03 có 01 đối diện chồng một phần: camera xanh dương 6 ô hai mặt, căn giữa khung 03.
- 02 + cặp 01 đối diện (`BFC` + `BF9/BFA`): một camera 6 ô hai mặt, **y = tâm của hợp (02 ∪ các 01 đối diện)**, ví dụ -41622..-33947 → tâm -37785 (chủ dự án đặt -37752).
- 01 còn thừa, không nằm trong tầm 6 ô nào (`BF7`): camera lime 2 ô một mặt, căn giữa khung 01 đó.
- Chủ dự án thường đã đặt tay ví dụ này trong DWG: **trước khi copy luôn quét camera đã có (extents) quanh vị trí để khỏi trùng**; handle nhảy số bất thường (A0C6–A0CE) là dấu hiệu.

## NGUYÊN TẮC CHUNG cho ca khó (chủ dự án xác nhận bằng lời)
Khi vị trí khó bố trí (cụm ô lẻ, hai phía không đều nhau):
1. **Ưu tiên camera 6 (hai mặt) trước**, sao cho phủ đủ các chỗ trống đối xứng hai phía.
2. **Sau đó mới bổ sung** camera 2 ô hoặc 3 ô một mặt cho phần còn thừa.
3. Sức chứa mỗi loại:
   - Camera 6 (`cmr 6dtt`, hai mặt): phủ 2, 3, 4, 5 hoặc 6 chỗ, các chỗ nằm **đối xứng hai phía** lối xe.
   - Camera 3 (`cmr 3 dtt`, một mặt): phủ 3 hoặc 2 chỗ, một chiều.
   - Camera 2 (`cmr 2 dtt`, một mặt): phủ 2 hoặc 1 chỗ, một chiều.
Ví dụ ảnh chủ dự án: ba 01 SPACE phía trên + 02 SPACE phía dưới (tổng 5 chỗ) → một camera 6 xanh dương phủ cả hai phía, cộng một camera 2 ô lime cho phần 01 còn thừa.

### Lối ngang: camera 3 ô → 6 ô khi phía đối diện còn khung lệch lưới (chủ dự án xác nhận qua ảnh trước/sau)
- Nhịp 03 SPACE một phía, phía đối diện có 01/02 SPACE **lệch lưới** (chỉ chồng một phần nhịp 03): vẫn đổi camera 3 ô thành camera 6, căn giữa nhịp 03 (giữ nguyên tâm nhịp).
- Camera 6 quét được khung đối diện nằm trong ±3800 quanh tâm. Khung nào vắt ngang hai nhịp, 6 không quét hết: **bổ sung camera 2 ô lime một mặt**, căn giữa khung đó.
- Kiểm: với mỗi camera một mặt, tìm khung phía đối diện (cách tim 3000) có đoạn chồng lên nhịp > 60 mm. Đây là bước bổ sung cho kiểm tra "nằm trọn trong nhịp" ở trên.
- Chủ dự án đã tự đổi 3 nhịp (x=22179/30379/38579, y=-5547). Tôi đổi thêm 10 nhịp: x 383979 (y -38347), 136979 và 251779 (y -87347), 202579 (y -71147), 153379, 161579, 235379, 400362 (y -5547), 235379 (y -21947), 467674 (y 6003).

### Lối dọc: cột 01/02 hai phía lệch nhau (chủ dự án xác nhận qua ảnh trước/sau)
- Bước 1: camera 6 ở chỗ có khung hai phía nằm trong tầm ±3800 (kể cả khung 01/02 lệch nhau), tâm đặt ở giữa nhóm khung được phủ.
- Bước 2: khung còn lại không vào tầm camera 6 nào → camera 2 ô lime một mặt (hoặc 3 ô nếu đủ 3 chỗ), căn giữa khung/cụm khung đó.
- Quy trình quét tự động đã dùng: tính tâm mọi camera `cmr` hiện có từ vị trí chèn (bù offset theo góc xoay, lấy từ camera mẫu), kiểm khung nào chưa nằm trong tầm camera cùng phía rồi mới đề xuất; như vậy không trùng camera chủ dự án đặt tay.

### Ưu tiên 6 trước, 2/3 ô sau (chủ dự án sửa "SAI" → "ĐÚNG")
- Cấu hình SAI: hai camera 2 ô một mặt đặt cho hai khung 02 đối diện nhau lệch nhau, bỏ sót 01 ở phía kia.
- ĐÚNG: một camera 6 đặt giữa cặp khung đối diện (vd 01 bên này + 02 bên kia), camera 2 ô chỉ dành cho phần còn lại.
- Thuật toán đã chạy trên cả bản vẽ DRC607 (xem scratchpad `sweep2.py`, `plan_sweep2.py`): chỉ giữ camera 6 cố định; với mọi khung chưa nằm trong tầm 6 → chọn tâm c sao cho nhiều chỗ đối xứng nhất (cần cả hai phía, khung nằm trong c ± 3800 + 700); lặp; phần dư gộp cùng phía thành camera 2 ô (≤2 chỗ, dài ≤ 5800) hoặc 3 ô (3 chỗ). Camera 2/3 ô cũ trùng vị trí thì giữ, không đặt lại; camera 2/3 ô cũ không còn trong kế hoạch thì xóa.
- Cạm bẫy đã gặp: nguồn copy phải kiểm tâm bằng extents trước (camera 2 ô: tâm = max extents − 663 theo phương quay mặt); 18A082 từng bị tính nhầm tâm y lệch 4555 mm, làm 5 camera sai rồi phải đặt lại.
- Sau khi đặt xong luôn quét lại: số khung chưa phủ và camera trùng (cùng loại, cùng hướng, cách < 400 mm).

### Khung xoay 60°/300° (chủ dự án đặt mẫu và xác nhận "ĐÚNG")
- Dãy khung xoay chéo dùng camera 3 ô (`cmr 3 dtt`) **xoay cùng góc với khung** (khung 60° → camera 59.99°; khung 300° → 299.99°), kể cả khi nhóm chỉ có 2 chỗ.
- Tim lối xe là đường chéo (đường xanh lá). Camera cách mép phía lối xe của khung đúng **3000** theo phương vuông góc, căn giữa nhóm theo phương dọc dãy, quay mặt vào khung.
- Chia nhóm theo dãy: mỗi camera ≤ 3 chỗ; nếu có 02 thì bắt đầu từ đầu có 02 (02 + 01 kề = 3 chỗ, phần còn lại một nhóm); dãy toàn 01 chia đều (6 → 3+3, 4 → 2+2).
- Công thức: u = (cosθ, sinθ) dọc dãy, v = (−sinθ, cosθ) là phương độ sâu, phía lối xe lấy từ đèn C-PRKG. Tâm camera = tâm khoảng bao nhóm theo u; theo v = tâm khung + phía × (sâu/2 + 3000). Góc camera = (hướng nhìn vào khung − 90°). Copy từ `1891EF` (quay 180°, tâm biết trước) rồi xoay (góc − 180°) quanh tâm đích.
- Đã đặt: 6 camera (`18A1B6`–`18A1BB`) cho 3 cụm còn lại; cụm đầu (khung 60° quanh x≈-8000) chủ dự án đặt tay (`18A16F`, `18A18C`), sai lệch với công thức khoảng 0,2–0,4 m.

### Rà soát cuối (dung sai)
- Kiểm "khung nằm trong tầm camera" với dung sai nhỏ (≤ 400 mm), không dùng 700: dung sai lớn che lỗi camera 6 đặt lệch tâm (ví dụ 03/03 đối diện lệch 400 mm, 02/02 lệch 1350 mm).
- Camera 6 cho cặp đối diện luôn đặt đúng tâm khoảng bao của cặp; khung 02/01 chỉ lọt mép tầm 6 (ngoài 400–600 mm) thì bổ sung camera 2 ô căn giữa khung đó.
- Quét lại sau mỗi đợt: khung chưa phủ (dung sai 400), camera trùng cùng loại/hướng cách < 1500 mm.

## Chi phí camera (chủ dự án): tối ưu tiền khi vẫn quét đủ
- Giá: camera 2 ô **185 USD**, camera 3 ô **200 USD**, camera 6 **250 USD**.
- Hai camera 2 ô (370 USD) cho hai chỗ cùng phía trong một nhịp ≤ 7600 (kể cả 7700): thay bằng **một camera 3 ô** (200 USD), đặt giữa khoảng bao hai chỗ, quay mặt vào khung. Ví dụ: hai 01 SPACE dọc cách nhau 2500 → một camera 3 ô cyan (xác nhận "ĐÚNG").
- Gộp khi: cùng phía, cùng tim lối xe, tổng ≤ 3 chỗ, khoảng bao ≤ 7600 + 300. Ngược lại giữ hai camera.
- Ưu tiên thứ tự: camera 6 cho các chỗ đối xứng → gộp 3 ô cho phần còn lại → 2 ô chỉ khi chỉ còn 1–2 chỗ lẻ không gộp được.
- Quét tổng chi phí sau mỗi đợt (đếm theo loại × giá) để báo chủ dự án. Bản vẽ DRC607 sau đợt gộp: 167 camera 6, ~107 camera 3 ô, 88 camera 2 ô ≈ 79.6k USD (chưa tính phụ kiện).

### Cặp 02 + 02 đối diện: camera 6 đặt đúng tâm cặp (chủ dự án sửa qua ảnh trước/sau)
- Hai khung 02 SPACE đối diện nhau cùng khoảng x (rộng 5100): camera 6 đặt **đúng giữa cặp** (tâm = trung bình bốn mép), không căn theo nhịp 7600 như cặp 03/03 (ô trống 2500 bên cạnh bị bỏ qua). Ảnh ĐÚNG: tia từ camera tới hai đầu nhịp 7600 quanh tâm cặp.
- Đã dời 16 camera 6 ở các cặp 02/02 về đúng tâm (lệch cũ 400–1350 mm).
- Khung 01 kề sát (vd 186DF7) nằm ngoài tầm ±3800 của camera 6 → bổ sung camera 2 ô.

## Lối xe rộng 7600 (xác nhận bởi chủ dự án)
- Lối xe rộng 7600 (hoặc ~7300) giữa hai khung đối diện: tim camera đặt ở GIỮA lối, cách mép khung 3800 (không phải 3000).
- Hai bên đối xứng thì dùng 1 camera 6 ô tại tim lối, căn giữa theo nhịp khung dài hơn (thay cho 3 ô + 2 ô cũ).
- Phát hiện: cặp khung đối diện có (mép ± 3000) lệch 300–3500 và chồng nhau dọc lối.
- Camera 1 mặt (3 ô, 2 ô) trên lối rộng 7600 cũng phải đặt trên trục tim lối (cách mép khung 3800), cùng trục với camera 6 ô. Không để ở 3000 như lối 6000.
- Cách làm: dời ngang camera 1 mặt từ trục cũ (mép+3000) sang trục tim lối; giữ nguyên hướng quay và vị trí dọc lối.

## Line tim đường (xanh lá) = trục đặt camera (chủ dự án xác nhận)
- Chủ dự án kẻ tim các tuyến đường giao thông bằng line màu xanh lá (ACI 3) trên layer `C-PRKG` hoặc `E-SEC`. Đó là trục đặt camera: tim camera nằm trên line, dọc theo trung điểm lối.
- Khi bản vẽ có line xanh lá, đọc chúng trước (`cad_list_entities` type Line, `cad_get_entity` để xem màu) và dùng làm trục. Không tự suy trục từ khung nữa.
- Rà soát một line: lấy các khung SPACE cùng phương, có (mép khung ± 3000) trùng line và chồng nhau dọc theo line.
  - Lệch 0: lối 6000, camera cách mép 3000.
  - Lệch ±800 (hoặc ±650/±250): lối rộng; camera phải dời vào đúng line. Camera 1 mặt cũng vậy.
- Tìm camera lệch line: camera 1 mặt/2 mặt có tọa độ ngang (lối dọc) hoặc dọc (lối ngang) khác line quá ~8 mm thì dời bằng `cad_move_entities`, chỉ theo phương vuông góc với line.
- Cẩn thận dương tính giả: camera của lối vuông góc có thể nằm gần một line ngang chỉ vì trùng vị trí. Kiểm tra camera có phục vụ khung thuộc line đó (khung cùng phương, camera hướng về khung) rồi mới dời.
- Line vẽ lệch (nghiêng vài chục mm hoặc 100 mm so với khung) cần báo chủ dự án sửa line trước khi căn camera vào.
- Số liệu đọc từ CAD, không đo trên ảnh chụp. Dữ liệu từ lần quét trước có thể cũ sau khi dời camera: quét lại trước khi kết luận.

## Cách xác định line xanh: đo bề rộng lane giữa hai ô đối diện (chủ dự án xác nhận)
- Muốn biết line xanh nằm đâu, **đo khoảng cách giữa hai mép khung đối diện nhau qua lane** (mép phía lối xe của hai dãy ô). Đó là bề rộng lane thật; không giả định luôn 6000.
- Line xanh = **trung điểm** của khoảng đó: mỗi bên cách mép khung bằng một nửa bề rộng lane (6000 → 3000; 7600 → 3800; 7300 → 3650; ...).
- Camera đặt trên line xanh này để các mặt của camera 2 mặt quét **cân đối** hai phía (cùng khoảng cách tới hai dãy ô).
- Quy trình đo từ CAD: lấy hình chữ nhật thật của khung (vị trí + góc xoay + bbox cục bộ), xác định phía lối xe bằng đèn C-PRKG, rồi với mỗi cặp khung đối diện chồng nhau dọc lane: `rộng = |mép phía này − mép phía kia|`, `tim = (mép1 + mép2) / 2`.
- Lane chỉ có khung một phía: giữ tim của đoạn lane liền kề đã đo (cùng đường). Không có đoạn đo nào để tham chiếu thì hỏi chủ dự án, không mặc định 3000.
- Sau khi xác định, kiểm line xanh chủ dự án kẻ có trùng tim đo được không (lệch > 8 mm thì báo); camera sai trục thì dời vuông góc với line.
- Ví dụ chủ dự án minh họa (lối dọc, 03 SPACE và 02 SPACE bên trái, 03 SPACE bên phải): lane rộng 6000 giữa hai mép đối diện, line xanh ở giữa nên cách mép khung 3000; camera 3 ô (cyan) và 2 ô (lime) nằm đúng trên line xanh, hướng về khung bên trái.
- Lane hẹp 5000 (chủ dự án minh họa): hai ranh của lane là mép tường/kết cấu và đường lưới (không phải hai khung SPACE), line xanh vẫn ở giữa, cách mỗi ranh 2500. Quy tắc tổng quát: bề rộng lane = khoảng cách giữa hai ranh lối xe đối diện (mép khung SPACE, tường hoặc kết cấu), line xanh = trung điểm.
- Ví dụ lối ngang 6000 (chủ dự án minh họa): hai dãy 03 SPACE đối diện (trên và dưới) cách nhau 6000 giữa hai mép đỏ phía lối xe. Line xanh nằm ngang ở giữa, cách mỗi mép 3000. Camera 6 ô (xanh dương) và camera 3 ô (cyan) đều đặt đúng trên line này; tia vàng đi từ camera tới hai góc đầu cuối của mỗi dải 3 ô. Cách xác định line: đo mép đỏ trên → mép đỏ dưới = 6000, lấy trung điểm.
- Ví dụ lối dọc 7600 với các 01 SPACE hai phía (chủ dự án minh họa): đo 7600 giữa mép khung 01 bên phải và mép khung bên trái, line xanh dọc ở trung điểm (cách mỗi mép 3800). Camera 6 ô (xanh dương) và các camera 2 ô (lime) đều nằm trên line, quay mặt về khung.
- **Quy trình chuẩn của chủ dự án để có line xanh: dim khoảng cách lane (giữa hai mép đối diện), rồi vẽ line xanh tại trung điểm lane.** Khi vẽ line bằng MCP, tính trung điểm từ hình học CAD (không từ ảnh), vẽ line ACI 3 trên layer `C-PRKG`, và dim để người dùng kiểm.

## Lane đầu dốc / lối xiên (bài học hầm 2 DRC607)

- Không nối thẳng một đường xiên cắt chéo qua ô đỗ để làm line xanh. Đoạn lane xiên (dốc) chỉ bắt đầu từ chỗ lối đi hết ô đỗ.
- Cách vẽ đúng (chủ dự án duyệt): từ line ngang ở đáy lane, kẻ **đoạn đứng ở trung điểm lane** (đo khoảng cách giữa hai cạnh đối nhau, ví dụ 6000 thì 3000 mỗi bên) lên tới đường tường đầu dốc; từ đó rẽ **xiên 60°** (cùng góc với dãy khung xiên) lên line ngang phía trên. Hai điểm giao với đường thẳng là điểm giao nhau, dừng tại đó.
- Line cùng trục nối với nhau và dừng ở điểm giao với lane vuông góc (kéo tối đa ~15000, cắt phần thừa tối đa ~4000); không bắc qua khoảng trống lớn (lõi thang, kỹ thuật).
- Lane một phía không đo được bề rộng thì tạm đặt cách cạnh đèn 3000 (giả định 6000), ghi rõ cho chủ dự án kiểm tra.
- Điểm rẽ của 3 lối xiên còn lại lấy theo cùng độ dốc và cao độ với lối đã duyệt; đối chiếu bằng hình với mặt bằng.

## Đặt camera hàng loạt bằng cad_draw_entities (đã kiểm chứng ở hầm 2 DRC607)

Có thể đặt camera hàng loạt (≤100/lần) bằng `cad_draw_entities` type `block` nếu truyền **đúng tỷ lệ** và tính điểm chèn theo công thức; đừng truyền scale=1 (sai tỷ lệ). Phải kiểm bằng `cad_get_entity` (extents) trước khi chạy hàng loạt.
- Tỷ lệ block trong bản vẽ này: `cmr 6dtt` và `cmr 2 dtt` = 2.8283215, `cmr 3 dtt` = 2.81769 (đo bằng cách so extents với bản mẫu; dự án khác phải đo lại).
- Mỗi block có điểm chèn rất xa hình học, nên điểm chèn = tâm đích − R(rot)·(tâm local). Tâm local lấy từ một camera mẫu: local = R(−rot_mẫu)·(tâm_mẫu − điểm_chèn_mẫu).
- Mẫu quay xuống (rot 180 với 6/3 ô, 359.95 với 2 ô; thân 2 ô lệch 0.05° là bình thường). Quay mặt: lên +180°, trái −90°, phải +90° so với rot mẫu.
- Thuật toán gom: với mỗi line xanh, gắn khung có cạnh đèn cách line 2400–4300; camera 6 ô trước (tâm khoảng bao khung hai phía, tầm ±(3800+400), cần cả hai phía), phần dư gom về camera 3 ô (≤3 chỗ, ≤7900) rồi 2 ô. Khung xiên 60°/300°: camera 3 ô xoay cùng góc, tâm cách cạnh đèn 3000.
- Kết quả hầm 2: 210 camera 6, 81 camera 3 (kể cả 14 xiên), 79 camera 2, đã khớp bộ đếm `cad_count_block_references`.
- **Sửa (chủ dự án, tuyến xiên hầm 2):** tuyến xiên cũng theo loại camera theo số chỗ: nhóm 1–2 chỗ (một 02 hoặc một 01) dùng camera 2 ô `cmr 2 dtt` xoay cùng góc; chỉ nhóm đủ 3 chỗ (02 + 01 kề) mới dùng camera 3 ô. Không mặc định camera 3 ô cho cả dãy xiên.

## Quét độ phủ camera bằng hình học (hầm 2 DRC607, kết quả 588/588 khung)
- Lấy toàn bộ block `cmr` và khung SPACE bằng `cad_list_entities`; tâm camera = điểm chèn + R(rot)·local (local tính từ camera mẫu). Hướng quay mặt: f = (cos(rot − rot_mẫu − 90°), sin(...)).
- Một khung được phủ khi có camera: khoảng cách vuông góc từ tâm camera tới cạnh đèn của khung ∈ [2400, 4300]; camera 3 ô và 2 ô phải quay mặt về khung (f · n < −0.9), camera 6 ô thì không cần; và khung nằm trọn trong tầm dọc lane |u| + nửa bề rộng khung ≤ tầm + 400 (tầm: 6 ô và 3 ô 3800, 2 ô 2550).
- Phải đạt: 0 khung chưa phủ, 0 khung bị phủ hai lần, 0 cặp camera cùng loại/hướng cách < 1500 mm. Sau mỗi lần sửa camera chạy lại.
- Nhắc người dùng Ctrl+S; phép quét này chỉ kiểm hình học, vẫn cần chủ dự án xem hình ở các lane một phía (giả định rộng 6000).

## Rà soát hầm 1 theo quy tắc hầm 2 (DRC607)
- Khung có số đèn không khớp loại: kiểm vị trí đèn trước. Một khung 03 chỉ có 2 đèn → đổi thành 02 SPACE căn tâm theo hai đèn (camera 6 đối diện vẫn giữ nếu tâm khoảng bao không đổi). Một khung 03 đủ 2 đèn trên hàng và một đèn nằm lệch hàng ~2000 mm → đèn bị đặt sai, dời đèn về hàng thay vì đổi khung.
- Tuyến xiên: nhóm theo số chỗ, không theo khoảng cách. Bắt đầu từ đầu có 02: 02 + 01 kề (khoảng bao ≤ 8200) = camera 3 ô; 02 đứng riêng hoặc nhóm 1–2 khung 01 = camera 2 ô; ba khung 01 = camera 3 ô; sáu 01 = 3+3; bốn 01 = 2+2 (camera 2 ô).
- Phép quét hình học cho khung xiên 01 cách nhau ~4500 sẽ báo "chưa phủ" dù camera ba chỗ đã đặt đúng; đó là sai lệch của phép kiểm, cần xem hình.

- **Sửa lại (chủ dự án, hầm 1 DRC607, ưu tiên 6 → 3 → 2):** tuyến xiên có **2 chỗ 01 kề nhau** cũng dùng camera 3 ô `cmr 3 dtt` (không dùng 2 ô); camera 3 ô giữ cùng tâm với camera 2 ô cũ (tâm cách mép đèn 3000, giữa nhóm), xoay = góc camera 2 ô − 359.94758 + 180, scale 2.81769. Chỉ nhóm **1 chỗ lẻ** mới dùng camera 2 ô. Quy tắc này thay cho dòng "nhóm 1–2 chỗ dùng camera 2 ô" phía trên đối với cặp 2 chỗ.

- **Sửa (chủ dự án, hầm 1 DRC607): tuyến xiên khung 01 cách nhau ~4100–5400 (tâm–tâm), nên một camera 3 ô chỉ phủ tối đa 2 khung** (3 khung có span ~8900 > tầm ~7600 → bị coi là SAI). Quy tắc gom: đi từ đầu 02; `02 + 01` kề = 1 cam3 (span ≤ 8200); các 01 còn lại ghép **từng cặp** = cam3; dư 1 khung lẻ = cam2. Sáu khung 01 = 3 cam3 (2+2+2), không còn 3+3. Tâm camera = tâm nhóm khung + 4320 mm theo pháp tuyến về phía line xanh (cách mép đèn 3000), xoay cùng góc cũ của tuyến.

- **Mẫu đúng do chủ dự án duyệt (hầm 1 DRC607, tuyến xiên có 02 ở đầu + 3 khung 01):** cam3 #1 phủ cặp `01 + 01` đầu tuyến; cam3 #2 phủ `01` thứ ba kề khung 02 (tâm nhóm lệch về phía 02); **khung 02 vẫn giữ thêm một cam2 riêng** đặt ở phía 02 (cam2 xoay 119.636° cho tuyến 299.69°). Tức là 02 đầu tuyến được cam2 riêng, các 01 gom từng cặp bằng cam3, không gom 3 khung 01 vào một cam3. Dùng mẫu này khi gặp tuyến tương tự ở bản vẽ khác.

- **Thay mẫu ngay phía trên bằng mẫu rẻ hơn, đúng hơn (chủ dự án duyệt, hầm 1 DRC607):** tuyến xiên có 02 ở đầu + ba khung 01 = **1 cam3 cho cặp `01 + 01`, 1 cam2 cho khung `01` lẻ, 1 cam2 cho khung `02`** (3 camera, 200 + 185 + 185 USD, rẻ hơn 2 cam3 + 1 cam2). Quy tắc chung cho tuyến xiên (ưu tiên 6 → 3 → 2 nhưng không dùng loại lớn khi thừa tầm): ghép cặp 2 khung 01 kề nhau = cam3; khung 01 lẻ = cam2; khung 02 đứng riêng = cam2; chỉ `02 + 01` gộp một cam3 khi 02 không có cam riêng và span ≤ 8200. Khung lẻ không được kéo vào cam3 của cặp khác.

- **BẮT BUỘC (chủ dự án nhắc lại): mọi camera, kể cả tuyến xiên, phải nằm đúng TRÊN line xanh** (khoảng cách từ tâm camera tới line ≈ 0). Sau mỗi lần đặt/đổi camera phải đo lại khoảng cách tới line xanh (dùng tâm = trung điểm extents, tính vuông góc tới đoạn xiên) rồi dời camera dọc pháp tuyến cho về 0. Công thức "cách tâm khung 4320" ở trên là SAI; lần đặt đầu bị lệch ~1170–1225 mm khỏi line. Đừng dời camera theo ước lượng hình ảnh: lấy tọa độ line xanh từ `cad_list_entities` (layer C-PRKG, type Line).

- **ĐÍNH CHÍNH quan trọng (đo lại, hầm 1 DRC607):** vị trí camera cam3/cam2 đặt bằng tâm khối (vị trí chèn + R(góc)·k, k3 = (−5316231.5565, −1571184.7699) cho `cmr 3 dtt` scale 2.81769) **nằm đúng trên line xanh (sai số ≤ 2 mm)**, kể cả tuyến xiên. Phần "đo bằng trung điểm extents" và "dời 1170–1225 mm" ở mục ngay trên là **SAI**: extents của khối camera lệch ~1170 mm so với tâm thật vì quạt vàng chỉ về một phía. Khi kiểm camera có nằm trên line hay không, phải dùng tâm khối (insert + R·k), không dùng extents/ảnh. Không tự dời camera đã đặt theo tâm khối; chủ dự án đã chỉnh tay và đúng chuẩn, hãy dùng vị trí đó làm chuẩn.

- **Nguyên tắc tổng cho tuyến xiên (chủ dự án chốt):** không áp công thức cứng. Dựa vào mặt bằng ô đỗ (xref) và các khung SPACE thực tế, chọn camera 3 ô hoặc 2 ô sao cho **đủ góc quét, không bỏ sót ô SPACE nào**, rồi dừng ở mức đó (ưu tiên loại rẻ nhất vẫn đủ phủ). Các mẫu 3+2+2 / cặp 01 = cam3 ở trên chỉ là ví dụ đã duyệt, không phải luật bắt buộc; luôn đối chiếu phạm vi quét thực tế của từng nhóm.

## Khung 01 SPACE KT (3600) và tầm quét camera (hầm 1 DRC607, chủ dự án xác nhận từng vị trí qua ảnh)

- Khung `01 SPACE KT` rộng 3600 (rộng hơn 01 thường 2600 một mét) nên camera dùng chung với khung kế bên có thể không phủ hết mép ngoài theo hình học (tầm quét tính: cam6/cam3 ±4200, cam2 ±2950 tính từ tâm camera, cộng nửa bề rộng khung).
- Xử lý theo thứ tự: (1) nhích camera dọc lane (vẫn trên line xanh) cho đủ tầm mà không làm hụt khung kế bên; (2) nếu nhích làm hụt khung bên cạnh nhiều (cả hai khung đều cần phủ trọn) thì tách thành **hai cam2**, mỗi cam2 đặt đúng tâm một khung dọc lane, camera cũ (cam3/cam6/cam2 chung) xóa. Hướng cam2 = hướng cam3 cũ + 179.94758° (quay mặt về cùng phía ô).
- Hụt tầm theo tính toán dưới khoảng 330 mm mà chủ dự án xem ảnh và thấy góc quét đủ thì giữ nguyên, không thêm camera. Chủ dự án duyệt bằng mắt từng vị trí; hình học 4200/2950 là ngưỡng thận trọng hơn thực tế.
- Kết quả hầm 1: 556 khung, 360 camera (172 cam6, 104 cam3, 84 cam2), không khung nào thiếu camera. Một vị trí tách hai cam2 (thay cam3 18A965 bằng hai cam2 cho KT 1B7C3D và 02 186BEC); năm vị trí còn lại giữ nguyên.
- Đồng bộ layer: mọi `01 SPACE KT` nằm cùng layer `E-SEC` với 01/02/03 SPACE (khung chủ dự án tự đặt trước đó nằm C-PRKG, đã chuyển).

## Bài học dự án CT5 (bản vẽ thứ hai, chủ dự án đã chỉnh và duyệt)

Số liệu của riêng dự án này; dự án khác phải đo lại.

- **Tỷ lệ block camera theo mẫu của bản vẽ:** CT5 đúng là 2.843841 (chủ dự án chỉnh mẫu). Đừng chèn scale 1.
- **Khung không có line lane gần:** camera 2 ô ở phía lối xe, căn giữa khung, tâm cách mép khung 3000 đến 3400 (2500 vẫn chấp nhận).
- **Hai ô khuyết tật kề nhau:** một camera 3 ô giữa cặp, đặt trên line, quay về cặp KT, dù cách mép khung 4000 đến 4900. Việc ưu tiên line hơn cự ly chuẩn mới chỉ thấy ở một vị trí; chưa áp hàng loạt khi chưa hỏi.
- **Bám bill:** hỏi số lượng hoặc giá trị hạng mục trước khi bố trí. Ở CT5, chủ dự án cho đổi số lượng từng loại miễn giá trị gần bill, phải phủ đủ, không dồn cụm. Bài toán chọn loại và vị trí đã giải được bằng tối ưu nguyên (`scipy.optimize.milp`).
- **Khung tính toán báo chưa phủ:** khoanh tròn trên layer không in (`EBS-SMART-PARKING-REVIEW`) để chủ dự án xem bằng mắt; có vị trí chủ dự án xem và giữ nguyên. Xóa vòng khoanh sau khi duyệt.

## Tham khảo: mô phỏng camera theo mặt cắt (block `tham khao`)
Nguồn: block `tham khao` (layer `C-PRKG`, điểm chèn (0,0), khung bao khoảng x -214065..-148172, y -43440..2536 trong hầm 2) do chủ dự án cung cấp để hiểu hệ thống giám sát chỗ trống đậu xe và đọc biển số. Đây là tài liệu đối chiếu, không dùng làm tọa độ bố trí.

- Ba loại camera, ống kính 3.6 mm, ghi trên tiêu đề từng cột:
  - Phát hiện 2 chỗ trống (`cmr 2 dtt`): góc H 52.7°, V 30.27°, D 60.23°.
  - Phát hiện 3 chỗ trống (`cmr 3 dtt`): góc H 101.9°, V 54.1°, D 121°.
  - Phát hiện 6 chỗ trống (`cmr 6dtt`): góc H 83.7°, V 45.7°, D 99.1°.
- Hai hàng mô phỏng, lặp hai lần: hàng trên là mặt cắt đứng (camera treo trên trần phía đầu ô, tia nhìn xuống xe), hàng dưới là mặt bằng (cánh quạt phủ các ô).
  - Camera 2: camera ở phía đầu dãy ô, hai tia riêng cho hai ô liền kề trong dãy 3 xe xếp dọc.
  - Camera 3: một camera đặt đầu dãy, một cánh quạt rộng phủ cả 3 ô xếp dọc.
  - Camera 6: camera đặt giữa hai dãy xe đối đầu nhau (mỗi bên 3 ô), hai cánh quạt chéo nhau (hình chữ X) phủ cả 6 ô.
- Kích thước thể hiện: ô rộng 2400-2500, dài 5000 (xe dài khoảng 4300), nhiều kích thước 2900 trên mặt cắt đứng (cao lắp camera so với sàn).
- Chú giải thiết bị đi kèm: camera 6/3/2 chỗ trống, bảng LED trong nhà 2 layer (`LAYER 2-2`) và 3 layer (`LED 3 LAYER`), kiosk tìm xe thông minh (`KIOSK - LOCATION CAR`), bảng LED hiển thị chỗ trống ngoài trời, bộ cấp nguồn 220VAC sang 54VDC 120W PoE (`PS 220V 54V 120W`).
- Ứng dụng: camera nào phủ bao nhiêu ô được quyết định bởi góc H (ngang) và độ cao lắp; khi bố trí phải khớp số ô với loại camera (2/3/6), không gán cam 6 cho dãy ít hơn 6 ô.
