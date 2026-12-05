# Bàn giao dự án CAD cho AI khác

Đọc tệp này trước khi thao tác. Dự án đang xử lý bố trí các khung `01 SPACE`, `02 SPACE`, `03 SPACE` cho mặt bằng bãi xe tầng hầm trong AutoCAD 2022.

## Bản vẽ và kết nối

- Bản vẽ gốc: `D:\02. EBS - ENG\01.TENDER\425. CT05-DREAMCITY-MRH\261015 - CAD EBS\SMART CAR\DRC607-MEPG-CD-ELV4-CT5-301.1~301.24 CARPARKING LAYOUT - BASEMENT 1.dwg`.
- Chỉ sửa đúng bản vẽ đang mở sau khi xác nhận tên tệp, đơn vị và layer. Dùng công cụ MCP đọc trạng thái, layer, block, hình học và chụp vùng nhìn trước khi vẽ.
- Hướng dẫn kết nối của bộ cài được lưu tại `tham-khao/HUONG-DAN-MCP.html`. AutoCAD cần mở bản vẽ, Bridge xanh và MCP hoạt động. Kết nối thực tế phải kiểm tra lại ở phiên mới.

## Quy tắc bố trí đã được chủ dự án xác nhận

1. Khung đỏ ôm đúng cụm ô đỗ theo các mẫu ảnh trong `tham-khao/vi-du/`: một ô dùng `01 SPACE`, hai ô liền nhau dùng `02 SPACE`, ba ô liền nhau dùng `03 SPACE`.
2. Mỗi ô có một ký hiệu tròn xanh tại mép tiếp giáp lối xe; số ký hiệu phải bằng số space của khung. Giữ hướng khung, chiều sâu và mép lối xe phù hợp từng dãy, kể cả ô đỗ xoay góc.
3. Không đặt khung lên phòng, lối đi, cột hoặc vùng không phải ô đỗ. Ký hiệu xanh đơn lẻ tại góc phòng không được tính thành ô xe.
4. Ô xe lăn rộng: giữ khung `01 SPACE` chuẩn rộng 2,6 m, đặt giữa ô; không kéo rộng theo toàn bộ ô.
5. Hai ô dọc cạnh khu trả khách có chiều sâu ngắn: vẫn giữ khung chuẩn sâu 5 m theo quyết định của chủ dự án, dù khung có thể vượt ranh ô.
6. Dùng block, layer, màu, chữ, tỷ lệ và cách xoay sẵn trong bản vẽ làm mẫu. Đọc kích thước thực từ CAD, không suy từ pixel ảnh chụp.

## Trạng thái công việc được báo cáo trong phiên trước

- Đã báo cáo đặt thêm 411 block: 74 khung `01 SPACE`, 98 khung `02 SPACE`, 239 khung `03 SPACE`; tổng số khung trên layer E-SEC được báo cáo là 554.
- Đã báo cáo kiểm tra hình học: mỗi khung mới có số ký hiệu đỗ xe phù hợp; một ký hiệu xanh tại khoảng `(92589.1195, -15446.7266)` cạnh góc phòng được loại trừ.
- **Chưa có xác nhận bản vẽ đã được lưu.** Lệnh lưu đè DWG gốc bị cơ chế phê duyệt tự động từ chối. AI tiếp nhận phải kiểm tra trực tiếp bản vẽ đang mở và file trên đĩa; không được coi các con số trên là trạng thái đã lưu.
- Không dùng thao tác gián tiếp để vượt việc từ chối lưu đè. Nếu cần bảo toàn phần đang mở, xin chấp thuận cụ thể hoặc tạo bản sao mới khi được phép, rồi xác minh lại.

## Cách tiếp tục

1. Mở dự án này và đọc tài liệu cùng ảnh mẫu. Kiểm tra kết nối MCP và đúng tên DWG đang mở.
2. Đếm lại block `01/02/03 SPACE`, layer và đối chiếu số ký hiệu xanh trong CAD. So sánh với trạng thái báo cáo ở trên.
3. Rà các dãy còn thiếu, ưu tiên các cụm 1, 2, 3 ô; tránh trùng khung. Dùng hình học CAD để lấy tọa độ và hướng.
4. Chụp/ghi lại vùng đã sửa, số lượng trước và sau, các ngoại lệ. Báo rõ bản vẽ đã lưu hay chỉ còn trong phiên AutoCAD.

Các ảnh mẫu là ví dụ do chủ dự án gửi và đã xác nhận là cách bố trí đúng. Tài liệu này là bàn giao ngữ cảnh; phải kiểm chứng trên bản vẽ sống trước mọi thao tác mới.

## Giai đoạn mới: dạy bố trí camera (đang học)

Chủ dự án đang dạy bố trí camera giám sát cho các ô đỗ xe, từng ca một. Quy tắc nằm ở `skills/cad-camera-layout/SKILL.md`, ảnh mẫu ở `tham-khao/camera/`. Hiện có Ca 1 (6 ô đối xứng, mỗi bên 3 ô, camera ở tim lối xe), Ca 2 (camera 3 ô một mặt và hai mặt) và Ca 3 (camera 2 ô một mặt). Chưa vẽ camera nào trên DWG. Việc đang chờ: chủ dự án yêu cầu đặt thử 3 camera còn thiếu trong vùng thử 01; kế hoạch và ảnh ở `tham-khao/camera/vung-thu-01-ke-hoach.md`, chưa vẽ vì phiên đó không có công cụ CAD. Camera dựa trên các khung SPACE đã có, nên cần xác minh khung SPACE (và việc lưu DWG) trước. Quy tắc camera không áp dụng cho khung SPACE và ngược lại.
