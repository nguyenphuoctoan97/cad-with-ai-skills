---
name: cad-trinh-bay-ho-so
description: Cách trình bày hồ sơ shop drawing ELV (tủ rack, sơ đồ đấu nối) theo mẫu chủ dự án thích - khổ A1, khung tên, tỉ lệ, cỡ chữ, màu dây, ghi chú, bảng danh sách. Đọc khi lập hồ sơ bản vẽ cho dự án mới.
---

# Trình bày hồ sơ shop drawing ELV

Học từ một bộ hồ sơ tủ rack mà chủ dự án khen đẹp (2026-12-28). Số dưới đây đọc từ DWG, bảng nét in và PDF của bộ đó.
Dự án mới: giữ cách trình bày này; tên công ty, logo, mã hồ sơ, thiết bị lấy theo dự án mới.

## 1. Thứ tự bộ hồ sơ
1. Tờ trình duyệt (A4): dự án, gói thầu, số tờ trình, nơi nhận / đồng gửi, mô tả, chữ ký, ngày gửi và ngày cần trả lời.
2. Tờ phản hồi (A4): ô ký tư vấn, ô chọn duyệt / duyệt có ý kiến / không duyệt.
3. Bìa: hàng logo các bên, ảnh phối cảnh, "BẢN VẼ CHI TIẾT THI CÔNG ...", tên bản vẽ, dự án, gói thầu, địa chỉ. Tất cả song ngữ.
4. Mục lục: STT / số bản vẽ (`<mã hồ sơ>.NN`) / tên bản vẽ (Việt đậm, Anh nghiêng) / lần hiệu chỉnh.
5. Bản vẽ: mỗi tủ một tờ; tủ trung tâm, ODF, tủ PA, CCTV mỗi tủ một tờ riêng.
6. Bảng danh sách thiết bị / cổng switch (mục 8).
7. Bảng ODF: tên ODF / cổng / tag / đến tủ / tháp / tầng / căn hộ.

## 2. Tờ bản vẽ
- A1 ngang 841 x 594, nền trắng, in 1:1 từ layout. Mỗi tờ một layout, đặt tên layout theo tên tủ.
- Khung ngoài: lề trái khoảng 22 mm (đóng gáy), ba cạnh còn lại khoảng 10 mm.
- Khung tên đứng bên phải, rộng khoảng 90 mm, là một block dùng chung cho mọi tờ.
- Vùng vẽ có khung mảnh riêng; chia ô bằng một đường kẻ (mặt tủ và sơ đồ).
- Tên bản vẽ đặt giữa, dưới vùng vẽ, chữ 7 mm đậm: dòng Việt gạch chân, dòng Anh đậm nghiêng.

## 3. Khung tên, từ trên xuống
Mặt bằng định vị (key plan, viewport 1:25) → "Phát hành cho" (ô đánh dấu giai đoạn) → bảng lần sửa (ngày / sửa / mô tả) → tên dự án → chủ đầu tư + ô phê duyệt → các tư vấn (logo bên trái, tên đậm, địa chỉ chữ nhỏ) → nhà thầu chính + ký → nhà thầu MEP → kiểm tra / thể hiện (tên + chữ ký) → công trình → tên bản vẽ → ngày phát hành / số bản vẽ / hiệu chỉnh.
Nhãn mục viết "TIẾNG VIỆT / *ENGLISH*".

## 4. Tỉ lệ và chữ
Vẽ ở model kích thước thật (mm), viewport khoá, tỉ lệ 1:4 cho tủ rack (bảng ODF dày 1:5, tủ PA 1:6).

| Nội dung | Cao trên giấy | Cao trong model ở 1:4 |
|---|---|---|
| Nhãn thiết bị, nhãn dây | 3 mm | 12 |
| Nhãn liên kết, số dây `[n]` | 3,6 mm | 14,4 |
| Chữ phụ | 2 mm | 8 |
| Tên bản vẽ (đặt ở layout) | 7 mm | |

