---
name: cad-device-block
description: Quy trình dựng bộ block CAD thiết bị 1:1 (mm) từ catalogue và bản vẽ DIMENSIONS/INSTALLATION của hãng; tách nét PDF vector hoặc dò nét từ ảnh, đặt tên EBS-<loại>-<cỡ>-<mặt>, gom vỏ chung, dựng theo cỡ cho lệnh DOIDOI, kiểm hộp bao và phối hợp 3 AI
---

# Dựng block thiết bị từ catalogue hãng

Dựng bộ block 2D/3D đúng kích thước thật từ tài liệu hãng để dùng cho mặt bằng, chi tiết lắp đặt và thư viện đổi cỡ.

## 1. Tài liệu cần chuẩn bị
- Cần đủ 4 nguồn: bản vẽ **DIMENSIONS**, bản vẽ **INSTALLATION**, **datasheet** và ảnh sản phẩm.
- Ảnh sản phẩm thường dùng chung giữa nhiều biến thể (khác mặt ống kính, mặt sau, số dòng hiển thị). Luôn lấy **datasheet** và bản vẽ kích thước làm căn cứ chốt cấu hình; ảnh chỉ dùng đối chiếu hình dáng bề mặt.

### Tra mã Dahua
Có mã hàng Dahua thì tự tìm tài liệu, không chờ gửi file. Chỉ áp dụng cho hàng Dahua; hãng khác tìm ở web hãng đó.
- Tay: vào `https://www.dahuatech.com/global`, tìm mã ở ô tìm kiếm, bấm kết quả, vào mục Download.
- Tự động: `python cong-cu/tim-dahua.py <MÃ> --tai`, tài liệu tải về thư mục con tên mã. Công cụ tự bỏ `DHI-`/`DH-`, tự rút đuôi (web hay ghi `=S2` thay cho `-S2`) và báo mã nằm ở trang nào của PDF (cần `pymupdf`).
- Nhiều mã chỉ có trong trang chung của cả dòng: phải thấy đúng mã trong tài liệu rồi mới dùng số liệu.
- Mở từng file bản vẽ ra xem: tên file kích thước và kiểu lắp có khi bị hãng đặt lẫn nhau.
- Chia việc: Codex đọc bản vẽ kích thước, Antigravity đọc phần chữ, Claude đối chiếu với bản gốc rồi vẽ.

## 2. Tách nét từ PDF vector và bản vẽ ảnh
- **PDF vector**: tách trực tiếp đoạn thẳng, đường cong Bézier (chia đoạn nhỏ) và hình chữ nhật; chú ý trang xoay **90 độ** (nhân tọa độ với ma trận xoay trang `rotation_matrix` trước khi cắt vùng).
- Lọc nét theo khung hình chiếu, bỏ nét trùng, nối các đoạn liền đầu mút thành polyline khép kín/liền mạch và giản lược đỉnh thẳng hàng.
- **Nét tách từ PDF chỉ là số đo để dựng lại, không dùng thẳng làm block.** Nét tách ra hay đứt ở góc bo, chồng nhau và lệch trái phải. Vẽ lại vỏ bằng polyline kín, đối xứng qua tim, góc bo bằng cung; bỏ các nét đôi quá sát. Riêng hình phối cảnh 3D được giữ nét tách.
- **Tính tỉ lệ sang mm**: lấy một kích thước ghi trên hình để tính hệ số quy đổi `mm`, lật trục Y về hệ tọa độ CAD, rồi **kiểm chéo bằng kích thước thứ hai** (ưu tiên phương vuông góc) trước khi dựng.
- **Bản vẽ là ảnh**: dò đường nét biên ngoài và lỗ trong bằng xử lý ảnh, quy đổi về mm theo kích thước danh định và **ghi rõ sai số** (mm).

## 3. Quy tắc cố định
- Mọi block luôn ở tỉ lệ **`1:1`**, đơn vị **`mm`** (`$INSUNITS = 4`, `$MEASUREMENT = 1`), đúng kích thước thật của thiết bị.
- **Ngoại lệ duy nhất: ký hiệu camera trên mặt bằng** (`EBS-CAMERA-ITC-02/03/06`). Thân thật chỉ 120 x 136 nên in ra không thấy; thân được dựng sẵn **gấp 10** (1200 x 1360) ngay trong định nghĩa block, vẫn chèn tỉ lệ `1`. Nét chữ V vẫn dừng đúng vị trí ô đỗ thật. Không dùng ký hiệu này để đo kích thước máy; chi tiết lắp đặt dùng các block `EBS-CAMERA-CT-...` đúng 1:1.
- Thiết bị khác muốn phóng ký hiệu thì hỏi chủ dự án trước.
- **Mọi block camera có tim**: hai nét chấm gạch màu đỏ (màu 1) cắt nhau tại tâm thân, điểm chèn của mặt bằng trùng tim. Vẽ nét chấm gạch bằng đoạn thẳng thật để không phụ thuộc `LTSCALE`.
- **Không** chèn block con có tỉ lệ khác `1`; các phần tử lặp (ô số, mũi tên, lỗ bu-lông) dựng đúng kích thước thật rồi chèn tỉ lệ `1`.

