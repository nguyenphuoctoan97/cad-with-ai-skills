# Quy tắc chung (đọc trước mọi việc)

Gom các điều chủ dự án đã chốt. Skill từng phần chỉ ghi thêm chi tiết; chỗ nào khác nhau thì theo file này. Quy tắc mới chủ dự án nói ra thì ghi thêm vào đây ngay.

## 1. Bản vẽ và block
- Luôn tỉ lệ **1:1**, đơn vị **mm**, chèn block tỉ lệ `1`. Ngoại lệ duy nhất: ký hiệu camera trên mặt bằng dựng sẵn gấp 10.
- Block phải **tự vẽ lại**. Block hay bản vẽ của người khác chỉ để tham khảo.
- **Không vẽ logo hoặc chữ hãng Dahua** trên mặt máy. Mã gốc của máy vẫn ghi.
- Đường bao kín, có tim, chữ dùng kiểu `EBS-CHU` (Arial). Nội dung block để layer `0`.
- Thiết bị 19 inch phải có **tai rack** đúng số U, kể cả khi bản vẽ của hãng không vẽ tai. Tâm lỗ hai bên cách nhau 464, trong lỗ có dấu cộng để bắt điểm.
- Lỗ tai rack: lỗ bầu dục, đủ 4 góc trên dưới, giống nhau ở mọi thiết bị gắn rack.
- **Hình nguyên bộ `-CHI-TIET` phải có đủ mọi thứ của thiết bị** (chủ dự án chốt 2026-12-28): các mặt có kích thước, mặt cắt, bo mạch, lắp đặt và sơ đồ đấu dây. Thiết bị có cầu đấu hay cổng cắm đều phải có hình `-DAU-DAY`.
- Tủ rack trong catalogue: vẽ đúng số trong catalogue. Số hãng không ghi thì vẽ tượng trưng và ghi chú, không ghi kích thước.
- Tủ rack từ 10U trở lên có bánh xe, 9U trở xuống không có.
- Thiết bị có cầu đấu thì **vẽ từng chân và ghi tên chân** (cách làm: `cad-device-block`, mục 5).

