---
name: cad-schematic-layout
description: Vẽ sơ đồ nguyên lý từng tủ rack bãi xe (PARKING LOT nn) bằng cách sao chép tủ mẫu, đổi số CAT6, số switch và tên thiết bị, xếp cột đều trong khung; làm sau khi đã đặt tên thiết bị; cũng dùng khi rà soát SĐNL, lập danh sách tủ rack, bóc khối lượng car parking
---

# Sơ đồ nguyên lý tủ rack bãi xe

Làm sau `cad-device-naming`. Mỗi tủ một cụm sơ đồ, xếp thành một cột đều trong khung của chủ dự án.

## 1. Đọc tủ mẫu trước khi vẽ
- Chủ dự án vẽ mẫu tủ đầu tiên và chọn nó: đọc bằng cad_get_selection, rồi quét thêm vùng quanh đó (bảng chú thích bên cạnh KHÔNG thuộc cụm tủ).
- Thành phần một cụm: khung tủ, `PARKING LOT nn`, switch, ODF, nhãn số switch (`1x`/`2x`), nhãn `nnX CAT6 UTP`, `3C x 2.5mm2`, nhóm camera (ITC đầu, `xN`, ITC cuối), nhóm LED (LED đầu, `xN`, LED cuối), kiosk, LED ngoài trời.
- Chủ dự án thường chỉnh tay vài tủ sau khi xem. Tủ đã chỉnh là mẫu mới: một mẫu cho tủ không kiosk, một mẫu cho tủ có kiosk, một mẫu cho tủ có LED ngoài trời. Trước khi nhân tiếp phải đọc lại mẫu, không dùng bản copy cũ.

## 2. Quy tắc số liệu (chủ dự án)
- `nnX CAT6 UTP` = tổng sợi cáp của tủ: camera + LED + kiosk + N x LED ngoài trời, với **N = số hầm** (mỗi hầm một sợi CAT6, một cổng mạng; LED lấy nguồn 100-240 VAC từ tủ rack gần nhất, không qua PoE; sơ đồ phải có dây nguồn từ tủ tới nhóm LED). Ví dụ dự án 2 hầm: 16 + 3 + 1 + 2 = 22; dự án 3 hầm: 16 + 3 + 1 + 3 = 23.
- Switch 24 cổng: CAT6 lớn hơn 24 thì `2x`, từ 24 trở xuống thì `1x`. Không được giữ nguyên `2x` của tủ mẫu. Quá 48 sợi thì hỏi chủ dự án.
- Số đếm lấy từ nhãn tên thiết bị `PLxx-...` đang có trong bản vẽ, đếm lại nếu thiết bị đã đổi.
- Nhóm camera và LED chỉ ghi số đầu, `xN`, số cuối. LED từ 10 trở lên viết hai chữ số bình thường.
- Tủ 2 kiosk: một biểu tượng, hai dòng chữ KIOSK-01 và KIOSK-02.
- Tủ không có LED và kiosk: bỏ nhóm LED, nhánh dây và dây nguồn, cắt đường cáp tại camera cuối (chủ dự án đã xác nhận đúng ở PL21 DRC607).
- LED ngoài trời dùng khối bảng `P` (block `PGS - Tuongcom`; mẫu 2 hầm có B1, B2, số hầm khác thì sửa theo) và đúng một nhãn `PLxx-LEDOUT-01`. Không thêm nhãn LEDOUT chồng lên chữ kiosk.

## 3. Bố trí
- Một cột, cùng X, bước Y đều bằng khoảng cách hai tủ mẫu chủ dự án đã xếp (DRC607: 2734 mm; dự án khác phải đo lại).
- Nhiều hầm: mỗi hầm một khung đặt cạnh nhau, tủ đầu ngang hàng nhau.
- Kiểm tra khối rộng nhất (LED ngoài trời) có thò ra ngoài khung không.

## 4. Kỹ thuật
- Sao chép bằng `vla-copy` + `vla-move` theo danh sách handle của tủ mẫu, rồi đổi chữ theo mẫu `wcmatch` (không theo handle).
- Lọc đối tượng đã xóa trước khi copy: `handent` vẫn trả về đối tượng đã erase, `vla-copy` lỗi `unknown name: Copy` và bỏ dở giữa chừng. Thử `vla-get-layer` trong `vl-catch-all-apply`.
- Không xóa theo dải handle rộng: dễ xóa nhầm đối tượng người dùng vừa thêm. Ghi lại handle mới tạo của từng tủ để sửa sau.
- `ssget "C"` có thể bỏ sót đối tượng; quét bằng `ssget "X"` rồi lọc theo khung bao.
- Sau khi chạy: đếm lại `PARKING LOT` (mỗi tủ đúng một), đọc lại nhãn CAT6 và số switch, so vị trí ngang của nhãn ITC đầu giữa các tủ. Nói rõ nếu chưa xem hình và nhờ chủ dự án xem.
- Nhắc Ctrl+S.

## 5. Phần chủ dự án vẽ thêm (tủ trung tâm, nhánh 2 sợi)
- Nhánh tới LED ngoài trời và tới tủ có 2 kiosk ghi thêm `n X CAT6 UTP` (LED ngoài trời: n = số hầm; tủ 2 kiosk: n = 2).
- Phòng CCTV: mỗi tủ rack một sợi quang single 4FO (nhãn `nnX CÁP QUANG SINGLE 4FO` = tổng số tủ), ODF 24FO đủ 4 lõi mỗi tủ, switch SFP trung tâm, patch panel, UPS, dây nguồn.

