# CAD WITH AI — Bố trí ô đỗ xe và camera trong AutoCAD bằng AI


## Bản vẽ mới (chưa có gì)

Xem tóm tắt từng bước: [QUY-TRINH-BAN-VE-MOI.md](QUY-TRINH-BAN-VE-MOI.md).

## Thứ tự làm việc

Với mỗi bản vẽ bãi xe, đọc **[skill 01/02/03 SPACE](skills/cad-parking-layout/SKILL.md) đầu tiên** và làm/rà khung chỗ đỗ xe trước khi bố trí camera. Quy trình cho AI nằm trong [AGENTS.md](AGENTS.md).

Bộ skill và tài liệu để dạy AI (Claude Code + MCP `mcp-ai-cad-revit`) bố trí khung ô đỗ xe `01/02/03 SPACE` và camera 2/3/6 ô trong AutoCAD.

- **Bản vẽ mới (chưa có gì):** [QUY-TRINH-BAN-VE-MOI.md](QUY-TRINH-BAN-VE-MOI.md)
- **Cài add-in và nối AI:** xem [HUONG-DAN-CAI-ADDIN.md](HUONG-DAN-CAI-ADDIN.md)
- **Antigravity / Gemini:** [HUONG-DAN-ANTIGRAVITY-GEMINI.md](HUONG-DAN-ANTIGRAVITY-GEMINI.md)
- `skills/cad-led-layout`, `cad-kiosk-layout`, `cad-device-naming`, `cad-schematic-layout`: LED, kiosk, đặt tên, sơ đồ nguyên lý
- `skills/cad-wiring-diagram`: sơ đồ đấu nối trong tủ rack
- `skills/QUY-TAC-CHUNG.md`: quy tắc chung, đọc trước mọi việc
- `skills/cad-device-block`: dựng block thiết bị từ catalogue hãng, vẽ chân đấu nối; `BANG-THIET-BI.md` là bảng mã gốc và kích thước
- `skills/cad-boc-khoi-luong`: bóc khối lượng trên mặt bằng, đếm block, đo dây, đếm text và kiểm chéo tên với thiết bị
- `skills/TEN-BLOCK-EBS.md`: tên block chuẩn
- `skills/cad-parking-layout/SKILL.md`: quy tắc đặt khung ô đỗ xe
- `skills/cad-camera-layout/SKILL.md`: quy tắc camera đang hiệu lực (`BAI-HOC-CAMERA.md` là lịch sử)
- `tham-khao/`: ảnh mẫu, hướng dẫn MCP, tài liệu skill của add-in
- `BAN-GIAO-AI-CAD.md`, `TOM-TAT-TOAN-BO-CUOC-TRO-CHUYEN.md`: bàn giao ngữ cảnh dự án
- `.mcp.json.example`: mẫu cấu hình MCP cho Claude Code

Không có file DWG trong dự án này. Chỉ báo DWG đã lưu sau khi kiểm tra file; việc lưu đè bản gốc cần được phép và không được vượt quyết định từ chối lưu.


