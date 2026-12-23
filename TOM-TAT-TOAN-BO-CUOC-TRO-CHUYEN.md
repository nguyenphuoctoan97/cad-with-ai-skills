# Tóm tắt toàn bộ cuộc trò chuyện CAD

> Tệp lịch sử. Một số quyết định đã thay đổi (vd ô xe lăn nay dùng `01 SPACE KT`); quy tắc đang hiệu lực nằm trong `skills/`.

Tài liệu này bàn giao **ngữ cảnh của cuộc trò chuyện**, không thay thế việc đọc bản vẽ DWG. AI tiếp nhận đọc tệp này, `BAN-GIAO-AI-CAD.md`, ảnh mẫu và hướng dẫn MCP trước khi vẽ.

## 1. Mục tiêu và cách làm việc của chủ dự án

Chủ dự án muốn dùng AI qua MCP để đọc AutoCAD 2022, học quy ước từ các bản vẽ và ảnh mẫu đã làm đúng, rồi trực tiếp triển khai bố trí thiết bị/khung trên DWG đang mở. Mỗi dự án, mỗi bản vẽ cần có ngữ cảnh riêng để AI khác tiếp tục được. Chủ dự án thường zoom đến vùng cần làm, gửi ảnh ví dụ và kiểm tra kết quả thử trước khi cho triển khai toàn bản vẽ. Cần báo rõ đã làm gì, số lượng, vùng còn lại và trạng thái lưu file.

"Học" ở đây nghĩa là rút ra quy tắc làm việc và ghi lại trong dự án; AI không tự huấn luyện lại model hay nhớ vĩnh viễn ngoài tài liệu được lưu.

## 2. Diễn tiến chính

1. Chủ dự án hỏi cách nối Codex với AutoCAD 2022 bằng MCP. Ảnh PowerShell cho thấy lệnh cài đặt chạy từ `C:\WINDOWS\system32` với `-File .\install.ps1` báo **không tìm thấy install.ps1**. Ảnh lỗi đó không chứng minh kết nối thành công. Sau này có thể dùng được các công cụ DWG MCP trong phiên, nhưng phiên mới vẫn phải kiểm tra kết nối.
2. Chủ dự án hỏi AI có thấy bản vẽ đang mở không, có thể dạy AI vẽ theo từng dự án không, và model nào phù hợp. Chủ dự án đưa tài liệu `HUONG-DAN.html` của add-in MCP để đọc cách kết nối và bộ skill có sẵn.
3. Ba ảnh đầu là ví dụ bố trí camera giám sát tầng hầm: biểu tượng camera và mã màu nổi bật; đường xanh biểu thị vùng quan sát hướng về cụm vị trí đỗ; ranh vùng được tô vàng và ghi `1 VỊ TRÍ`, `2 VỊ TRÍ`, `3 VỊ TRÍ`. Đây là ví dụ tham khảo riêng về **camera**, không được nhầm với quy tắc khung `SPACE` ở bản vẽ đỗ xe hiện tại.
4. Chủ dự án chọn bản vẽ DRC607 tầng hầm, yêu cầu bố trí thử các khung `1/2/3 SPACE`, sau đó gửi bốn ảnh chỉ cách đúng. Các ảnh xác nhận khung đỏ theo cụm ô, chữ trắng `01/02/03 SPACE` và một ký hiệu tròn xanh cho mỗi ô ở phía tiếp giáp làn xe.
5. Sau khi thử và được chấp thuận, chủ dự án yêu cầu rà và triển khai toàn bộ bản vẽ. Chủ dự án xác nhận hai ngoại lệ: ô xe lăn vẫn dùng khung `01 SPACE` rộng chuẩn 2,6 m đặt giữa ô; hai ô dọc ở khu trả khách vẫn dùng khung chuẩn sâu 5 m.
6. Phiên trước báo cáo đã thêm 411 block và đã kiểm tra hình học. Việc **lưu đè DWG gốc bị hệ thống phê duyệt tự động từ chối**. Chưa được xác nhận dữ liệu sửa đã nằm trên file DWG ở đĩa. Sau đó chủ dự án yêu cầu tạo dự án tại `E:\13. CAD WITH AI` và tóm tắt để AI khác tiếp tục.

## 3. Cách AI học mẫu và triển khai