## 4. Phân tách mặt, đặt tên và điểm chèn
- Mỗi mặt là một block riêng: mặt bằng (nhìn trên `TREN`/`MAT-BANG`, nhìn dưới `DUOI`), mặt đứng trước (`TRUOC`), sau (`SAU`), hông (`HONG`), phối cảnh (`3D`) và mặt cắt lắp đặt (`LAP-...`).
- Cách đặt tên: **`EBS-<loại>-<cỡ>-<mặt>`** (bỏ `<cỡ>` với các mặt dùng chung không thay đổi theo cỡ).
- **Điểm chèn thống nhất giữa các mặt** để ghép chi tiết không bị lệch: mặt đứng và mặt cắt lắp đặt đặt gốc tại **giữa cạnh đáy thân/đế** (`0, 0`); mặt bằng nhìn trên và nhìn dưới đặt gốc tại **tâm thân** (`0, 0`).

## 5. Vỏ dùng chung và dòng sản phẩm theo cỡ
- Phần dùng chung vỏ chỉ dựng **một bộ block chung** cho các mặt giống nhau (hông, trên, 3D, đế); chỉ tách riêng các mặt khác nhau (mặt trước có ống kính hay bịt kín, mặt dưới theo số hướng nhìn).
- Dòng sản phẩm thay đổi theo cỡ (**số chỗ, số hướng, số dòng**) thì dựng bằng **công thức** từ bảng thông số (kích thước vỏ, tâm tai treo, vị trí ô hiển thị, cửa bảo trì) và đưa vào lệnh đổi cỡ **`DOIDOI`** giữ nguyên điểm chèn.

### Tai rack của thiết bị 19 inch (chủ dự án chốt 2026-12-25)
- Mọi thiết bị gắn rack (patch panel, switch, ODF, PDU, UPS, đầu ghi, âm thanh, mâm) dùng chung một kiểu tai: lỗ hình bầu 11.8 x 5.2, bên trong có **dấu cộng 2 nét chạm mép lỗ**, đủ ở mọi góc.
- Tâm dấu cộng là điểm bắt khi đặt vào tủ, nên phải **trùng tâm lỗ thanh rack**: hai bên cách nhau 464, cách đáy U 7.3 và 36.7. Tai phải đối xứng gương với tai trái.
- Sửa kiểu tai thì sửa ở hàm dùng chung, rồi tạo lại toàn bộ block, file nguồn `DOIDOI` và bản mẫu; không sửa lẻ từng thiết bị.

## 6. Mặt cắt lắp đặt
- Tách bạch rõ phần hãng ghi và phần giả định trên cùng bản vẽ mặt cắt:
  - **Phần hãng ghi**: kích thước thân máy, tai treo, bích đế, tâm lỗ bu-lông, khoảng hở lắp đặt theo tài liệu INSTALLATION.
  - **Phần giả định**: máng cáp, chiều dài ty ren, bề dày trần, móng bê tông, ống luồn cáp.
- Mọi chi tiết giả định phải nói rõ là **theo thiết kế** (nên tách màu/nét riêng để dễ chỉnh theo từng công trình).

## 7. Kiểm tra trước khi chốt
- **Phóng to soát góc và mép**: mọi đường bao phải kín, không hở, không chồng nét; giao điểm tim phải trùng điểm chèn.
- **Thử trên bản vẽ sạch**: bản vẽ đã có block cùng tên sẽ giữ định nghĩa cũ, chèn lại không thấy bản mới.
- **Đo hộp bao (bounding box)** của từng block theo X, Y rồi so với datasheet; ghi nhận sai số nếu tách từ ảnh.
- Kiểm tỉ lệ mọi block và block con bằng **`1`**, đơn vị bản vẽ là **`mm`**.
- Xuất và **xem ảnh từng block** (kiểm đủ nét, đúng chiều mũi tên/chữ, không vỡ hatch, không dính nét thừa từ hình chiếu kế bên).
- **Chèn thử trong CAD**: kiểm khớp điểm chèn khi ghép mặt đứng – hông – mặt cắt, kiểm màu/nét, và thử chạy **`DOIDOI`** qua lại giữa các cỡ.

