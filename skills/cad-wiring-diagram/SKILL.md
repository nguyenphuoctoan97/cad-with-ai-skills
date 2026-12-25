---
name: cad-wiring-diagram
description: Vẽ sơ đồ đấu nối (connection diagram) trong tủ rack - đấu theo từng switch hệ thống (CAT6, nối tầng, quang, nguồn) giữa switch, ODF, PDU, patch panel nếu tủ có. Dùng sau khi có chi tiết tủ và số cổng mỗi tủ.
---

# Sơ đồ đấu nối trong tủ rack

Sơ đồ tủ bãi xe 2 switch đã được chủ dự án duyệt (2026-12-24). Phần cho hệ khác rút từ bản mẫu tham khảo, chưa duyệt. Chép đối tượng mẫu (dây, MLeader, thiết bị) rồi sửa, không tự đặt kiểu mới.

## Bản mẫu (chỉ lưu trên máy)

`00. LIBRARY/mau/MAU-DAU-NOI-TU-PL-2SW.dwg`: chèn vào vùng trống, rồi thay `PLxx` bằng tên tủ, `nn` và `nx` bằng số thiết bị và số sợi của tủ đó. Tủ 1 switch hoặc hơn 2 switch thì bớt hoặc thêm tầng theo cùng quy tắc.

Block thiết bị chuẩn (switch, ODF, PDU, NVR, UPS, âm thanh...): `00. LIBRARY/blocks/`, tra tên trong `00. LIBRARY/CATALOG.md` (chờ duyệt).

## Bố cục tủ bãi xe có patch panel (đã duyệt)

- Từ trên xuống: PP-01 → SW-01 → SW-02 → PP-02, rồi ODF (lệch phải), PDU (đáy). Hai switch nằm sát nhau để dây nối tầng không xuyên qua patch panel.
- Tín hiệu PP-01 vào từ trên, PP-02 vào từ dưới.
- Nhãn thiết bị nào mà đường chỉ bị dây quang cắt thì bỏ đường chỉ, đặt chữ (MText cao 12) ngay dưới thiết bị, bên trái dây quang.
- Nhãn switch: `SWITCH 24 PORT PoE (PARKING No.yy)` / `PLxx-SW-yy`.

## Đấu theo từng switch hệ thống

- Mỗi hệ thống (CCTV, ACS, VDP, DATA...) dùng switch riêng và có đường uplink riêng.
- Một hệ có nhiều switch: **No.01 nhận uplink quang**; No.02, No.03 nối tầng bằng CAT6 (03 → 02 → 01). Không kéo quang riêng cho từng switch cùng hệ.
- **Patch panel tuỳ dự án** (chủ dự án chốt): hỏi hoặc xem chi tiết tủ trước khi vẽ.
  - Có: thiết bị → patch panel (CAT6) → switch (patchcord CAT6).
  - Không (vd tủ tầng mẫu): thiết bị cắm thẳng vào nhóm cổng switch.
  - Mỗi switch vẫn có khung DASHED và một dây CAT6 đại diện.
- Dây nối tầng cắm vào nhóm cổng phía phải vùng RJ45.
- **Tủ bãi xe (PLxx): camera và LED là chung một hệ thống** (chủ dự án chốt): switch 01 kéo quang lên ODF, các switch còn lại nối tầng vào switch 01.
- Nguồn: mỗi switch một sợi riêng từ PDU. Tủ trung tâm có nhiều PDU thì đánh số PDU và ghi số đó ở từng thiết bị.

## Quy ước dây

| Loại | Màu (ACI) | Bề rộng | Ghi chú |
|---|---|---|---|
| Nguồn | đỏ (1) | 2 | dây vào PDU kết thúc bằng ký hiệu cắt `_Integral` |
| CAT6, nối tầng, patchcord đồng | xanh dương (5) | 1 | |
| Quang mạng | cyan (4) | 1 | SFP → ODF; trục ra khỏi khung có `_Integral` |
| HDMI, audio, quang thuê bao | magenta (6) | 1 | |
| Khung nhóm cổng | xanh dương (5), DASHED | 0 | |

Tỷ lệ 1:1: khung tủ tầng khoảng 1250 x 1230, thiết bị rộng 480. MLeader cao 12; TAG cao 10.

## Bố cục tủ tầng

- Switch xếp dọc, cùng hệ nằm liền nhau; ODF lệch phải dưới các switch; PDU ở đáy.
- Nguồn đi bên trái, quang bên phải, dữ liệu ở giữa; nhãn thiết bị cột phải.
- Dây vuông góc, lồng nhau để không cắt. Buộc phải cắt thì vẽ cầu vượt (đoạn cung).
- Tủ trung tâm có thể bố trí khác (ODF trên, quang trái, nguồn phải): theo mẫu tủ cùng loại.

## Nhãn
Hệ khác ngoài tủ bãi xe (trung tâm CCTV, tủ tầng, quang, tổng đài, âm thanh, UPS): xem `HE-THONG-KHAC.md`.

- Nhãn switch ghi hệ thống, số No., số cổng và model: `SWITCH x PORT (VDP No.02)`.
- Đầu tín hiệu ghi tham chiếu bảng tên (`REFER TAG NAME TABLE FOR CCTV`) hoặc dải tên thiết bị theo cách dự án đang dùng.
- Quang: một chú thích loại đầu nối cho nhóm patchcord.

## Trước khi vẽ

- Hỏi/chốt: dự án có đi qua patch panel không; các hệ thống trong tủ, switch nào chung hệ (để nối tầng).
- Lấy danh sách thiết bị theo tủ từ file đặt tên; cộng cổng mạng (LED ngoài trời tính N cổng, N = số hầm).
- Quang single mode hay multimode theo sơ đồ nguyên lý của dự án.
- Không ghi model, tiết diện cáp hay tên tủ nguồn nếu chủ dự án chưa cho.
- Kiểm vùng đặt khung đang trống; không sửa sơ đồ mẫu.

## Kiểm sau khi vẽ

Dây chạm đúng cổng; số uplink quang đúng bằng số hệ thống; switch cùng hệ đã nối tầng; số ổ PDU đủ; chấm chú thích nằm trên dây; chữ không bị dây cắt; tiêu đề không rớt dòng.

## Chi tiết tủ đi kèm sơ đồ

Mẫu `00. LIBRARY/mau/MAU-TU-RACK-PL-12U.dwg` (chủ dự án duyệt làm mẫu thư viện 2026-12-24). Mặt trước: PP-01 ở U12, SW-01 U10, SW-02 U8, PP-02 U6, ODF đáy. Mặt sau: PDU U1. Thứ tự trùng với sơ đồ đấu nối. Tủ từ 10U có bánh xe. Đổi cỡ vỏ tủ ngay trên mẫu bằng lệnh `DOIDOI` (nạp `00. LIBRARY/lisp/doidoi.lsp`; đã thử 9U và 20U trong file mẫu). Lisp chỉ đổi vỏ: thiết bị giữ nguyên chỗ (hạ cỡ thì dời thiết bị xuống) và dòng ghi cỡ tủ phải sửa tay.
