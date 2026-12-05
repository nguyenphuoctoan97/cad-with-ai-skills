# Vùng thử camera 01: kế hoạch chờ thực hiện

Ảnh vùng thử: `vung-thu-01.png` (chủ dự án gửi, yêu cầu "test bố trí các camera còn lại trong khung hình để tôi kiểm tra").

**Trạng thái:** chưa vẽ gì. Phiên Claude Code lúc nhận yêu cầu không có công cụ `cad_*` (MCP chưa nạp), nên kế hoạch dưới đây chỉ suy từ ảnh. Mọi vị trí phải xác minh bằng hình học CAD trước khi vẽ. Lúc đó AutoCAD đang mở đúng `DRC607-MEPG-CD-ELV4-CT5-301.1~301.24 CARPARKING LAYOUT - BASEMENT 1.dwg`, cổng Bridge 48885 đang mở.

## Hiện trạng trong ảnh (chủ dự án đã đặt tay)

- Camera hai mặt (xanh dương) ở nhịp cột ngoài cùng bên trái: dưới là `03 SPACE`, trên là `02 SPACE` cộng một ô không có khung (phía cầu thang). Tia vàng.
- Camera một mặt loại 3 ô (cyan, 3 chấm vàng) ở nhịp `03 SPACE` phía dưới bên phải. Tia vàng.
- Camera một mặt loại 2 ô (xanh chanh, 2 vòng) ở khung `02 SPACE` phía dưới ngoài cùng bên phải. Tia xanh lá.
- Hai đường đỏ mảnh thẳng đứng đi qua hai camera một mặt: có vẻ là đường dựng của lúc đặt tay, chưa chắc là quy tắc; hỏi chủ dự án trước khi xóa hay giữ.

## Dự kiến còn thiếu: 3 camera

Các nhịp được tính giữa hai cột liên tiếp. Tọa độ pixel chỉ để nhận diện, không dùng để vẽ.

1. Nhịp dưới có khung `03 SPACE` thứ hai từ trái (khoảng x 320 tới 558 trong ảnh), phía trên là khu cầu thang và sảnh, không có ô: một camera **một mặt loại 3 ô**, trên tim lối xe, căn giữa khung, hướng về phía khung.
2. Nhịp giữa ảnh có `03 SPACE` ở cả hai phía (khoảng x 577 tới 815): một camera **hai mặt loại 3 ô** như Ca 1, trên tim lối xe, căn giữa nhịp.
3. Nhịp kế bên (khoảng x 835 tới 1073), cũng `03 SPACE` cả hai phía: một camera **hai mặt loại 3 ô** như Ca 2 hai mặt, căn giữa nhịp.

Mỗi camera mới có hai tia quét từ mắt camera tới hai góc đầu cuối của mỗi dải 3 ô ở mép phía lối xe. Dùng cùng block, layer, màu và quy ước màu tia như camera chủ dự án đã đặt (3 ô: tia vàng; 2 ô: tia xanh lá).

## Việc cần làm khi có công cụ CAD

1. Mở phiên mới trong thư mục dự án, cho phép server `mcp-ai-cad-revit`, chạy `cad_status`, xác nhận đúng DWG và Bridge xanh. Nếu vẫn không có công cụ `cad_*`, dừng và báo; không gọi thẳng cổng Bridge.
2. Tra `skills_search` và `skill_get` cho skill AutoCAD phù hợp.
3. Đọc từ CAD: block và thuộc tính của ba camera hiện có, tia quét (layer, màu, kiểu đối tượng), tim lối xe, khung SPACE trong vùng. Kiểm tra ba nhịp dự kiến bằng hình học.
4. Đặt đúng 3 camera ở vùng này, không động vào khung SPACE hay camera hiện có. Chụp vùng cho chủ dự án duyệt.
5. Báo số camera đã thêm và handle. Plugin không có lệnh lưu: nhắc chủ dự án tự lưu khi đã duyệt. Cập nhật `skills/cad-camera-layout/SKILL.md` nếu chủ dự án xác nhận hoặc sửa quy tắc.