## 8. Chia việc 3 AI
- **Claude**: tách nét, dựng và sửa bản vẽ/block, cập nhật công thức vào lệnh `DOIDOI`.
- **Codex**: đo hộp bao, kiểm tỉ lệ/đơn vị, đối chiếu thông số và soát chỉ đọc (không chỉnh sửa bản vẽ).
- **Anty**: lập bảng thông số từ tài liệu hãng, tổng hợp sai số/giả định và viết tài liệu.

## 9. Lỗi thường gặp và cách tránh
- **Quên trang PDF xoay 90 độ**: cắt trượt khung hoặc hình quay sai chiều → luôn áp dụng ma trận xoay trang trước khi quy đổi tọa độ và cắt vùng.
- **Tin ảnh sản phẩm dùng chung**: dựng sai số ống kính hoặc mặt sau → luôn đối chiếu từng biến thể theo datasheet và bản vẽ DIMENSIONS.
- **Tính tỉ lệ từ một cạnh hoặc quên lật trục Y**: hình méo tỉ lệ hoặc ngược trên dưới → luôn kiểm chéo bằng kích thước thứ hai và đảo trục Y khi chuyển sang CAD.
- **Đưa thẳng nét PDF vào block**: nét không liền, nhìn xấu, không có tim → dựng lại bằng đường kín theo mục 2 và 3.
- **Phóng to ký hiệu ngoài ngoại lệ ở mục 3 hoặc chèn block con tỉ lệ khác `1`**: lệch kích thước khi ghép chi tiết → giữ cứng tỉ lệ `1:1`, đơn vị `mm` cho cả block cha và block con.
- **Lệch điểm chèn giữa các mặt**: ghép mặt cắt bị nhảy vị trí hoặc `DOIDOI` làm lệch thiết bị → chốt quy ước gốc tọa độ thống nhất ngay từ đầu.
- **Trộn phần giả định với thông số hãng**: dễ hiểu nhầm kích thước máng cáp, ty treo, móng là tiêu chuẩn hãng → tách nét và ghi chú rõ là *theo thiết kế*.
- **Số nhập vào lệnh đổi cỡ hiểu khác cách gọi của người dùng**: cần gập 2525 từng bị hiểu là tổng dài 2.5 m nên cắt sai nửa trong → số nhập theo đúng cách mã hãng đọc, câu nhắc ghi rõ đang hỏi phần nào.
- **Phần tô đặc bằng HATCH trên thiết bị phải cắt ngắn**: khó dời theo khi đổi chiều dài → dùng `SOLID` hoặc polyline để lệnh dời đỉnh được.
- **Chỉ đọc số liệu mà không xem ảnh và chèn thử**: bỏ sót nét hở, vỡ hatch hoặc mất chi tiết → bắt buộc xem ảnh từng block và chèn thử trên CAD trước khi bàn giao.

## 10. Bảng thiết bị bãi xe đã dựng
Chỉ ghi mã gốc của hãng. **Không** ghi giá, **không** ghi mã đã đổi. Đổi thiết bị thì mở lại datasheet, không suy từ bảng này.

### Camera tìm xe (vỏ chung, rộng 120 x sâu 136 x cao 105; ren M33 x 1.5, lắp đáy máng cáp; PoE/PoE+ hoặc 12 VDC)
| Mã gốc | Số chỗ | Ống kính | Ký hiệu mặt bằng | Mặt dưới 1:1 |
|---|---|---|---|---|
| `ITC214-PH5B-F3-POE` | 2 | 1 x 3.6 mm | `EBS-CAMERA-ITC-02` | `EBS-CAMERA-CT-DUOI-02` |
| `ITC414-PH5B-F2-POE` | 3 | 1 x 2.8 mm | `EBS-CAMERA-ITC-03` | `EBS-CAMERA-CT-DUOI-03` |
| `ITC414-PH5B-TF2-POE` | 6 | 2 ống kính, hai phía | `EBS-CAMERA-ITC-06` | `EBS-CAMERA-CT-DUOI-06` |

Mặt dùng chung: `EBS-CAMERA-CT-TRUOC`, `-SAU-KIN` (phía không có ống kính), `-HONG`, `-HONG-LOA`, `-TREN`, `-3D`, `-LAP-MANG`.

