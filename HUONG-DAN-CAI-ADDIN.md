# Hướng dẫn cài add-in "Kho Revit - MCP AI" cho AutoCAD và cho AI nối vào CAD

Add-in này mở một cổng cục bộ (AutoCAD 48885, chỉ nghe 127.0.0.1) để AI (Claude, Codex, Gemini qua agy...) điều khiển AutoCAD/Revit qua MCP. Bộ cài do Kho Revit cung cấp, không nằm trong repo này. Tải/mua tại trang chính thức: https://khorevit.com/product/addin-mcp-ai-cad-revit-2-0-ket-noi-qua-chat-tren-may-tinh/ (file cài dạng `MCP-Ai-Cad-Revit-Setup-2.1.0.exe`; chỉ chạy file tải từ trang này). Chi tiết đầy đủ xem `tham-khao/HUONG-DAN-MCP.html`.

## 1. Cài add-in vào AutoCAD
1. Đóng AutoCAD, chạy file cài `MCP Ai Cad - Revit` (bộ cài tự cài Node.js qua winget nếu thiếu; lỗi thì cài Node.js LTS từ nodejs.org).
2. Mở AutoCAD, mở một bản vẽ. Phải thấy tab **Kho Revit - MCP AI**.
3. Không thấy tab: gõ lệnh `AICHAT` để kiểm tra add-in đã nạp, đổi workspace một lần hoặc mở lại AutoCAD.
4. Nút **Bridge** trên tab phải **xanh** (lệnh `AIBRIDGE` bật/tắt). Chỉ mở một AutoCAD, vì cái mở đầu tiên giữ cổng.

## 2. Nối AI
- **Claude Desktop** (khuyên dùng): cài từ claude.ai/download rồi đăng nhập. Bộ cài đã nối sẵn; thấy công cụ `mcp-ai-cad-revit`. Cài Claude sau add-in: Start Menu → `MCP Ai Cad - Revit` → `Cấu hình lại AI`.
- **Claude Code**: bộ cài tự nối nếu có lệnh `claude`. Hoặc chép `.mcp.json.example` thành `.mcp.json` trong thư mục dự án và sửa `<TEN_MAY>`.
- **Gemini**: dùng Antigravity CLI (`agy`), bấm nút Gemini trên tab để cài. App Gemini thường không nối được.
- **ChatGPT, Grok, claude.ai web**: chạy Start Menu → `Kết nối ChatGPT - Grok (Remote)`, dán URL vào connector. URL đổi mỗi lần và ai có URL đều điều khiển được máy bạn, không chia sẻ.

## 3. Dùng skill của repo này
1. Mở dự án trong thư mục repo, mở AutoCAD với bản vẽ cần làm, kiểm tra Bridge xanh.
2. Bảo AI: "đọc `skills/cad-camera-layout/SKILL.md` và `skills/cad-parking-layout/SKILL.md` rồi làm theo" (hoặc chép hai thư mục đó vào `~/.claude/skills`).
3. AI chạy `cad_status` đầu tiên để xác nhận đúng bản vẽ.
4. Plugin không có lệnh lưu: **tự bấm Ctrl+S** khi duyệt xong.

## Lưu ý
- Thư mục `tham-khao/` có ảnh và tài liệu mẫu của dự án gốc.
- Số liệu luôn lấy từ hình học CAD, không đo trên ảnh chụp.