## 2. Lệnh và ribbon
- **Đổi cỡ vật tư chỉ có một lệnh là `DOIDOI`**. Vật tư đổi cỡ mới thì thêm vào bảng của lệnh này, không tạo lệnh mới.
- **Công cụ làm lại từ lisp cũ phải có cả nút ribbon lẫn phím gõ** (chủ dự án chốt 2027-01-02): giữ đúng tên phím cũ, tự nạp khi mở CAD, không bắt người dùng load lisp. Phím mới thêm vào một bảng chung.
- Thử phím ở cả bản vẽ lúc khởi động **và bản vẽ mở thêm sau**: lisp trong Startup Suite có thể nạp sau và đè phím trùng tên. Cách tránh là đặt lại phím trong `S::STARTUP`.
- Chữ chọn trong lệnh **viết IN HOA hết**, chỉ hiện những hình có file thật.
- Nạp file block bằng `-INSERT "ten=duong dan"`. Dùng `vla-insertblock` thì đường dẫn phải là dấu `\`; dấu `/` báo "Key not found" và lệnh im lặng không ra hình. Lệnh nạp block phải thử trong AutoCAD thật, bản console không có COM nên không lộ lỗi này.
- Thêm hoặc bớt block thì chạy lại `tao-tim.py` (ô tìm kiếm) và script Excel theo dõi mã.
- Block vào thư viện phải có nút trên ribbon và ảnh xem trước. Mỗi danh sách tối đa 9 dòng, chữ ngắn, ribbon 5 hàng, mỗi cột đủ 5 nút, xếp theo hệ thống (dòng `HANG` trong `nut.txt`). Thêm nút xong phải mở CAD xem có khung nào bị ép mất chữ không.

## 3. Điện và mạng
- PoE chỉ cấp cho camera PoE. LED dùng nguồn 100-240 VAC lấy từ tủ rack gần nhất, vẫn tính cổng mạng.
- Camera không PoE nối tầng: 1 bộ nguồn 54 V cấp tối đa 4 camera.
- LED ngoài trời: số cổng mạng bằng số hầm hiển thị.
- Cỡ tủ rack (U, sâu) chỉ ghi ở bản chi tiết tủ, không ghi ở sơ đồ nguyên lý.

## 4. Trình tự duyệt
1. Dò danh sách mã và thư viện xem đã có chưa, rồi mới vẽ.
2. Dựng xong mở bản duyệt trên CAD cho chủ dự án xem. Nói rõ số nào hãng ghi, số nào suy từ ảnh, chỗ nào chưa chắc.
3. Chủ dự án nói **"duyệt"** thì mới lưu vào thư viện, ribbon, `DOIDOI`, bảng mã. "ok" cho một câu hỏi nhỏ không phải là duyệt cả bản.
4. Chủ dự án bảo thì mới đẩy lên GitHub.

Bản duyệt đang mở trên CAD của chủ dự án thì xuất ra tên mới (thêm `-B`, `-C`), không ghi đè.

## 5. An toàn
- Không tự lưu, không ghi đè bản vẽ của chủ dự án. Bản nháp của mình xem xong thì đóng.
- Sao lưu trước khi sửa thư viện. Sửa trên bản sao, kiểm xong mới chép đè.
- Thư mục dự án và file gốc của chủ dự án chỉ đọc.
- Hỏi khi chưa chắc, không vẽ theo phỏng đoán.

## 6. GitHub (kho công khai)
- Có mã gốc của hãng. **Không** có giá, mã đã đổi, tên khách hàng, tên dự án, đường dẫn máy.
- Trước khi đẩy: `git fetch`, đọc lại toàn bộ phần thay đổi. Thư viện DWG không đưa lên.

## 7. Báo cáo và chia việc
- Trả lời tiếng Việt, ngắn, từ dễ hiểu. Chỉ báo xong khi đã kiểm bằng số và bằng ảnh.
- **Phân cấp (chủ dự án chốt 2026-12-26):** chủ dự án là sếp, ra lệnh và duyệt. Claude là quản lý. Codex là nhân viên cấp 1. Antigravity là nhân viên cấp 2.
- Nhận lệnh xong, Claude **chia việc và giao trước**, rồi mới tự làm phần còn lại. Codex: viết mã, dựng hình, đo và kiểm bản vẽ. Antigravity: tra cứu, viết mô tả, danh mục, hướng dẫn, soát chữ. Claude: ra đề bài, trả lời câu hỏi, soát bài, sửa bản vẽ trên CAD, tổng hợp.
- Claude chịu trách nhiệm kết quả cuối và là người duy nhất báo cáo cho chủ dự án: ai làm phần gì, đạt hay phải sửa, còn gì chờ duyệt.
- **Tiết kiệm token (chủ dự án chốt 2026-12-28):** giao việc theo thứ tự ưu tiên Antigravity, rồi Codex, rồi mới tới Claude. Antigravity viết được script vẽ CAD, Claude chạy và soát lại.
- Chia việc cho các AI, không dồn vào một AI. Codex vẽ được từng nhóm trong thư mục riêng; Antigravity tra cứu và viết; Claude soát, sửa và đưa vào CAD. Một lúc chỉ một AI sửa bản vẽ.
- **Rảnh thì nhảy vào giúp (chủ dự án chốt 2026-12-27):** AI nào xong việc trong khi AI khác còn đang chạy thì nhận bớt phần chưa làm, hoặc làm trước khâu sau (danh mục, script gộp, soi bài). Cắt phạm vi rõ trước khi nhận để không làm trùng.
- AI nhận việc: làm đúng và đủ phần được giao, tự kiểm trước khi nộp. Chỗ nào chưa hiểu hoặc thiếu dữ liệu thì ghi câu hỏi dưới mục `HỎI CLAUDE` ở cuối bài, không đoán. Claude trả lời, soát bài và tổng hợp bản cuối.
- Người giao việc phải tự soát lại hình của AI khác bằng ảnh thật và bản vẽ hãng, không tin câu "KIEM OK".
- **Ghi kinh nghiệm (chủ dự án chốt 2026-12-29):** nhận việc thì ghi lại yêu cầu, lỗi nào bị chê hay soát ra thì ghi vào `SO-KINH-NGHIEM.md`. Mọi đề giao cho Codex và Antigravity phải kèm file đó.
