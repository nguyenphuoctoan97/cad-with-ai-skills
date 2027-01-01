# Đọc trước mọi việc
Đọc `skills/QUY-TAC-CHUNG.md`: các quy tắc chủ dự án đã chốt, áp dụng cho cả bản vẽ lẫn block thư viện.
Đọc tiếp `skills/SO-KINH-NGHIEM.md`: các lỗi đã mắc và cách tránh. Nộp bài phải kèm phần tự kiểm ở mục 6 của file đó.

# Quy trình bắt đầu trên bản vẽ bãi xe

Khi bắt đầu làm việc trên **mỗi bản vẽ bãi xe** trong dự án này:

1. Đọc `skills/cad-parking-layout/SKILL.md` **đầu tiên**. Đây là skill nền tảng để nhận diện và bố trí các khung `01 SPACE`, `02 SPACE`, `03 SPACE`.
2. Đọc `BAN-GIAO-AI-CAD.md` để biết bản vẽ, các quyết định của chủ dự án và trạng thái lưu; kiểm tra lại DWG đang mở qua MCP. Đọc `TOM-TAT-TOAN-BO-CUOC-TRO-CHUYEN.md` nếu cần bối cảnh.
3. Rà và hoàn thiện khung chỗ đỗ xe theo skill đầu tiên trước khi dùng `skills/cad-camera-layout/SKILL.md` để bố trí camera trên các cụm ô đó.
4. Với bản vẽ khác, giữ quy trình nhưng kiểm tra lại block, layer, kích thước, hướng và ngoại lệ của chính bản vẽ đó. Không sao chép tọa độ hoặc số lượng của DWG DRC607 sang bản vẽ khác.
5. Luôn phân biệt thao tác trong phiên AutoCAD với file DWG đã lưu. Kiểm tra trạng thái lưu trước khi báo hoàn tất.

6. Sau khi camera xong, đọc `skills/cad-led-layout/SKILL.md` để bố trí LED chỉ hướng tại các nút giao của line xanh.

7. Sau LED, đọc `skills/cad-kiosk-layout/SKILL.md` để đặt kiosk tìm xe cạnh các cụm thang máy.

8. Sau kiosk, đọc `skills/cad-device-naming/SKILL.md` để đặt tên thiết bị theo tủ rack (PLxx-ITC/LED/LEDOUT/KIOSK-yy), xếp nhãn không chồng và tổng hợp số cổng mạng mỗi tủ (PoE chỉ cấp nguồn cho camera, LED dùng 100-240 VAC).

9. Sau khi đặt tên thiết bị, đọc `skills/cad-schematic-layout/SKILL.md` để vẽ sơ đồ nguyên lý từng tủ rack (số CAT6, số switch, xếp cột đều trong khung).

10. Sau chi tiết tủ, đọc `skills/cad-wiring-diagram/SKILL.md` để vẽ sơ đồ đấu nối trong tủ, đi dây theo từng hệ thống.

11. Khi cần block thiết bị mới hoặc chi tiết lắp đặt (mặt bằng, mặt đứng, mặt cắt), đọc `skills/cad-device-block/SKILL.md`: dựng block từ catalogue hãng, vẽ đủ chân đấu nối. Dò mã đã có trong `skills/cad-device-block/BANG-THIET-BI.md` trước khi vẽ.

12. Khi cần bóc khối lượng (đếm block, đo dây, đếm text, kiểm chéo tên với thiết bị), đọc `skills/cad-boc-khoi-luong/SKILL.md`.

## Tên block
Đọc `skills/TEN-BLOCK-EBS.md`: bản vẽ mới dùng tên `EBS-`, bản cũ dùng tên gốc.

## An toàn khi chạy AutoLISP qua MCP
- `cad_run_command` chạy bất đồng bộ: cho script ghi file kết quả có dòng `END`, chờ thấy `END` mới đọc, rồi kiểm chứng lại bằng công cụ đọc.
- Người dùng có thể đổi tab bản vẽ bất cứ lúc nào: script sửa bản vẽ phải tự kiểm `(getvar "DWGNAME")`, và gọi `cad_status` trước khi chạy.
- Lệnh dịch/phóng tương đối chỉ chạy một lần; đo lại trước khi chạy lại.
