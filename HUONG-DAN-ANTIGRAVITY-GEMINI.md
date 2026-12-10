# Nối Antigravity (Gemini) vào AutoCAD và dùng bộ skill này

## 1. Các file nối với nhau thế nào
Antigravity → file cấu hình MCP → `mcp-ai-cad-revit.js` (chạy bằng Node.js) → add-in trong AutoCAD (cổng cục bộ 48885) → bản vẽ đang mở.

File nguồn MCP do bộ cài add-in đặt tại:
```
%LOCALAPPDATA%\McpAiCadRevit\mcp\mcp-ai-cad-revit.js
```
Chưa có file này: cài add-in theo [HUONG-DAN-CAI-ADDIN.md](HUONG-DAN-CAI-ADDIN.md).

## 2. Khai báo MCP cho Antigravity
Cách nhanh: trên tab **Kho Revit - MCP AI** trong AutoCAD, bấm nút Gemini (cài Antigravity CLI `agy`).

Cách tay: mở file cấu hình, thêm mục dưới vào `mcpServers` (giữ nguyên các mục đang có, sao lưu trước).
- `%USERPROFILE%\.gemini\config\mcp_config.json`
- `%USERPROFILE%\.gemini\antigravity\mcp_config.json`

```json
{
  "mcpServers": {
    "mcp-ai-cad-revit": {
      "command": "C:\\Program Files\\nodejs\\node.exe",
      "args": ["C:\\Users\\<TEN_MAY>\\AppData\\Local\\McpAiCadRevit\\mcp\\mcp-ai-cad-revit.js"]
    }
  }
}
```
Thay `<TEN_MAY>` bằng tên thư mục người dùng Windows. Trong JSON phải viết `\\`. Lưu xong, khởi động lại Antigravity (hoặc bấm Refresh trong danh sách MCP).

## 3. Lấy skill về
```powershell
git clone https://github.com/nguyenphuoctoan97/cad-with-ai-skills.git
```
Mở thư mục vừa tải làm workspace trong Antigravity. Cập nhật sau này:
```powershell
git pull
```

## 4. Kiểm tra nối
1. Mở AutoCAD, mở bản vẽ, nút **Bridge** xanh.
2. Gõ cho Gemini: `Gọi cad_status và cho biết tên bản vẽ đang mở.`
3. Đúng tên file là đã nối.

## 5. Câu lệnh mở đầu cho mỗi bản vẽ bãi xe
```
Đọc AGENTS.md và skills/TEN-BLOCK-EBS.md. Gọi cad_status. Làm lần lượt theo skill:
parking -> camera -> LED -> kiosk -> đặt tên thiết bị -> sơ đồ nguyên lý.
Mỗi bước đọc SKILL.md tương ứng, báo tôi duyệt rồi mới sang bước sau. Không tự lưu file.
```

## Lỗi thường gặp
- Không thấy công cụ `cad_*`: sai đường dẫn trong JSON, thiếu Node.js, hoặc chưa khởi động lại Antigravity.
- `cad_status` báo lỗi kết nối: Bridge chưa bật, hoặc mở hai AutoCAD (cái mở trước giữ cổng).
- Plugin không lưu file: tự bấm Ctrl+S.