### Camera tìm xe bản nối tầng (không đuôi POE, vỏ và lắp đặt giống bản PoE)
| Mã gốc | Số chỗ | Công suất | Nối tầng theo datasheet | Theo hướng dẫn sử dụng V2.0.0 |
|---|---|---|---|---|
| `ITC214-PH5B-F3` | 2 | < 8.5 W | 6 máy | 8 máy một cảm biến |
| `ITC414-PH5B-F2` | 3 | < 8.5 W | 6 máy | 8 máy một cảm biến |
| `ITC414-PH5B-TF2` | 6 | < 12 W | 4 máy | 4 máy hai cảm biến |

- Nguồn vào 12-48 VDC, chuẩn 48 VDC; không nhận PoE. Chủ dự án chốt 2026-12-25: dùng bộ nguồn `FSP120-AWAN3` 54 VDC 120 W, đã chạy ổn định thực tế ở công trình. Đây là kinh nghiệm thực tế, cao hơn dải hãng ghi; hồ sơ trình duyệt có thể bị hỏi điểm này.
- Đuôi dây 4 nhánh: RJ45 `IN`, RJ45 `OUT`, cầu đấu nguồn 2 chân (1: 48V_IN, 2: GND_IN), cầu đấu đèn ngoài 4 chân (12V_OUT, GND_OUT, RS-485 A, RS-485 B).
- Đấu: camera đầu nhận mạng vào `IN` và nguồn DC vào cầu đấu 2 chân; `OUT` máy trước nối `IN` máy sau bằng một sợi cáp mạng, sợi này mang cả mạng lẫn nguồn. Hãng không ghi khoảng cách giữa hai máy.
- Hai tài liệu hãng ghi số máy nối tầng khác nhau; **chủ dự án chốt 2026-12-25: 1 bộ nguồn 54V 120 W cấp tối đa 4 camera**, mọi loại, nên mỗi chuỗi tối đa 4 máy. Bộ nguồn đặt trong hộp nhựa 200 x 200 gắn trần, gần camera đầu line (phải đặt chéo và dùng đầu cắm AC cong 90 độ, khe hở chỉ khoảng 6 mm); CAT6 nhảy 1-2, 2-3, 3-4. Mỗi line về tủ một sợi CAT6 và một cổng switch.

### LED chỉ hướng trong nhà (cao 251, tính cả tai treo 277.5; dày 65; treo ty M8; 100-240 VAC, RJ-45 truyền dữ liệu)
| Mã gốc | Số hướng | Rộng | Tâm tai treo từ tim | Block |
|---|---|---|---|---|
| `IPMPGI-1031` | 1 | 757 | ±251 | `EBS-LED-TRONG-1H-...` |
| `IPMPGI-1032` | 2 | 1245 | ±450 | `EBS-LED-TRONG-2H-...` |
| `IPMPGI-1033` | 3 | 1733 | ±671 | `EBS-LED-TRONG-3H-...` |

Mặt: `TRUOC`, `SAU`, `TREN`, `LAP-TRAN`; dùng chung `EBS-LED-TRONG-HONG`, `EBS-LED-TRONG-HONG-LAP-TRAN`.

### LED ngoài trời (thân rộng 700, dày 144.1; đế 840 x 260 x 6, 6 lỗ Ø24, bu lông M16 x 150; ô LED 320 x 160; 100-240 VAC, số cổng mạng = số dòng)
| Mã gốc | Số dòng | Cao | Block |
|---|---|---|---|
| `IPMPGI-211AA` | 1 | 2006 | `EBS-LED-NGOAI-1D-...` |
| `IPMPGI-221AB` | 2 | 2006 | `EBS-LED-NGOAI-2D-...` |
| `IPMPGI-231AB` | 3 | 2006 | `EBS-LED-NGOAI-3D-...` |
| `IPMPGI-241AB` | 4 | 2206 | `EBS-LED-NGOAI-4D-...` |
| `IPMPGI-251AB` | 5 | 2406 | `EBS-LED-NGOAI-5D-...` |
| `IPMPGI-261AB` | 6 | 2606 | `EBS-LED-NGOAI-6D-...` |

Mặt: `TRUOC`, `SAU`, `HONG`; dùng chung `EBS-LED-NGOAI-MAT-BANG`, `-DE`, `-LAP-MONG`. Bản vẽ hãng của `231AB` và `261AB` là ảnh nên vị trí chi tiết trên thân sai số khoảng ±3 mm; kích thước bao theo số hãng ghi.