- Xem ảnh để hiểu ý đồ, hướng khung, vị trí chữ và ký hiệu; dùng bản vẽ CAD để lấy tọa độ, kích thước, layer, block và góc xoay thật.
- Tìm các block chuẩn có sẵn trong DWG; sao chép/đặt theo đúng kiểu hiện hữu. Đếm ký hiệu đỗ xe trong từng cụm để quyết định `01`, `02` hay `03 SPACE`.
- Theo chiều của từng dãy: đường lối xe ở bên nào thì đặt các ký hiệu xanh về phía đó; với dãy xoay góc phải xoay cả khung và nội dung tương ứng.
- Làm thử vùng nhỏ, kiểm tra cùng chủ dự án, rồi áp dụng toàn bản vẽ; tránh chồng block hoặc bao cả phòng/cột/lối đi.
- Rà lại bằng hình học: số khung, số space, ký hiệu đỗ xe mỗi khung, vùng bỏ sót và ngoại lệ. Chụp vùng tiêu biểu để người dùng kiểm tra.
- Tách ba trạng thái khi báo cáo: **đã thao tác trong AutoCAD**, **đã kiểm tra**, **đã lưu thành DWG**. Chỉ khẳng định trạng thái đã lưu khi đã xác minh file.

## 4. MCP và các skill đã nhắc đến

Tệp `tham-khao/HUONG-DAN-MCP.html` là hướng dẫn của bộ cài `McpAiCadRevit`, có quy trình bật Bridge và kết nối Claude Desktop, Codex/Claude Code, Gemini qua agy và các ứng dụng web qua Remote. Tài liệu nói bộ cài có 180 skill (96 Revit, 84 AutoCAD), công cụ `skills_search`/`skill_get`. Đây là **khả năng của bộ cài theo tài liệu**, không phải xác nhận mọi skill đang hoạt động trong phiên này. AI khác phải kiểm tra danh sách công cụ MCP thực tế và tra skill phù hợp trước khi làm. Skill riêng cho dự án này nằm ở `skills/cad-parking-layout/SKILL.md`.

## 5. Các model AI đã trao đổi

Ảnh menu model của chủ dự án có: `GPT-6.2 Sol`, `GPT-6.2 Astra`, `GPT-6.1 Terra`, `GPT-6.1 Sol`, `GPT-6 Astra`, `GPT-6 Sol`, `GPT-6 Luna`, `GPT-5.6 Luna`; lúc chụp đang chọn `GPT-6.2 Astra`. Chủ dự án hỏi các model khác có làm được không, `Sol` có tiết kiệm hơn không và `GPT-6 Sol` mức suy luận `low` có phù hợp không. Quy tắc bàn giao: tác vụ đọc tài liệu, tổng hợp và bố trí lặp lại có thể thử `Sol`/`low`; vùng hình học khó, xung đột hoặc kiểm tra toàn cục cần model mạnh hơn hoặc mức suy luận cao hơn. **Giá/token thực tế và khả năng MCP phụ thuộc cấu hình tài khoản, ứng dụng, model và thời điểm; chưa được xác minh trong cuộc trò chuyện này.** Không chọn model chỉ dựa trên tên; kiểm tra model đang dùng có quyền gọi đúng công cụ CAD.

## 6. Tệp trong dự án và giới hạn bàn giao

- `BAN-GIAO-AI-CAD.md`: quy tắc kỹ thuật, DWG gốc, số lượng báo cáo, việc cần làm.
- `skills/cad-parking-layout/SKILL.md`: quy trình tái sử dụng cho AI.
- `tham-khao/vi-du/`: bốn ảnh mẫu khung SPACE và ba ảnh mẫu camera.
- `tham-khao/HUONG-DAN-MCP.html`: hướng dẫn của bộ cài MCP.
- Chưa có bản sao DWG đã lưu trong dự án này. Không kết luận công việc hoàn tất trên file đĩa cho đến khi kiểm tra lại.

## 7. Cập nhật 2026-12-04: MCP và dạy camera

- Phiên Claude Code trước đó không có công cụ `cad_*` vì bộ cài không tự nối được (máy không có lệnh `claude` trong PATH). Đã khai báo server `mcp-ai-cad-revit` ở hai nơi: `.mcp.json` trong thư mục dự án và cấp người dùng trong `~/.claude.json` (có bản sao lưu `~/.claude.json.bak-truoc-mcp-cad`). Chạy thử server riêng thấy khởi động được, có 159 công cụ (62 `cad_*`, có `cad_status`). Cần mở phiên mới để nạp công cụ. Bản vẽ AutoCAD lúc đó đang mở là Basement 2, không phải DRC607 Basement 1. Chưa kiểm tra nội dung CAD.
- File DWG Basement 1 trên đĩa có thời gian sửa 16:42:58 ngày 2026-12-04 (kèm `.bak` 16:42:47); chưa xác minh có 411 block trong đó hay không.
- Chủ dự án bắt đầu dạy bố trí camera, từng ca. Ca 1 đã ghi trong `skills/cad-camera-layout/SKILL.md`, ảnh ở `tham-khao/camera/`. Chưa vẽ camera nào trên DWG.