Font Arial (Unicode) toàn bộ. Không dùng font TCVN3 / VNI.

## 5. Màu và nét (file .ctb in giữ màu đối tượng)
| Màu ACI | Dùng cho | Nét in |
|---|---|---|
| 1 đỏ | dây nguồn, vòng số nguồn | 0,18 |
| 5 xanh dương | dây CAT6; nét đứt để khoanh nhóm cổng | 0,18 |
| 4 xanh ngọc | dây quang | 0,18 |
| 6 tím | ô chữ liên kết, số dây | 0,18 |
| 7 đen | thiết bị, chữ, khung | 0,40 |
| 8 | nét phụ, in 60% | 0,40 |
| 9 xám | vỏ tủ, ray, số U (chìm xuống nền) | 0,09 |

Thiết bị vẽ đen, vỏ tủ xám nhạt, dây mang màu: nhìn là thấy hệ nào.

## 6. Tờ tủ tầng
- Nửa trên: mặt sau + mặt trước tủ, có số U. Dưới mỗi hình ghi 3 dòng: `RACK CABINET 19" - 12U` / `W550 x H620 x D600mm` / `BACK VIEW` hoặc `FRONT VIEW`.
- Nhãn thiết bị 2 dòng: tên + số thứ tự (gạch chân), model ở dưới. Vd `SWITCH 24 PORT (ACS No.01)`.
- Nhãn gom về một cột thẳng hàng, mũi tên đặc 5 mm chỉ vào tai thiết bị.
- Nửa dưới: sơ đồ đấu nối, thiết bị xếp đúng thứ tự trong tủ, PDU ở đáy. Bảng chú thích ở góc trên trái.
- Tờ tủ lớn (42U): trái là sơ đồ, phải là mặt trước tủ, có cao độ `FFL`.

## 7. Cách đi dây và ghi dây
- Dây chỉ đi ngang / dọc; mỗi nguồn một đường riêng, không gộp; các đường song song cách đều.
- Ghi chú trên dây: leader đầu tròn rỗng nhỏ (`_SMALL`), chữ gạch chân, vd `1x CAT6 UTP`.
- Nhiều dây ra thiết bị ngoài: khoanh nhóm cổng bằng nét đứt, ghi `Nx CAT6 UTP` và `REFER TAG NAME TABLE`.
- Dây đi sang tờ khác: cắt bằng nét lượn, ghi `FROM ...` hoặc `GO TO ...` kèm quy cách cáp, chữ trong ô vuông tím (A, B, C...).
- Ba loại ký hiệu, có bảng chú thích trên mỗi tờ:
  - `[A]` ô vuông: cáp liên kết sang tờ khác.
  - Số trong vòng tròn đỏ: dây nguồn liên kết sang tờ khác.
  - `[1]`: số cáp chỉ dùng trong tờ này.
- Bảng chú thích 3 cột: STT/NO. | KÝ HIỆU/SYMBOL | DIỄN GIẢI/DESCRIPTION (Việt trên, Anh nghiêng dưới).

## 8. Bảng danh sách cổng (A4 đứng)
Cột: RACK PANEL | SWITCH NAME | PORT | TAG NAME | TO DEVICE / PANEL | DESCRIBE | CABLE.
Tiêu đề nền vàng; mỗi tủ một màu khối ở cột đầu (xanh lá, xanh dương xen kẽ); dòng cổng xen trắng / xám; ghi đủ mọi cổng, cổng trống để trắng.

## 9. Không lặp lại lỗi của bộ mẫu
- Điền số cổng thật, không để `SWITCH x PORT`.
- Model trên nhãn đúng với hình và cỡ U.
- Mỗi viewport chỉ đúng khung model của tủ đó.
- Dò cặp `FROM` / `GO TO` giữa các tờ để tủ nào cũng có nguồn.
- Soát chính tả nhãn trước khi phát hành.