### Kiosk tìm xe (AC 110-220V, 1 x RJ45 1000M, dùng trong nhà)
| Mã gốc | Cao x rộng x sâu | Màn hình | Block |
|---|---|---|---|
| `IPMPGS-221A` | 1280 x 540 x 400 | cảm ứng 21.5 inch, vùng hiển thị 476 x 268 | `EBS-KIOSK-CT-...` |

Mặt: `TRUOC`, `SAU`, `HONG`, `MAT-BANG` (gốc ở tâm đế), `DE`, `LAP-SAN`. Catalogue chỉ ghi số bao và cỡ màn; thân, đế 400 x 400 và độ nghiêng màn khoảng 33 độ suy từ ảnh, phải đo lại máy thật trước khi khoan sàn hoặc chờ ống. Hãng không có bản vẽ thì dùng cách này: lấy cỡ màn đã biết làm chuẩn để tính góc máy ảnh rồi suy ra phần còn lại, và ghi rõ là suy từ ảnh.

### Bộ nguồn 54V cho camera không PoE
| Mã gốc | Dài x rộng x cao | Điện | Block |
|---|---|---|---|
| `FSP120-AWAN3` | 151.3 x 75.6 x 25.4 | vào 90-264 VAC (ổ C14), ra 54 VDC 2.22 A, 120 W | `EBS-PSU-54V-120W-...` |

Mặt: `TREN`, `DUOI`, `HONG`, `DAU-AC`, `DAU-DC`. Dây ra dài 1500, giắc tròn 4 chân: chân 1-2 dương, 3-4 âm. Hãng ghi giắc DC có thể thay đổi, xác nhận khi đặt hàng. Tên `EBS-PSU-54V-120W` không có đuôi là ký hiệu sơ đồ. Cấp cho camera bản nối tầng, xem mục camera ở trên.

### Barrier (thân rộng 330 x sâu 305 x cao 1000, trục quay cao 840; tay 100 x 46)
| Mã thân | Loại cần | Mã tay | Chiều dài | Block |
|---|---|---|---|---|
| `IPMECD-2032` | thẳng | `IPMECD-0232-M15` đến `-M60` | 1.5 / 3 / 3.5 / 4 / 4.5 / 5 / 5.5 / 6 m | `EBS-BARRIER-THANG-<dm>-...` |
| `IPMECD-2031` | gập giữa | `IPMECD-0231-M1515` / `-M2020` / `-M2525` | mỗi nửa 1.5 / 2 / 2.5 m | `EBS-BARRIER-GAP-30` / `-40` / `-50-...` |

- Mặt: `DONG` (cần hạ), `MO` (cần nâng), `MAT-BANG`; dùng chung `EBS-BARRIER-HONG`, `-DE` (4 bu lông M12 x 120, lỗ 195 x 160), `-LAP-SAN`. Vẽ cần phải, cần trái dùng `MIRROR`.
- Chiều dài tay tính từ đầu tay nằm trong thân, cách trục 95 mm, nên phần chắn ngang tính từ mặt trụ ngắn hơn chiều dài tay khoảng 260 mm.
- **Cần gập đọc theo mỗi nửa**: 2525 là 2.5 + 2.5 m, không phải tổng 2.5 m. Mỗi nửa tính tới tâm chốt khuỷu. Số trong tên block là tổng dài theo dm.
- **Cao độ cần chừa khi nâng** (tính từ mặt đặt trụ, có bệ thì cộng bệ): lấy nhanh = trụ 1 m + chiều dài tay thẳng, hoặc + một nửa cần gập. Điểm cao nhất thật: cần thẳng = L + 752 mm; cần gập 1515 / 2020 / 2525 = 2382 / 2882 / 3382 mm.
- Cỡ lẻ: cắt từ tay chuẩn lớn hơn kế tiếp. Tay gập chỉ cắt nửa trong, còn lại ít nhất 1 m, nửa ngoài giữ nguyên.
- Khuỷu gập là hình bình hành thật: chốt thanh giằng lệch 120 x 120 so với tâm khuỷu, lấy từ bản vẽ vector của hãng, không đo từ ảnh.
- Mã đặt hàng thân: `RM` cần phải, `LM` cần trái, số sau là chiều dài theo dm, `T` là thời gian nâng. Ví dụ `IPMECD-2032-LM55-T35`: cần thẳng, bên trái, 5.5 m, 3.5 giây. Tay cần có mã riêng (`IPMECD-0232-M55`) và là phụ kiện chọn thêm, kiểm tra để không sót khi lập danh sách vật tư.