## 6. Danh sách rà soát sơ đồ
- Mỗi tủ đúng một `PARKING LOT`, một nhãn CAT6 chính và một nhãn `1x`/`2x` đúng quy tắc.
- Nhãn thiết bị đầu và cuối, kiosk, LEDOUT đúng tủ; không lẫn nhãn tủ khác; chữ không chồng.
- Đối chiếu ba nguồn trên mặt bằng từng hầm: số nhãn tên, số khối thiết bị (camera, LED, mũi tên, kiosk), số trong sơ đồ. Không được trùng tên.
- Số sợi quang bằng số tủ; số lõi ODF và số cổng SFP đủ (hỏi chủ dự án mỗi tủ mấy đường uplink).
- Tủ ít LED (2 cái) không cần chữ `xN` giữa hai khối; tủ đầy 24 cổng thì báo là không còn dự phòng.

## 7. Bài học khi chép sơ đồ mẫu sang dự án khác
- Mỗi tủ trong mẫu nằm PHÍA TRÊN nhãn `PARKING LOT`. Gán đối tượng vào tủ theo tâm khung bao, dải Y `[L - 700, L + 2034)` với L là đáy nhãn, bước tủ 2734 (đo lại ở mẫu khác). Cắt dải đối xứng quanh nhãn sẽ mất biểu tượng.
- Sơ đồ đủ gồm: các cụm tủ, phòng trung tâm, trục đứng cáp quang và dây nguồn của TỪNG cột, đoạn ngang nối trên cùng. Trục của cột thứ hai chạy từ đoạn ngang xuống tủ cuối.
- LED ngoài trời đấu từ phía PHẢI tủ (khối biểu tượng, nhãn `N X CAT6 UTP` (N = số hầm), nhãn `PLxx-LEDOUT-01`, hai nhánh dây).
- Trước khi vẽ lại phải xóa sạch lô cũ (theo handle đã ghi), không vẽ chồng.
- Phải xuất ảnh vùng sơ đồ (PNGOUT) và nhìn trước khi báo xong. Đếm chữ đúng chưa đủ.
- Số phòng trung tâm (ODF, switch SFP, UPS) chép từ mẫu: liệt kê cho chủ dự án duyệt.

## 8. Rà soát SĐNL CCTV / VDP-ACS theo tủ rack (bài học B5-CT02)
- File SĐNL có thể có HAI sơ đồ trong Model: khung trên là bản bên khác gửi (giữ nguyên), khung dưới là bản EBS vẽ lại theo thực tế (chỉ sửa khung này). Hỏi hoặc xác nhận trước khi sửa. Khác nhau giữa hai khung là chủ ý, không phải lỗi. Lọc theo vùng tọa độ, không quét sửa cả file.
- Đối chiếu ba nguồn cho từng tủ: sơ đồ nguyên lý, bản chi tiết tủ rack, sheet RACK trong BOQ. So số switch 24/48, patch panel, ODF.
- Kiểm tra nhãn `x nn` khớp dải tên thiết bị (đầu đến cuối).
- Cỡ tủ (U, D600) chỉ ghi ở bản chi tiết; khi được yêu cầu xóa cỡ tủ ở sơ đồ thì chỉ xóa trong khung được phép sửa. Một tủ dùng chung nhiều hệ nên không thêm dòng quy cách vào sơ đồ; tủ mẫu cũ còn dòng `LOCAL RACK 6U-D600` thì hỏi trước khi chép.
- Người dùng tự sửa file BOQ: báo chỗ lệch, không tự ghi vào BOQ gốc.

## 9. Danh sách tủ rack gửi đơn vị cấp tủ
- Cột: tên tủ, vị trí, cỡ tủ (U), loại ODF, số PDU.
- Tên và cỡ tủ lấy theo tiêu đề `CHI TIẾT TỦ RACK ...` và block tủ; không tự đặt tên tủ trung tâm.
- Đọc lại bản vẽ ngay trước khi lập (người dùng có thể vừa vẽ thêm). PDU đếm theo ghi chú `PDU n PORT`, tủ trung tâm có thể có 2 PDU.
- Gán chữ vào tủ theo cột X và đáy tủ; chữ ODF/PDU có thể nằm ngoài khung bao của block.
- File Excel đang mở thì không ghi đè được: lưu tên mới và nói rõ.

## 10. Bóc khối lượng car parking và sụt áp
- Đếm camera theo nhãn `...-Zn-mm` (dải `01...03` tính 3); loại 3/6 vị trí theo block đứng trên nhãn (`sensor - tuong` = 3, `2 car` = 6), bảng chỉ dẫn là block riêng. Kiểm tra lại tên block ở mỗi dự án.
- Excel: chia theo tủ và zone, công thức sống (SUBTOTAL, công suất x 1.3, sụt áp tính từ ô chiều dài cáp). Chiều dài cáp chưa có thì để ô trống, không tự đoán.
- W/cái lấy tạm theo dự án mẫu phải ghi rõ là tạm, thay theo datasheet.

## 11. Đổi cỡ tủ rack
- Đổi cỡ vỏ tủ bằng lệnh **`DOIDOI`** (`00. LIBRARY/lisp/doidoi.lsp`, dùng chung cho mọi vật tư): bấm vào block `EBS-RACK-xxU` (block cũ `RACK xxU`, `TU-RACK-xxU` cũng được), nhập số U (6..47). **Từ 10U có bánh xe**, 9U trở xuống không có (chủ dự án chốt). `RACK xxU` được đổi sang vỏ `EBS-RACK-xxU`, cùng điểm chèn. `TU-RACK-xxU` cần sẵn `TU-RACK-12U` trong bản vẽ.
- Lỗi "Unable to load": kiểm tra tên file bản tải về (đuôi ` (1)`), đường dẫn và Trusted Locations.