### Camera làn xe, dùng cho cả toàn cảnh và biển số
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `IPC-HFW2249T-ZAS-IL-S2` | dài 238.5, mặt 79 x 75, đế Ø90.7, 3 lỗ Ø4.7 trên vòng Ø70 | 12 VDC hoặc PoE 802.3af, tối đa 12.3 W | `EBS-CAM-HFW2249-...` |
| `PFA130-E` (hộp nối) | Ø124.1 x 41, ống G3/4 | | `EBS-HOP-NOI-PFA130-HONG`, `-TRUOC` |

- Ống kính 2.7-13.5 mm, 2 MP. Mặt: `HONG`, `TRUOC`, `MAT-BANG`, `DE`; lắp: `LAP-TRAN`, `LAP-HOP`, `LAP-TRU`. Gốc ở giữa mặt đế camera.
- Kiểu lắp theo hãng: trần bắt thẳng; tường qua hộp nối PFA130-E; trụ qua hộp nối PFA130-E **rồi mới tới** gá PFA152-E (125.6 x 114 x 20, ôm trụ Ø80 đến Ø150). Trụ Ø114 trong block là cỡ vẽ tạm.
- Hãng không ghi cỡ cửa kính, ống kính, đèn: đo từ ảnh, lệch khoảng 1 mm. Mặt bằng suy từ mặt hông.

### Radar chống đập cần
| Mã gốc | Cao x rộng x dày | Điện | Block |
|---|---|---|---|
| `ITSJC-2303-DC12` | 96 x 60 x 16.4 | 9-12 VDC, dưới 3 W; ra rơ-le và RS-485 | `EBS-RADAR-2303-...` |

- Mặt: `TRUOC`, `HONG`, `MAT-BANG`; thêm `VUNG-QUET` (0.3-6 m, ±36 độ), `LO-BAT`, `LAP-BARRIER`, `LAP-VO`.
- Lắp trên vỏ barrier, trong khoảng 500 mm tính từ cần. Barrier `IPMECD-2031/2032` có sẵn lỗ chờ ở cao 593 mm, không cần khoan.
- Vỏ khác thì tự khoan: lỗ A cao 680 mm (nhiều xe tải: 780 mm), lỗ vít B, C Ø5 cách A 39 và 42 mm về hai phía (đúng vị trí hai lỗ vít trên lưng máy ở bản vẽ hãng). Phần chữ trong hướng dẫn sử dụng ghi khác: lỗ A Ø23, A đến C 85 mm, là theo lỗ chờ của barrier Dahua, vượt ra ngoài thân radar cao 96. Block vẽ lỗ A Ø25; khoan thật thì đo theo máy.
- Tín hiệu rơ-le nối cổng Radar/Loop của barrier.

### Bàn bảo vệ làn xe (tủ tôn 1.0 mm có bánh xe, đặt ở làn ra vào)
| Cỡ thân cao x rộng x sâu | Cao tổng từ sàn | Mặt bàn làm việc | Block |
|---|---|---|---|
| 1200 x 600 x 600 | 1290 (bánh xe 90) | cao 890, sâu 300 | `EBS-BAN-BAO-VE-...` |

- Mặt: `TRUOC`, `SAU`, `HONG`, `MAT-BANG`, `DAY`, `3D`. Gốc ở giữa tủ, cao độ sàn; mặt bằng và mặt đáy gốc ở tâm.
- Khối trên sâu 300, ô mica trong 540 x 340 để nhìn màn hình; 2 ngăn kéo cao 95 và 140, cửa dưới 2 cánh cao 445, cửa sau 540 x 1140, khe thoáng 80 x 15 (3 cột x 12 hàng).
- Luồn dây: 2 ô 40 x 60 trên mặt bàn; 2 lỗ Ø45 ở đáy phía sau, cách nhau 320. Ống chờ sàn canh theo hai lỗ đáy.
- Bản vẽ xưởng có chỗ các hình không khớp nhau: chân tăng (vẽ theo mặt đáy vì có ghi 506), tay ngăn kéo (vẽ núm tròn theo mặt trước), đường ngang giữa cửa sau (coi là đường tâm). Đối chiếu tủ thật trước khi chốt.
- Bài học: gặp hình chiếu mâu thuẫn thì ưu tiên hình có ghi số, ghi chú rõ và hỏi lại, không tự trộn hai hình.

### Tủ thu/phát thẻ (vỏ tôn 1.5 mm, cửa sau, đặt ở làn xe)
Vỏ tủ đặt làm theo yêu cầu nên dựng thành bộ 37 mẫu (mã `01A` đến `16`) để khách chọn. Rộng x sâu x cao, mm:

| Nhóm mẫu | Cỡ vỏ | Độ chắc của kích thước |
|---|---|---|
| `01A-F` hộp thẳng; `02` chữ P khoét; `03` ô kính; `04` màn LCD; `07` hộp vàng | 400 x 400 x 1300 | theo tài liệu xưởng |
| `05` vát cạnh; `06A-H` LED 320 x 160 hoặc màn 14 inch | 440 x 400 x 1350 | theo tài liệu xưởng |
| `01G` phát + thu một mặt; `08` thân hẹp 260; `09` đến `15` đầu bo, mái che, hai tầng, liền hộp hông | rộng 260-620, cao 1250-1700 | ước từ ảnh, phải hỏi xưởng |
| `16` trụ hai mặt: trước phát, sau thu | 500 x 400 x 1400 | thiết kế đề xuất |

| Thiết bị bên trong | Rộng x sâu x cao | Ghi chú |
|---|---|---|
| Máy phát thẻ `TCD-820M` | 78 x 270 x 118 | khe nhả thẻ cao hơn đáy máy 95; hộp thẻ phía trên cao 110, hộp nối thêm cao 130 |
| Máy thu thẻ `CR100` | 92.8 x 153.5 x 100 | hộp chứa thẻ đặt ngay dưới |
| Bộ dò xe vòng từ `PD132` | 40 x 80 x 110 | mỗi làn một bộ |
| Nguồn 24 V, aptomat, quạt 120, loa | | gắn tấm gá dưới kệ, quạt và loa ở mặt trước |

- Tên: `EBS-TU-THE-<mẫu>-<hình>`. Hình: `TRUOC`, `HONG`, `SAU`, `CAT-A` (cắt đứng dọc qua máy thẻ), `CAT-B` (cắt đứng ngang tủ), `CAT-C` (cắt ngang qua máy thẻ, có cửa mở), `CAT-D` (cắt ngang gần đáy, lỗ neo), `3D`, `CHI-TIET` (nguyên bộ có kích thước). Gốc ở giữa tủ, cao độ sàn; mặt cắt ngang gốc ở tâm.
- Một kiểu tủ phải có đủ cắt đứng, cắt ngang và kích thước mới đưa duyệt: chỉ vẽ mặt trước thì không thấy lỗi bên trong.
- Xếp thiết bị thật vào vỏ theo vị trí nút, khe, đầu đọc trên mặt trước rồi kiểm bằng số: không vật nào chồng nhau, không lòi khỏi vỏ, không che lỗ neo. Lần đầu kiểm ra 3 lỗi: đầu đọc đụng kệ, hộp thu thẻ đụng tấm gá, lỗ neo trước nằm dưới bộ nguồn (dời vào cách mặt trước 150).
- Hai khe phát chồng nhau (mẫu `15`): máy phát dưới không đủ chỗ gắn hộp thẻ nối thêm, phải ghi rõ trên bản vẽ.
- Chừa chỗ mở cửa: cửa sau khoảng 360-460 mm; trụ hai mặt 340 mm ở cả hai bên hông.
- Màn hình rộng 430 không lắp vừa vỏ 440, cần vỏ 500.
- Vị trí kệ, tấm gá, nguồn, lỗ neo 4 x Ø14 là thiết kế đề xuất, đối chiếu tủ thật trước khi khoan.
- Bộ nhiều mẫu, nhiều hình thì lệnh đổi cỡ nên hỏi theo mã mẫu và theo hình (gõ `06B` đổi mẫu, gõ `A` đổi sang mặt cắt A-A), cho đổi nhiều hình cùng lúc.

### Switch

**RJ45 có PoE**

| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-CHS4206-4GT-60` | mặt trước 150 x 30 | 4 PoE, tổng 60 W | `EBS-SWITCH-CHS4206-4GT-60` |
| `DH-CHS4212-8GT-110` | mặt trước 162 x 42 | 8 PoE, tổng 110 W | `EBS-SWITCH-CHS4212-8GT-110` |
| `DH-S4220-16GT-240` | 440 x 300 x 44 | 16 PoE, tổng 240 W | `EBS-SWITCH-S4220-16GT-240` |
| `CS4228-24GT-240` | mặt trước 440 x 43.65 | 24 PoE, tổng 240 W | `EBS-SWITCH-CS4228-24GT-240` |
| `DH-S4228-24GT-360` | 440 x 304.9 x 44 | 100-240 VAC 6 A, 24 PoE, tổng 360 W | `EBS-SWITCH-S4228-24GT-360`, `-SAU` |
| `DH-S5452-48GT4XF-750` | 440 x 391 x 44 | 48 PoE, tổng 750 W | `EBS-SWITCH-S5452-48GT4XF-750` |

- Loại 4 và 8 port đặt trên mâm rack.
- S4228 nặng 3.4 kg. Ngoài 24 RJ45 PoE còn có 2 RJ45 và 2 SFP. Cổng 1-2 cấp tới 90 W mỗi cổng, cổng 3-24 cấp 30 W mỗi cổng. Tổng không quá 360 W.

**RJ45 không PoE**

| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-SG5028X` | 440 x 308.3 x 44 | 2 nguồn 100-240 VAC 0.8 A | `EBS-SWITCH-SG5028X`, `-SAU` |

SG5028X có 24 RJ45 và 4 SFP+ 10G, nặng 3.3 kg.

**Quang SFP**

| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-AS5600-24GF4XF` | 440 x 360 x 43.6 | 2 bộ nguồn rút 100-240 VAC 2.5 A, không PoE | `EBS-SWITCH-AS5600-24GF4XF`, `-SAU` |

- AS5600 là switch lớp 3, nặng dưới 6 kg. Có 24 khe SFP và 4 SFP+ 10G.
- Cổng 17-24 dùng chung với 8 cổng RJ45. Mỗi cổng chỉ dùng SFP hoặc RJ45. Tổng vẫn là 24 cổng, chưa tính 4 SFP+.
- Bài học: bản vẽ kích thước của hãng chỉ vẽ 1 bộ nguồn AS5600, ảnh chụp cho thấy 2; luôn so bản vẽ với ảnh.

### Module quang
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `GSFP-850-MMF` | 55.5 x 13.4 x 8.5 | lấy nguồn từ switch | `EBS-SFP-GSFP-850-MMF-TREN`, `-HONG`, `-TRUOC` |

Module 1.25G, bước sóng 850 nm, cáp đa mốt 2 sợi, đầu LC, tầm truyền 550 m.

### Đế treo trần camera
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-PFA10C` (đế nối) | Ø166 x 83.5 | - | `EBS-DE-PFA10C-DUNG`, `-DUOI` |
| `DH-PFB220C` (ống treo trần) | Ø128.8 x 767, 4 lỗ Ø10 cách nhau 70.7 | - | `EBS-DE-PFB220C-DUNG`, `-TREN`, `-DUOI` |

- Đế nối PFA10C bằng hợp kim nhôm, nặng 0.43 kg, chịu tải 3 kg.
- Ống treo PFB220C nặng 0.92 kg, chịu tải 2 kg. Mặt `TREN` là mặt áp trần.
- Dùng `EBS-DE-PFB220C-LAP-TRAN` cho chi tiết lắp PFB220C và PFA10C lên trần bê tông.

### Server
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| Dell `PowerEdge R760` | 2U, mặt trước tính cả tai 482 x 86.8 | - | `EBS-SERVER-R760-TRUOC-24`, `-TRUOC-12`, `-SAU`, `-HONG`, `-MAT-BANG` |

Mặt trước có hai kiểu. Chọn `TRUOC-24` cho 24 ổ 2.5 inch, `TRUOC-12` cho 12 ổ 3.5 inch.

### Đầu đọc thẻ tầm xa (mặt `TRUOC`, `SAU`, `HONG`, `DUOI`)
| Mã gốc | Rộng x cao x dày | Tầm đọc | Block |
|---|---|---|---|
| ZKTeco `UHF5 Pro` | 308.5 x 308.5 x 67.5 | khoảng 4 m | `EBS-DAU-DOC-UHF-05-...` |
| ZKTeco `UHF10 Pro` | 445 x 445 x 67.5 | khoảng 8 m | `EBS-DAU-DOC-UHF-10-...` |
| Magnet `AR300U` | 225 x 215 x 52 | khoảng 4 m | `EBS-DAU-DOC-AR300U-...` |

UHF5 Pro và UHF10 Pro bắt lưng bằng 4 lỗ M6, 80 x 80; ở UHF10 Pro cụm lỗ thấp hơn tâm khoảng 20 mm. AR300U hãng chỉ ghi số bao: lỗ lưng và mặt hông ước lượng từ hình, phải đo máy thật trước khi khoan.

**Nguồn LED:** datasheet các mã trên ghi nguồn 100-240 VAC. Chủ dự án chốt 2026-12-25: LED (trong nhà và ngoài trời) cấp nguồn 100-240 VAC riêng, lấy từ tủ rack gần nhất, RJ-45 chỉ truyền dữ liệu; PoE chỉ dùng cho camera PoE. Không tính LED vào công suất PoE của switch.
