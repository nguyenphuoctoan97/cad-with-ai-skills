# Bảng thiết bị đã dựng block
Chỉ ghi mã gốc của hãng. **Không** ghi giá, **không** ghi mã đã đổi. Đổi thiết bị thì mở lại datasheet, không suy từ bảng này.

## Camera tìm xe (vỏ chung, rộng 120 x sâu 136 x cao 105; ren M33 x 1.5, lắp đáy máng cáp; PoE/PoE+ hoặc 12 VDC)
| Mã gốc | Số chỗ | Ống kính | Ký hiệu mặt bằng | Mặt dưới 1:1 |
|---|---|---|---|---|
| `ITC214-PH5B-F3-POE` | 2 | 1 x 3.6 mm | `EBS-CAMERA-ITC-02` | `EBS-CAMERA-CT-DUOI-02` |
| `ITC414-PH5B-F2-POE` | 3 | 1 x 2.8 mm | `EBS-CAMERA-ITC-03` | `EBS-CAMERA-CT-DUOI-03` |
| `ITC414-PH5B-TF2-POE` | 6 | 2 ống kính, hai phía | `EBS-CAMERA-ITC-06` | `EBS-CAMERA-CT-DUOI-06` |

Mặt dùng chung: `EBS-CAMERA-CT-TRUOC`, `-SAU-KIN` (phía không có ống kính), `-HONG`, `-HONG-LOA`, `-TREN`, `-3D`, `-LAP-MANG`.

## Camera tìm xe bản nối tầng (không đuôi POE, vỏ và lắp đặt giống bản PoE)
| Mã gốc | Số chỗ | Công suất | Nối tầng theo datasheet | Theo hướng dẫn sử dụng V2.0.0 |
|---|---|---|---|---|
| `ITC214-PH5B-F3` | 2 | < 8.5 W | 6 máy | 8 máy một cảm biến |
| `ITC414-PH5B-F2` | 3 | < 8.5 W | 6 máy | 8 máy một cảm biến |
| `ITC414-PH5B-TF2` | 6 | < 12 W | 4 máy | 4 máy hai cảm biến |

- Nguồn vào 12-48 VDC, chuẩn 48 VDC; không nhận PoE. Chủ dự án chốt 2026-12-25: dùng bộ nguồn `FSP120-AWAN3` 54 VDC 120 W, đã chạy ổn định thực tế ở công trình. Đây là kinh nghiệm thực tế, cao hơn dải hãng ghi; hồ sơ trình duyệt có thể bị hỏi điểm này.
- Đuôi dây 4 nhánh: RJ45 `IN`, RJ45 `OUT`, cầu đấu nguồn 2 chân (1: 48V_IN, 2: GND_IN), cầu đấu đèn ngoài 4 chân (12V_OUT, GND_OUT, RS-485 A, RS-485 B).
- Đấu: camera đầu nhận mạng vào `IN` và nguồn DC vào cầu đấu 2 chân; `OUT` máy trước nối `IN` máy sau bằng một sợi cáp mạng, sợi này mang cả mạng lẫn nguồn. Hãng không ghi khoảng cách giữa hai máy.
- Hai tài liệu hãng ghi số máy nối tầng khác nhau; **chủ dự án chốt 2026-12-25: 1 bộ nguồn 54V 120 W cấp tối đa 4 camera**, mọi loại, nên mỗi chuỗi tối đa 4 máy. Bộ nguồn đặt trong hộp nhựa 200 x 200 gắn trần, gần camera đầu line (phải đặt chéo và dùng đầu cắm AC cong 90 độ, khe hở chỉ khoảng 6 mm); CAT6 nhảy 1-2, 2-3, 3-4. Mỗi line về tủ một sợi CAT6 và một cổng switch.

## LED chỉ hướng trong nhà (cao 251, tính cả tai treo 277.5; dày 65; treo ty M8; 100-240 VAC, RJ-45 truyền dữ liệu)
| Mã gốc | Số hướng | Rộng | Tâm tai treo từ tim | Block |
|---|---|---|---|---|
| `IPMPGI-1031` | 1 | 757 | ±251 | `EBS-LED-TRONG-1H-...` |
| `IPMPGI-1032` | 2 | 1245 | ±450 | `EBS-LED-TRONG-2H-...` |
| `IPMPGI-1033` | 3 | 1733 | ±671 | `EBS-LED-TRONG-3H-...` |

Mặt: `TRUOC`, `SAU`, `TREN`, `LAP-TRAN`; dùng chung `EBS-LED-TRONG-HONG`, `EBS-LED-TRONG-HONG-LAP-TRAN`.

## LED ngoài trời (thân rộng 700, dày 144.1; đế 840 x 260 x 6, 6 lỗ Ø24, bu lông M16 x 150; ô LED 320 x 160; 100-240 VAC, số cổng mạng = số dòng)
| Mã gốc | Số dòng | Cao | Block |
|---|---|---|---|
| `IPMPGI-211AA` | 1 | 2006 | `EBS-LED-NGOAI-1D-...` |
| `IPMPGI-221AB` | 2 | 2006 | `EBS-LED-NGOAI-2D-...` |
| `IPMPGI-231AB` | 3 | 2006 | `EBS-LED-NGOAI-3D-...` |
| `IPMPGI-241AB` | 4 | 2206 | `EBS-LED-NGOAI-4D-...` |
| `IPMPGI-251AB` | 5 | 2406 | `EBS-LED-NGOAI-5D-...` |
| `IPMPGI-261AB` | 6 | 2606 | `EBS-LED-NGOAI-6D-...` |

Mặt: `TRUOC`, `SAU`, `HONG`; dùng chung `EBS-LED-NGOAI-MAT-BANG`, `-DE`, `-LAP-MONG`. Bản vẽ hãng của `231AB` và `261AB` là ảnh nên vị trí chi tiết trên thân sai số khoảng ±3 mm; kích thước bao theo số hãng ghi.

## Kiosk tìm xe (AC 110-220V, 1 x RJ45 1000M, dùng trong nhà)
| Mã gốc | Cao x rộng x sâu | Màn hình | Block |
|---|---|---|---|
| `IPMPGS-221A` | 1280 x 540 x 400 | cảm ứng 21.5 inch, vùng hiển thị 476 x 268 | `EBS-KIOSK-CT-...` |

Mặt: `TRUOC`, `SAU`, `HONG`, `MAT-BANG` (gốc ở tâm đế), `DE`, `LAP-SAN`. Catalogue chỉ ghi số bao và cỡ màn; thân, đế 400 x 400 và độ nghiêng màn khoảng 33 độ suy từ ảnh, phải đo lại máy thật trước khi khoan sàn hoặc chờ ống. Hãng không có bản vẽ thì dùng cách này: lấy cỡ màn đã biết làm chuẩn để tính góc máy ảnh rồi suy ra phần còn lại, và ghi rõ là suy từ ảnh.

## Bộ nguồn 54V cho camera không PoE
| Mã gốc | Dài x rộng x cao | Điện | Block |
|---|---|---|---|
| `FSP120-AWAN3` | 151.3 x 75.6 x 25.4 | vào 90-264 VAC (ổ C14), ra 54 VDC 2.22 A, 120 W | `EBS-PSU-54V-120W-...` |

Mặt: `TREN`, `DUOI`, `HONG`, `DAU-AC`, `DAU-DC`. Dây ra dài 1500, giắc tròn 4 chân: chân 1-2 dương, 3-4 âm. Hãng ghi giắc DC có thể thay đổi, xác nhận khi đặt hàng. Tên `EBS-PSU-54V-120W` không có đuôi là ký hiệu sơ đồ. Cấp cho camera bản nối tầng, xem mục camera ở trên.

## Barrier (thân rộng 330 x sâu 305 x cao 1000, trục quay cao 840; tay 100 x 46)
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

## Camera làn xe, dùng cho cả toàn cảnh và biển số
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `IPC-HFW2249T-ZAS-IL-S2` | dài 238.5, mặt 79 x 75, đế Ø90.7, 3 lỗ Ø4.7 trên vòng Ø70 | 12 VDC hoặc PoE 802.3af, tối đa 12.3 W | `EBS-CAM-HFW2249-...` |
| `PFA130-E` (hộp nối) | Ø124.1 x 41, ống G3/4 | | `EBS-HOP-NOI-PFA130-HONG`, `-TRUOC` |

- Ống kính 2.7-13.5 mm, 2 MP. Mặt: `HONG`, `TRUOC`, `MAT-BANG`, `DE`; lắp: `LAP-TRAN`, `LAP-HOP`, `LAP-TRU`. Gốc ở giữa mặt đế camera.
- Kiểu lắp theo hãng: trần bắt thẳng; tường qua hộp nối PFA130-E; trụ qua hộp nối PFA130-E **rồi mới tới** gá PFA152-E (125.6 x 114 x 20, ôm trụ Ø80 đến Ø150). Trụ Ø114 trong block là cỡ vẽ tạm.
- Hãng không ghi cỡ cửa kính, ống kính, đèn: đo từ ảnh, lệch khoảng 1 mm. Mặt bằng suy từ mặt hông.

## Radar chống đập cần
| Mã gốc | Cao x rộng x dày | Điện | Block |
|---|---|---|---|
| `ITSJC-2303-DC12` | 96 x 60 x 16.4 | 9-12 VDC, dưới 3 W; ra rơ-le và RS-485 | `EBS-RADAR-2303-...` |

- Mặt: `TRUOC`, `HONG`, `MAT-BANG`; thêm `VUNG-QUET` (0.3-6 m, ±36 độ), `LO-BAT`, `LAP-BARRIER`, `LAP-VO`.
- Lắp trên vỏ barrier, trong khoảng 500 mm tính từ cần. Barrier `IPMECD-2031/2032` có sẵn lỗ chờ ở cao 593 mm, không cần khoan.
- Vỏ khác thì tự khoan: lỗ A cao 680 mm (nhiều xe tải: 780 mm), lỗ vít B, C Ø5 cách A 39 và 42 mm về hai phía (đúng vị trí hai lỗ vít trên lưng máy ở bản vẽ hãng). Phần chữ trong hướng dẫn sử dụng ghi khác: lỗ A Ø23, A đến C 85 mm, là theo lỗ chờ của barrier Dahua, vượt ra ngoài thân radar cao 96. Block vẽ lỗ A Ø25; khoan thật thì đo theo máy.
- Tín hiệu rơ-le nối cổng Radar/Loop của barrier.

## Bàn bảo vệ làn xe (tủ tôn 1.0 mm có bánh xe, đặt ở làn ra vào)
| Cỡ thân cao x rộng x sâu | Cao tổng từ sàn | Mặt bàn làm việc | Block |
|---|---|---|---|
| 1200 x 600 x 600 | 1290 (bánh xe 90) | cao 890, sâu 300 | `EBS-BAN-BAO-VE-...` |

- Mặt: `TRUOC`, `SAU`, `HONG`, `MAT-BANG`, `DAY`, `3D`. Gốc ở giữa tủ, cao độ sàn; mặt bằng và mặt đáy gốc ở tâm.
- Khối trên sâu 300, ô mica trong 540 x 340 để nhìn màn hình; 2 ngăn kéo cao 95 và 140, cửa dưới 2 cánh cao 445, cửa sau 540 x 1140, khe thoáng 80 x 15 (3 cột x 12 hàng).
- Luồn dây: 2 ô 40 x 60 trên mặt bàn; 2 lỗ Ø45 ở đáy phía sau, cách nhau 320. Ống chờ sàn canh theo hai lỗ đáy.
- Bản vẽ xưởng có chỗ các hình không khớp nhau: chân tăng (vẽ theo mặt đáy vì có ghi 506), tay ngăn kéo (vẽ núm tròn theo mặt trước), đường ngang giữa cửa sau (coi là đường tâm). Đối chiếu tủ thật trước khi chốt.
- Bài học: gặp hình chiếu mâu thuẫn thì ưu tiên hình có ghi số, ghi chú rõ và hỏi lại, không tự trộn hai hình.

## Tủ thu/phát thẻ (vỏ tôn 1.5 mm, cửa sau, đặt ở làn xe)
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

## Switch

**RJ45 có PoE**

| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-CHS4206-4GT-60` | mặt trước 150 x 30 | 4 PoE, tổng 60 W | `EBS-SWITCH-CHS4206-4GT-60` |
| `DH-CHS4212-8GT-110` | mặt trước 162 x 42 | 8 PoE, tổng 110 W | `EBS-SWITCH-CHS4212-8GT-110` |
| `DH-CHS4210-8GT-110` | mặt trước 162 x 42, sâu 122 | 8 PoE, tổng 110 W, nguồn 48-57 VDC | `EBS-SWITCH-CHS4210-8GT-110`, `-NGUON` |
| `DH-S4220-16GT-240` | 440 x 300 x 44 | 16 PoE, tổng 240 W | `EBS-SWITCH-S4220-16GT-240` |
| `DH-CS4220-16GT-240` | 440 x 228.8 x 43.7 | 16 PoE, tổng 240 W | `EBS-SWITCH-CS4220-16GT-240`, `-SAU` |
| `CS4228-24GT-240` | mặt trước 440 x 43.65 | 24 PoE, tổng 240 W | `EBS-SWITCH-CS4228-24GT-240` |
| `DH-S4228-24GT-360` | 440 x 304.9 x 44 | 100-240 VAC 6 A, 24 PoE, tổng 360 W | `EBS-SWITCH-S4228-24GT-360`, `-SAU` |
| `DH-S5452-48GT4XF-400` | 440 x 391 x 44 | 48 PoE, tổng 400 W | `EBS-SWITCH-S5452-48GT4XF-400`, `-SAU` |
| `DH-S5452-48GT4XF-750` | 440 x 391 x 44 | 48 PoE, tổng 750 W | `EBS-SWITCH-S5452-48GT4XF-750` |

- Loại 4 và 8 port đặt trên mâm rack.
- S4228 nặng 3.4 kg. Ngoài 24 RJ45 PoE còn có 2 RJ45 và 2 SFP. Cổng 1-2 cấp tới 90 W mỗi cổng, cổng 3-24 cấp 30 W mỗi cổng. Tổng không quá 360 W.

**RJ45 không PoE**

| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-SG5028X` | 440 x 308.3 x 44 | 2 nguồn 100-240 VAC 0.8 A | `EBS-SWITCH-SG5028X`, `-SAU` |
| `DH-SG4028` | 440 x 163.9 x 43.7 | không PoE | `EBS-SWITCH-SG4028`, `-SAU` |

SG4028 có 26 RJ45 và 2 SFP. SG5028X có 24 RJ45 và 4 SFP+ 10G, nặng 3.3 kg.

**Quang SFP**

| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-AS5600-24GF4XF` | 440 x 360 x 43.6 | 2 bộ nguồn rút 100-240 VAC 2.5 A, không PoE | `EBS-SWITCH-AS5600-24GF4XF`, `-SAU` |
| `DH-AS5600-48GF4XF` | 440 x 360 x 43.6 | 2 bộ nguồn, không PoE | `EBS-SWITCH-AS5600-48GF4XF`, `-SAU` |

- AS5600 là switch lớp 3, nặng dưới 6 kg. Có 24 khe SFP và 4 SFP+ 10G.
- Bản 24 SFP: cổng 17-24 dùng chung với 8 cổng RJ45. Bản 48 SFP: cổng 47-48 dùng chung RJ45. Mỗi cổng chỉ dùng SFP hoặc RJ45. Tổng vẫn là 24 cổng, chưa tính 4 SFP+.
- Bài học: bản vẽ kích thước của hãng chỉ vẽ 1 bộ nguồn AS5600, ảnh chụp cho thấy 2; luôn so bản vẽ với ảnh.

## Module quang
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `GSFP-850-MMF` | 55.5 x 13.4 x 8.5 | lấy nguồn từ switch | `EBS-SFP-GSFP-850-MMF-TREN`, `-HONG`, `-TRUOC` |

Module 1.25G, bước sóng 850 nm, cáp đa mốt 2 sợi, đầu LC, tầm truyền 550 m.

## Đế treo trần camera
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DH-PFA10C` (đế nối) | Ø166 x 83.5 | - | `EBS-DE-PFA10C-DUNG`, `-DUOI` |
| `DH-PFB220C` (ống treo trần) | Ø128.8 x 767, 4 lỗ Ø10 cách nhau 70.7 | - | `EBS-DE-PFB220C-DUNG`, `-TREN`, `-DUOI` |

- Đế nối PFA10C bằng hợp kim nhôm, nặng 0.43 kg, chịu tải 3 kg.
- Ống treo PFB220C nặng 0.92 kg, chịu tải 2 kg. Mặt `TREN` là mặt áp trần.
- Dùng `EBS-DE-PFB220C-LAP-TRAN` cho chi tiết lắp PFB220C và PFA10C lên trần bê tông.

## Server
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| Dell `PowerEdge R760` | 2U, mặt trước tính cả tai 482 x 86.8 | - | `EBS-SERVER-R760-TRUOC-24`, `-TRUOC-12`, `-SAU`, `-HONG`, `-MAT-BANG` |

Mặt trước có hai kiểu. Chọn `TRUOC-24` cho 24 ổ 2.5 inch, `TRUOC-12` cho 12 ổ 3.5 inch.

## Đầu đọc thẻ tầm xa (mặt `TRUOC`, `SAU`, `HONG`, `DUOI`)
| Mã gốc | Rộng x cao x dày | Tầm đọc | Block |
|---|---|---|---|
| ZKTeco `UHF5 Pro` | 308.5 x 308.5 x 67.5 | khoảng 4 m | `EBS-DAU-DOC-UHF-05-...` |
| ZKTeco `UHF10 Pro` | 445 x 445 x 67.5 | khoảng 8 m | `EBS-DAU-DOC-UHF-10-...` |
| Magnet `AR300U` | 225 x 215 x 52 | khoảng 4 m | `EBS-DAU-DOC-AR300U-...` |

UHF5 Pro và UHF10 Pro bắt lưng bằng 4 lỗ M6, 80 x 80; ở UHF10 Pro cụm lỗ thấp hơn tâm khoảng 20 mm. AR300U hãng chỉ ghi số bao: lỗ lưng và mặt hông ước lượng từ hình, phải đo máy thật trước khi khoan.

**Nguồn LED:** datasheet các mã trên ghi nguồn 100-240 VAC. Chủ dự án chốt 2026-12-25: LED (trong nhà và ngoài trời) cấp nguồn 100-240 VAC riêng, lấy từ tủ rack gần nhất, RJ-45 chỉ truyền dữ liệu; PoE chỉ dùng cho camera PoE. Không tính LED vào công suất PoE của switch.

## Đầu ghi, máy chủ quản lý
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DHI-NVR5464-EI2` | thân 440 x 76 sâu 415.6, tai rack 2U | - | `EBS-NVR5464-EI2-TRUOC`, `-SAU`, `-MAT-BANG` |
| `DSS7116D` | 444.8 x 133.2 sâu 522.2, 3U | - | `EBS-SERVER-DSS7116D-TRUOC`, `-SAU`, `-MAT-BANG` |

## Bộ điều khiển cửa, thang máy, báo động (vẽ đủ tên từng chân)
| Mã gốc | Rộng x sâu x cao | Số chân | Block |
|---|---|---|---|
| `DHI-ECC02` | 186.4 x 58.3 x 185.8 | 52, thang máy | `EBS-DK-THANG-ECC02-TRUOC`, `-HONG`, `-SAU`, `-TRONG` |
| `DHI-ECC-VTM416` | 210 x 29 x 116 | 64, module tầng | `EBS-DK-THANG-VTM416-TRUOC`, `-HONG` |
| `DHI-ARC9016C-V3` | 275 x 79.8 x 275 | 61, báo động | `EBS-BAO-DONG-ARC9016-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO` |
| `DH-PFM320S-150` | 159 x 97 x 30 | 7, nguồn 12 VDC 150 W | `EBS-NGUON-12V-150W-TREN`, `-HONG`, `-DAU` |

- Bo mạch trong tủ ASC2202C-S và ARC9016C-V3: vị trí và cỡ bo suy từ bước chân, chưa đo máy thật.
- ASC2202C-S có 3 chân hãng không ghi tên, để trống.

### Board điều khiển (6 mẫu)
| Mã gốc | Cửa / đầu đọc | Rộng x sâu x cao | Số chân | Block |
| --- | --- | --- | --- | --- |
| `DHI-ASC4201B-D`, `DHI-ASC4201B-D-E1` | 1 cửa / 2 đầu đọc | 155.6 x 34.1 x 116 mm | 48 | `EBS-DK-CUA-ASC4201B-D-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI` |
| `DHI-ASC2202B-S` | 2 cửa / 2 đầu đọc | 155.6 x 51.2 x 116 mm | 38 | `EBS-DK-CUA-ASC2202B-S-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI` |
| `DHI-ASC2202B-D` | 2 cửa / 4 đầu đọc | 210 x 51.2 x 116 mm | 64 | `EBS-DK-CUA-ASC2202B-D-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI` |
| `DHI-ASC4202B-D`, `DHI-ASC4202B-D-E1` | 2 cửa / 4 đầu đọc | 210 x 34.1 x 116 mm | 74 | `EBS-DK-CUA-ASC4202B-D-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI` |
| `DHI-ASC2204B-S` | 4 cửa / 4 đầu đọc | 210 x 51.2 x 116 mm | 64 | `EBS-DK-CUA-ASC2204B-S-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI` |
| `DHI-ASC4204B-S`, `DHI-ASC4204B-S-E1` | 4 cửa / 4 đầu đọc | 210 x 34.1 x 116 mm | 74 | `EBS-DK-CUA-ASC4204-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI` |

### Tủ điều khiển (8 mẫu)
| Mã gốc | Cửa / đầu đọc | Rộng x sâu x cao | Số chân | Block |
| --- | --- | --- | --- | --- |
| `DHI-ASC4201C-D`, `DHI-ASC4201C-D-E1` | 1 cửa / 2 đầu đọc | 262.6 x 82.8 x 397.6 mm | 49 | `EBS-DK-CUA-ASC4201C-D-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC2202C-S` | 2 cửa / 2 đầu đọc | 272.6 x 90.3 x 337.6 mm | 51 | `EBS-DK-CUA-ASC2202-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC2202C-D` | 2 cửa / 4 đầu đọc | 272.6 x 90.3 x 337.6 mm | 79 | `EBS-DK-CUA-ASC2202C-D-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC4202C-D`, `DHI-ASC4202C-D-E1` | 2 cửa / 4 đầu đọc | 262.6 x 82.8 x 397.6 mm | 67 | `EBS-DK-CUA-ASC4202-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC2204C-S` | 4 cửa / 4 đầu đọc | 272.6 x 90.3 x 337.6 mm | 79 | `EBS-DK-CUA-ASC2204C-S-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC2204C-D` | 4 cửa / 8 đầu đọc | 272.6 x 90.3 x 337.6 mm | 135 | `EBS-DK-CUA-ASC2204C-D-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC4204C-D`, `DHI-ASC4204C-D-E1` | 4 cửa / 8 đầu đọc | 262.6 x 82.8 x 397.6 mm | 99 | `EBS-DK-CUA-ASC4204C-D-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |
| `DHI-ASC2208C-S` | 8 cửa / 8 đầu đọc | 272.6 x 90.3 x 337.6 mm | 159 | `EBS-DK-CUA-ASC2208C-S-TRUOC`, `-HONG`, `-SAU`, `-TRONG`, `-BO`, `-CAT-DUNG`, `-CAT-NGANG`, `-LO-DOT`, `-CHI-TIET` |

- 20 mã gom còn 14 mẫu: bản `-E1` cùng vỏ, cùng chân với bản thường (chỉ khác một lỗ đột phía trên vỏ tủ và lỗ treo lệch 2.5 mm) nên dùng chung block.
- Đuôi mã phải ghi đủ: `B` là board gắn ray, `C` là tủ có vỏ; `S` là một đầu đọc mỗi cửa, `D` là hai đầu đọc mỗi cửa. Ba mẫu cũ có tên block ngắn: `ASC4202` = 4202C-D, `ASC2202` = 2202C-S, `ASC4204` = 4204B-S.
- Lỗ đột vỏ tủ, đo từ nét vector bản vẽ hãng. x từ mép trái, y từ mép trên, z từ tấm lưng ra trước (mm), nhìn từ mặt trước, khóa bên phải:

| Vỏ | Nóc | Đáy | Hông phải (khóa) | Hông trái (bản lề) |
|---|---|---|---|---|
| ASC22xxC, 272.6 x 332.6 | 2 lỗ Ø40, x 66.3 và 206.3, z 35 | 1 lỗ Ø40, x 206.3, z 35; ổ nguồn IEC x 32.2-79.2 | 1 lỗ Ø40, y 46.3, z 35 | 1 lỗ Ø40, y 46.3, z 35 |
| ASC42xxC, 262.6 x 397.6 | 2 lỗ Ø31, x 46.3 và 216.3, z 20 | 1 lỗ Ø30, x 221.3, z 20 | 3 lỗ Ø26, y 29.1, 119.1, 376.4, z 20 | 3 lỗ Ø26, y 29.1, 119.1, 279.2, z 20 |

- Mặt cắt tủ: vỏ và lỗ đột theo bản vẽ hãng; chiều cao trụ, cầu đấu, rơ le và vị trí bo là ước lượng, đo máy thật trước khi gia công. Ắc quy hãng bán rời nên không vẽ.
- Ribbon: khung Kiểm soát cửa có hai nút Board điều khiển và Tủ điều khiển, xếp theo số cửa. DOIDOI đổi mã và đổi hình cho cả 14 mẫu.

## Đầu đọc thẻ ASR (12 mã, 10 mẫu)
Mỗi mẫu 8 hình: `-CHI-TIET`, `-TRUOC`, `-HONG`, `-SAU`, `-TREN`, `-DUOI`, `-LAP-TUONG`, `-DAU-DAY`. Kích thước rộng x sâu x cao, y đo từ mép trên máy (mm).

| Mã gốc | Kích thước | Là gì | Lỗ bắt tường | Dây | Block |
|---|---|---|---|---|---|
| `DHI-ASR2100A`, `DHI-ASR2100A-ME` | 86 x 16.6 x 123 | Đầu đọc thẻ, không phím | 4 Ø4: ngang 62, y 28.1 và 107.0; hai lỗ giữa ngang 60, y 71.5 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR2100A-...` |
| `DHI-ASR2200A` | 40 x 16.5 x 135 | Đầu đọc thẻ dáng hẹp, không phím | 3 Ø4: hai lỗ ngang 21, y 112.3; một lỗ giữa y 70.3 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR2200A-...` |
| `DHI-ASR1100B-V1` | 72 x 18 x 102.2 | Đầu đọc thẻ, không phím | 4 Ø3.2 lưới 40 x 50; 2 rãnh rộng 4 cách dọc 60 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR1100B-V1-...` |
| `DHI-ASR2101A`, `DHI-ASR2101A-ME` | 86 x 16.6 x 123 | Đầu đọc thẻ, bàn phím 3x4 | 4 Ø4: ngang 62, y 28.1 và 107.0; hai lỗ giữa ngang 60, y 71.5 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR2101A-...` |
| `DHI-ASR2201A` | 40 x 16.5 x 135 | Đầu đọc thẻ dáng hẹp, bàn phím 2x6 | 3 Ø4: hai lỗ ngang 21, y 112.3; một lỗ giữa y 70.3 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR2201A-...` |
| `DHI-ASR2101H` | 46.1 x 21.2 x 126.6 | Đầu đọc thẻ, bàn phím nút nổi | 3 Ø3.3: một lỗ trên giữa, hai lỗ dưới cách 30, dọc 105 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR2101H-...` |
| `DHI-ASR2102A` | 70 x 28 x 70 | Đầu đọc thẻ, vân tay | 3 Ø4: hai lỗ ngang 52, y 31.0; một lỗ giữa y 46.2 | 5 lõi, chỉ RS-485 | `EBS-DAU-DOC-ASR2102A-...` |
| `DHI-ASR1102A(V3)` | 56.6 x 29 x 165.3 | Đầu đọc thẻ, vân tay | hãng chưa cho | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR1102A-V3-...` |
| `DHI-ASR2115A` | 86 x 16.6 x 123 | Đầu đọc thẻ, bàn phím, mã QR | 4 Ø4: ngang 62, y 28.1 và 107.0; hai lỗ giữa ngang 60, y 71.5 | 8 lõi, dùng RS-485 | `EBS-DAU-DOC-ASR2115A-...` |
| `DHI-ASR3100Q-QME` | 86 x 17 x 86 | Đầu đọc thẻ, mã QR | 2 rãnh 4.3 x 6.3: ngang 60, y 43 | 8 lõi, RS-485 hoặc Wiegand | `EBS-DAU-DOC-ASR3100Q-QME-...` |

- Bản `-ME` cùng dáng, cùng dây với bản thường, chỉ đọc thêm thẻ ID 125 kHz nên dùng chung block.
- Dây 8 lõi: đỏ RD+ (12 VDC), đen RD-, xanh dương CASE (báo tháo máy), trắng D1, xanh lá D0, nâu LED, vàng RS-485_B, tím RS-485_A. Chỉ đấu một trong hai: RS-485 hoặc Wiegand. Riêng 1100B-V1 và 1102A(V3): xanh dương là ALARM_OUT, nâu là LED/BELL_CTRL.
- `ASR2115A`: manual ghi bản có QR chỉ chạy RS-485, datasheet lại ghi có Wiegand 34; mặc định đấu RS-485.
- `ASR2101H`: số 27.8 trên bản vẽ hãng đo từ tâm lỗ trái tới mép rãnh phải, tâm hai lỗ cách nhau 30.
- Hãng không ghi số, đo từ nét bản vẽ hãng: Ø4 của vỏ 86x123, 40x135 và 70x70; hai lỗ giữa y 71.5 ngang 60; cửa dây của 3100Q. Kiểm máy thật trước khi khoan.
- Tên cũ `ASR2100-TRUOC`, `ASR2115-TRUOC`, `ASR21-HONG`, `ASR21-SAU` còn file cho bản vẽ đã chèn, không dùng cho bản mới.

## Nhận diện khuôn mặt ASI, đầu đăng ký ASM (42 mã, 20 mẫu)
Mỗi mẫu 8 hình như đầu đọc ASR (ASM đặt bàn nên không có `-LAP-TUONG`). Kích thước rộng x sâu x cao, độ cao lỗ đo từ mép dưới máy (mm).

| Mã gốc | Kích thước | Là gì | Lỗ bắt | Block |
|---|---|---|---|---|
| `DHI-ASI6213D`, `DHI-ASI6213D-E1`, `DHI-ASI6213D-W`, `DHI-ASI6213D-W-E1` | 84.4 x 24 x 167.4 | Nhận diện mặt 4.3 inch, thẻ, không vân tay | 4 Ø4: ngang 40, cao 16.2 và 77.7 | `EBS-FACE-ASI6213D-...` |
| `DHI-ASI6214D`, `DHI-ASI6214D-E1`, `DHI-ASI6214D-W`, `DHI-ASI6214D-W-E1` | 84.4 x 24 x 167.4 | Nhận diện mặt 4.3 inch, thẻ, vân tay | như 6213D | `EBS-FACE-ASI6214D-...` |
| `DHI-ASI6213S`, `DHI-ASI6213S-E1`, `DHI-ASI6213S-D`, `DHI-ASI6213S-D-E1`, `DHI-ASI6213S-PW`, `DHI-ASI6213S-PW-E1` | 90.1 x 27 x 180.1 | Nhận diện mặt 4.3 inch, thẻ, IP65 | 4 Ø4: ngang 50, cao 15 và 65; 2 Ø5.5 ngang 60, cao 45.5 | `EBS-FACE-ASI6213S-...` |
| `DHI-ASI6214S`, `DHI-ASI6214S-E1`, `DHI-ASI6214S-D`, `DHI-ASI6214S-D-E1`, `DHI-ASI6214S-PW`, `DHI-ASI6214S-PW-E1` | 90.1 x 27 x 180.1 | Nhận diện mặt 4.3 inch, thẻ, vân tay, IP65 | như 6213S | `EBS-FACE-ASI6214S-...` |
| `DHI-ASI6213S-PW-V1`, `DHI-ASI6213S-PW-V1-E1` | 90.1 x 27 x 180.1 | Nhận diện mặt 4.3 inch, PoE, có ngõ ra 12 VDC | như 6213S | `EBS-FACE-ASI6213S-PW-V1-...` |
| `DHI-ASI6213J-MW-V1` | 87.5 x 22.5 x 174 | Nhận diện mặt 4.3 inch, thẻ, không vân tay | 4 Ø4: ngang 46, cao 26.4 và 110.4 | `EBS-FACE-ASI6213J-MW-V1-...` |
| `DHI-ASI6214J-MFW-V1` | 87.5 x 22.5 x 174 | Nhận diện mặt 4.3 inch, thẻ, vân tay | như 6213J-MW-V1 | `EBS-FACE-ASI6214J-MFW-V1-...` |
| `DHI-ASI6213J-FT1` | 87.5 x 26.5 x 206.4 | Nhận diện mặt 4.3 inch, có mô-đun đo thân nhiệt | 4 Ø3.2: ngang 50, cao 27.9 và 147.9 | `EBS-FACE-ASI6213J-FT1-...` |
| `DHI-ASI7213S-W`, `DHI-ASI7213S-W-E1` | 118 x 24.2 x 218 | Nhận diện mặt 7 inch, trong nhà | 4 Ø4: ngang 50, cao 31.1 và 81.1; 2 Ø5.5 ngang 60, cao 51.1 | `EBS-FACE-ASI7213S-W-...` |
| `DHI-ASI7214S-W`, `DHI-ASI7214S-W-E1` | 118 x 24.2 x 218 | Nhận diện mặt 7 inch, vân tay, trong nhà | như 7213S-W | `EBS-FACE-ASI7214S-W-...` |
| `DHI-ASI7213SO-W-E1` | 115.9 x 28 x 225.5 | Nhận diện mặt 7 inch, ngoài trời | 4 Ø4: ngang 50, cao 40.8 và 90.8; 2 Ø5.5 ngang 60, cao 60.7 | `EBS-FACE-ASI7213SO-W-E1-...` |
| `DHI-ASI7214SO-W-E1` | 115.9 x 28 x 225.5 | Nhận diện mặt 7 inch, vân tay, ngoài trời IP65 | như 7213SO-W-E1 | `EBS-FACE-ASI7214SO-W-E1-...` |
| `DHI-ASI7213G-PW`, `DHI-ASI7213G-WG1`, `DHI-ASI7213G-WG2` | 106.3 x 20.8 x 219 | Nhận diện mặt 7 inch, 2 cửa, IP65 | khoan tường 4 Ø5: ngang 60, cao 29.5 và 89.5 | `EBS-FACE-ASI7213G-...` |
| `DHI-ASI7213K-W` | 116 x 28.6 x 213 | Nhận diện mặt 7 inch, IP65, gắn thêm mô-đun được | 4 Ø4: ngang 50, cao 30 và 80; 2 Ø5.5 ngang 60, cao 50 | `EBS-FACE-ASI7213K-W-...` |
| `DHI-ASI8213S-W` | 122.6 x 24.8 x 237.4 | Nhận diện mặt 8 inch, IP65 | 4 Ø4.5: ngang 80, cao 45.7 và 95.7; 2 Ø6 ngang 60, cao 45.7 | `EBS-FACE-ASI8213S-W-...` |
| `DHI-ASI8214S-W` | 122.6 x 24.8 x 237.4 | Nhận diện mặt 8 inch, vân tay, IP65 | như 8213S-W | `EBS-FACE-ASI8214S-W-...` |
| `DHI-ASI8216DA-W` | 133 x 25 x 306 | Nhận diện mặt 8 inch, tĩnh mạch lòng bàn tay, IP65 | 4 Ø4.5: ngang 80, cao 107 và 157; 2 Ø6 ngang 60, cao 107 | `EBS-FACE-ASI8216DA-W-...` |
| `DHI-ASM100`, `DHI-ASM100-V1` | 81.5 x 28.8 x 110.7 | Đầu đăng ký thẻ IC, USB, đặt bàn | đặt bàn | `EBS-DANG-KY-ASM100-...` |
| `DHI-ASM101A` | 70 x 26.9 x 70 | Đầu đăng ký vân tay và thẻ, USB, đặt bàn | đặt bàn | `EBS-DANG-KY-ASM101A-...` |
| `DHI-ASM202` | 40 x 64.6 x 87.6 | Đầu đăng ký vân tay, USB, đặt bàn | đặt bàn | `EBS-DANG-KY-ASM202-...` |

- Bản `-E1`, `-W`, `-D`, `-PW` cùng dáng và cùng chân với bản thường nên chung mẫu: `-E1` khác dung lượng, `-W` thêm Wi-Fi, `-D` đọc thẻ ID 125 kHz, `-PW` cổng mạng có PoE. Riêng `6213S-PW-V1` khác chân đấu (có ngõ ra 12 VDC 1 A) nên có mẫu riêng.
- `7213G`: `-PW` có PoE, `-WG1` và `-WG2` có 4G, chỉ khác băng tần. Điều khiển 2 cửa; ngõ ra 12 VDC 1 A, cấp bằng PoE thì còn 0.5 A.
- `6213D`, `6214D`: chỉ đấu một trong hai RS-485 hoặc Wiegand, gạt công tắc DIP.
- `8216DA-W`: hai hình của hãng in ngược nhau dây RS-485 (vàng, tím). Mẫu vẽ vàng = B, tím = A; đo trước khi đấu.
- Lỗ ghi dấu ≈ trên hình là đo từ nét bản vẽ hãng. Kiểm máy thật trước khi khoan.
- Tên cũ `EBS-FACE-ASI6214-...`, `EBS-FACE-ASI8216-...` còn file cho bản vẽ đã chèn, không dùng cho bản mới.

## Khóa, pát, nút exit, phụ kiện cửa (19 mẫu)
Hình có sẵn: `-CHI-TIET`, `-TRUOC`, `-HONG`, `-DAU-DAY`, `-LAP` hoặc `-LAP-TUONG`; khóa từ thêm `-MA-TU`, chốt rơi thêm `-BAN-NHAN`, pát thêm `-L-TRUOC`, hộp thêm `-TRONG`.

| Mã gốc | Là gì | Kích thước, lỗ bắt (mm) | Block |
|---|---|---|---|
| `DHI-ASF280A` | Khóa từ đơn 280 kg | thân 250 x 26 x 47, má từ 180 x 38 x 11 | `EBS-KHOA-ASF280A-...` |
| `DHI-ASF500B` | Khóa từ đôi 500 kg × 2 | thân 530 x 40 x 71, 2 má từ 180 x 60 x 13 | `EBS-KHOA-ASF500B-...` |
| `DHI-ASF802` | Khóa chốt rơi lắp âm | tấm mặt 205 x 35, sâu 42, chốt Ø16; bản nhận 87 x 24 | `EBS-KHOA-ASF802-...` |
| `ASF808` | Khóa chốt rơi cho cửa kính, lắp nổi | thân 148 x 43 x 39, chốt Ø12.43 x 15.7; bản nhận 148 x 43 x 25 | `EBS-KHOA-ASF808-...` |
| `ASF705` | Khóa ngàm điện, cò bật | tấm mặt 250 x 32 x 3, sâu 32.5; 2 Ø6.8 cách 231 | `EBS-KHOA-ASF705-...` |
| `ASF280ZL` | Pát ZL cho khóa ASF280A, cửa mở vào | L 250 x 28 x 48, Z 180 x 50 x 100 | `EBS-PAT-ASF280ZL-...` |
| `ASF500ZL` | Pát ZL cho khóa ASF500A / ASF500B, cửa mở vào | L 265 x 42 x 70, Z 185 x 60 x 120 | `EBS-PAT-ASF500ZL-...` |
| `ASF900` | Nút nhấn exit nhựa, đời cũ | 86 x 25 x 86; 4 Ø4 cách 69 x 69 | `EBS-NUT-ASF900-...` |
| `DHI-ASF900-V1` | Nút nhấn exit nhựa | 86 x 32 x 86; 4 Ø4.4 cách 66 x 66, 2 rãnh cách 60 | `EBS-NUT-ASF900-V1-...` |
| `ASF905` | Nút nhấn exit inox dáng hẹp, đời cũ | 28 x 30 x 91; 2 Ø4.45 cách 67 | `EBS-NUT-ASF905-...` |
| `DHI-ASF905-V1` | Nút nhấn exit inox dáng hẹp | 30 x 47.9 x 93; 2 Ø4.5 cách 67 | `EBS-NUT-ASF905-V1-...` |
| `ASF908` | Nút exit không chạm, đời cũ (sâu 37) | 86 x 37 x 86; 2 lỗ cách khoảng 63 | `EBS-NUT-ASF908-CU-...` |
| `DHI-ASF908-V1` | Nút exit không chạm, vuông 86 | 86 x 28 x 86; 2 Ø5 cách 60 ngang | `EBS-NUT-ASF908-V1-...` |
| `DHI-ASF909-V1` | Nút exit không chạm, chữ nhật 72 × 115 | 72 x 28 x 115; 2 Ø5 cách 84 dọc | `EBS-NUT-ASF909-V1-...` |
| `ASF921` | Nút đập kính khẩn cấp | 86 x 50 x 86 | `EBS-NUT-ASF921-...` |
| `PBK-814C` | Nút nhấn exit inox vuông 86 | 86 x 26.5 x 86; 2 lỗ cách 60 | `EBS-NUT-PBK-814C-...` |
| `DHI-ARD312` | Cảm biến cửa sắt lắp nổi | cả cặp 37 x 10 x 49.5; lỗ cách 27 x 33.5 | `EBS-TIEP-DIEM-ARD312-...` |
| `DHI-ASB1C-B` | Hộp bộ điều khiển cửa, có nguồn và chỗ ắc quy | 355.5 x 109 x 455.5; 4 lỗ khóa: trên cách 280, dưới cách 190, dọc 315 | `EBS-TU-ASB1C-B-...` |
| `DF-EV3C` | Thẻ Desfire EV3 4K, 13,56 MHz | 85.5 x 54 | `EBS-THE-DF-EV3C-...` |

- Dây khóa từ -V1: đỏ V+, đen V-, vàng NO, trắng COM, xanh dương NC; `280A`, `500B` bắt cầu đấu trong nắp, gạt chọn 12 hoặc 24 V trước khi cấp nguồn.
- Dây `908-V1`, `909-V1`: đỏ 12 VDC, đen GND, vàng NO, trắng COM, cam NC. Dây `802`: đỏ +12 V, đen GND, trắng NO, xanh dương COM. Dây `705`: hai trắng là nguồn 12 VDC, xanh dương NC, cam COM, vàng NO.
- Dây `808`: đỏ +12 V, đen 0 V; báo chốt trắng COM, vàng NC, xanh dương NO; báo cửa xám COM, cam NC, xanh lá NO.
- `280ZL`, `500ZL`: hãng không công bố khoảng cách lỗ, đo pát thật trước khi khoan. `500B`: không có lỗ bắt thân, lỗ má từ ước lượng. `280A`: lỗ theo bản vẽ -V1.
- `ASF900` bản cũ: mặt hông ước lượng, tiếp điểm theo bản -V1. `PBK-814C`: số liệu từ trang đại lý, mặt hông ước lượng.
- `905-V1`: bản vẽ hãng 30 x 93, bảng thông số 28 x 91. `909-V1`: bản vẽ rộng 72, bảng thông số 70. Vẽ theo bản vẽ.
- `ARD312`: bảng thông số 100 VDC, hướng dẫn 30 VDC; lấy 30 VDC.
- `ASF908` bản cũ là `EBS-NUT-ASF908-CU-...`; tên cũ `EBS-NUT-ASF908-TRUOC`, `-HONG`, `-SAU` là bản -V1, chỉ giữ cho bản vẽ đã chèn.
- `EBS-KHOA-ASF802-HONG` từ 2026-12-27 vẽ chốt quay xuống (bản trước quay lên); điểm chèn vẫn ở mặt tấm.
- `HTI-UC300`, `HTI-UC320`, `HTI-UC325`: chưa có tài liệu, chưa vẽ.

## Cổng phân làn và điều khiển từ xa (21 mẫu)
Kích thước dài x rộng x cao thân (mm). Bước là khoảng cách tim hai trụ liền nhau với lối đi 600 (riêng `210Z` là 1200). Mã `-L`, `-D`, `-R` là trụ trái, giữa, phải: n làn cần 1 trụ L, n-1 trụ D, 1 trụ R.

| Mã gốc | Kích thước | Bước | Là gì | Lỗ bắt | Block |
|---|---|---|---|---|---|
| `DHI-ASGB110K-L`, `DHI-ASGB120K-D`, `DHI-ASGB110K-R` | 1200 x 140 x 980 | 740 | Cổng cánh xoay, cánh mica, thân 140 | 4 lỗ 26 x 16: ngang 70, dọc 940 | `EBS-CONG-ASGB110K-...` |
| `DHI-ASGB210Y-L`, `DHI-ASGB220Y-D`, `DHI-ASGB210Y-R` | 1200 x 200 x 980 | 800 | Cổng cánh xoay, cánh mica, thân 200 | 4 lỗ 16 x 36: ngang 120, dọc 778; 2 lỗ 36 x 16 dọc 868 | `EBS-CONG-ASGB210Y-...` |
| `DHI-ASGB210Z-L`, `DHI-ASGB210Z-R`, `DHI-ASGB211Z-L`, `DHI-ASGB211Z-R` | 200 x 200 x 980 | 1400 | Cổng cánh xoay, trụ vuông 200, lối đi 1200 | hãng không cho, lấy dấu theo trụ; mỗi bộ 8 bu lông M12 x 100 | `EBS-CONG-ASGB210Z-...` |
| `DHI-ASGB510Y-R`, `DHI-ASGB511Y-L`, `DHI-ASGB511Y-R`, `DHI-ASGB522Y-D` | 1500 x 200 x 980 | 800 | Cổng cánh xoay, cánh inox, thân 200 | 4 lỗ 16 x 20: ngang 130, dọc 1160 | `EBS-CONG-ASGB510Y-...` |
| `DHI-ASGB610Y-L`, `DHI-ASGB620Y-D`, `DHI-ASGB610Y-R`, `DHI-ASGB611Y-L`, `DHI-ASGB621Y-D`, `DHI-ASGB622Y-D`, `DHI-ASGB611Y-R` | 1500 x 180 x 980 | 780 | Cổng cánh xoay, cánh inox, thân 180 | 4 lỗ 16 x 36: ngang 106, dọc 1360 | `EBS-CONG-ASGB610Y-...` |
| `DHI-ASGB610X-L`, `DHI-ASGB620X-D`, `DHI-ASGB610X-R`, `DHI-ASGB611X-L`, `DHI-ASGB621X-D`, `DHI-ASGB622X-D`, `DHI-ASGB611X-R` | 1500 x 120 x 1000 | 880 | Cổng cánh xoay, cánh mica, thân mỏng 120 | 4 lỗ 16 x 36: ngang 48, dọc 1290; 4 lỗ Ø16 chân mô-tơ ±102.8, ±21.15 | `EBS-CONG-ASGB610X-...` |
| `DHI-ASGB610XH-R` | 1500 x 120 x 1000 | 880 | Cổng cánh xoay, 14 radar, cánh mica, thân 120 | 4 lỗ 16 x 36: ngang 48, dọc 1290; 2 lỗ Ø16 chân mô-tơ ±104 | `EBS-CONG-ASGB610XH-...` |
| `DHI-ASGB624S-D` | 1500 x 120 x 1007.9 | 880 | Cổng cánh xoay liền màn hình nhận diện mặt 7 inch | 4 lỗ 16 x 36: ngang 48, dọc 1289; 2 lỗ Ø16 chân mô-tơ ±102.8 | `EBS-CONG-ASGB624S-...` |
| `DHI-ASGB810X-L`, `DHI-ASGB820X-D`, `DHI-ASGB810X-R`, `DHI-ASGB811X-L`, `DHI-ASGB821X-D`, `DHI-ASGB822X-D`, `DHI-ASGB811X-R` | 1500 x 120 x 1000 | 880 | Cổng cánh xoay, cánh mica, vỏ inox 2.0 mm | 4 lỗ 16 x 36: ngang 40, dọc 1400; 4 lỗ Ø16 chân mô-tơ ±94.5, ±26 | `EBS-CONG-ASGB810X-...` |
| `DHI-ASGB810H-L`, `DHI-ASGB820H-D`, `DHI-ASGB810H-R`, `DHI-ASGB811H-L`, `DHI-ASGB821H-D`, `DHI-ASGB822H-D`, `DHI-ASGB811H-R` | 1500 x 150 x 1000 | 914.6 | Cổng cánh xoay, cánh kính cao 1200, vỏ inox 2 mm | hãng không cho, lấy dấu theo đế | `EBS-CONG-ASGB810H-...` |
| `DHI-ASGB924S-D` | 1500 x 110 x 1000 | 860 | Cổng cánh xoay liền màn hình nhận diện mặt, vỏ nhôm | 4 lỗ 24 x 16: ngang 50, dọc 1424; 2 lỗ Ø16 chân mô-tơ ±104 | `EBS-CONG-ASGB924S-...` |
| `DHI-ASGY110A-L`, `DHI-ASGY120A-D1`, `DHI-ASGY120A-D2`, `DHI-ASGY110A-R1`, `DHI-ASGY110A-R2` | 1200 x 280 x 980 | 880 | Cổng cánh trượt, thân 280 | 4 lỗ 24 x 16: ngang 100, dọc 960 | `EBS-CONG-ASGY110A-...` |
| `DHI-ASGY510C-L` | 1400 x 280 x 980 | 880 | Cổng cánh trượt, thân 280 | 4 lỗ 16 x 36: ngang 100, dọc 1153 | `EBS-CONG-ASGY510C-...` |
| `DHI-ASGG120T` | 1200 x 220 x 980 | 820 | Cổng ba càng, thân cầu 220 | 4 lỗ 24 x 16: ngang 100, dọc 960.6 | `EBS-CONG-ASGG120T-...` |
| `DHI-ASGG520T`, `DHI-ASGG500T` | 1200 x 200 x 980 | 800 | Cổng ba càng, thân cầu 200; 500T là trụ rỗng chặn cuối dãy | 4 lỗ 16 x 20: ngang 120, dọc 990 | `EBS-CONG-ASGG520T-...` |
| `DHI-ASGG120F`, `DHI-ASGG100FL` | 350 x 300 x 950 | 900 | Cổng ba càng trụ đứng, đế liền | 2 lỗ 16 x 25, 2 lỗ 25 x 16: ngang 60, dọc 270 | `EBS-CONG-ASGG120F-...` |
| `DHI-ASGG120B`, `DHI-ASGG100BL` | 350 x 300 x 950 | 900 | Cổng ba càng trụ đứng | 2 lỗ 16 x 25, 2 lỗ 25 x 16: ngang 60, dọc 270 | `EBS-CONG-ASGG120B-...` |
| `DHI-ASGQ220C` | 1300 x 1400 x 2230 | - | Cổng xoay toàn thân 1 làn | 11 lỗ Ø16, khoan theo bản mẫu kèm máy | `EBS-CONG-ASGQ220C-...` |
| `DHI-ASGQ520C` | 1309.2 x 2200 x 2230 | - | Cổng xoay toàn thân 2 làn | 24 lỗ Ø16, khoan theo bản mẫu kèm máy | `EBS-CONG-ASGQ520C-...` |
| `DHI-ASGF002S` | 42 x 23.5 x 95.5 | - | Tay điều khiển từ xa 4 nút cho cổng | cầm tay | `EBS-REMOTE-ASGF002S-...` |
| `DHI-ASGF001R` | 49 x 55, dày 1.6 | - | Bo thu điều khiển từ xa, gắn trong tủ cổng | gắn trong tủ cổng | `EBS-REMOTE-ASGF001R-...` |

- Hình: `-CHI-TIET`, `-TRUOC-L/D/R`, `-HONG`, `-MAT-BANG-L/D/R`, `-MONG`, `-LAP`, `-DAU-DAY`. Ba càng và cổng toàn thân chỉ có `-TRUOC`, `-MAT-BANG`; `520T` thêm `-TRUOC-VO`, `-MAT-BANG-VO` cho trụ rỗng 500T.
- Móng: bu lông nở M12 x 120, lỗ khoan Ø16 sâu 95 (`210Z`: M12 x 100). Ống chờ sâu từ 150, nhô nền từ 50, tách nguồn, đồng bộ, mạng. Vị trí ống trên mặt cắt là minh họa, trừ `610X`, `810X` hãng có cho lỗ luồn dây Ø50.
- `610X`, `810X`, `610XH`, `624S`, `924S`: thân rộng 110 đến 120 nhưng cụm mô-tơ nhô mỗi bên 75 đến 80, nên bước lớn hơn thân cộng lối đi.
- `810H`: bảng thông số ghi trụ đôi rộng 280, đo hình thì trụ giữa rộng khoảng 315 kể cả hai cụm mô-tơ. Hãng không có bản lỗ móng, lấy dấu theo đế máy thật.
- `210Z`: hãng chỉ có hình, đã dựng lại theo tỉ lệ; không có kích thước lỗ. Mỗi làn một cặp L, R.
- `ASGQ220C`, `ASGQ520C`: lỗ đo từ bản mẫu giấy của hãng, khi thi công phải khoan theo bản mẫu kèm máy. Nền bê tông từ C30, dày từ 200. Bu lông hướng dẫn ghi M12 x 120, tờ hướng dẫn nhanh ghi M12 x 100.
- `520C` sâu 1309.2 trên bản vẽ, 1300 trên bảng thông số.
- `ASGB511Y-L`, `511Y-R`, `522Y-D`: không thấy trên trang hãng, vẽ chung mẫu `510Y`; hỏi hãng trước khi đặt.
- `ASGY1XXA` đuôi `D1`, `D2`, `R1`, `R2`: tài liệu hãng không giải thích, hỏi hãng trước khi đặt.
- `810X`: cổng Encoder (C11) nhãn ghi 12 V, mô tả ghi 5 V; đo trước khi đấu.
- `ASGF002S`: A giữ mở, B mở chiều vào, C mở chiều ra; nút thứ tư để ghép nối. Dùng với bo thu `ASGF001R`.
- Tên cũ `EBS-CONG-ASGB210-...` giữ file cho bản vẽ đã chèn, bản mới dùng `EBS-CONG-ASGB210Y-...`.

## Trụ gắn, khóa khác, báo động
| Mã gốc | Kích thước | Là gì | Block |
|---|---|---|---|
| `ASF053-ZJ` | đế D100, cao 228.4 | trụ gắn máy nhận diện | `EBS-TRU-ASF053-TRUOC`, `-HONG`, `-DUOI` |
| `ELOCK-1200L` | thân 265 x 40 x 66, má từ 185 x 17 x 60 | khóa từ | `EBS-KHOA-TU-1200-TRUOC`, `-TREN`, `-MA-TU`, `-LAP-L` |
| `EL-BK-Z1200` | 266 x 46 x 73 | gá ZL cho khóa từ | `EBS-GA-ZL-1200-TRUOC`, `-HONG`, `-LAP` |
| `DHI-ARA11` | 72.9 x 46.2 x 123.9 | còi đèn | `EBS-COI-DEN-ARA11-TRUOC`, `-HONG`, `-SAU` |

Tôn gá Z1200 dày 5 mm là giả định. Lỗ khoan không ghi số trên bản hãng là ước lượng, đo máy thật trước khi khoan.

## Camera bán cầu, cầu không dây
| Mã gốc | Kích thước | Là gì | Block |
|---|---|---|---|
| `DH-IPC-HDBW2249E-S-IL`, `DH-IPC-HDBW2449E-S-IL` | D109.9 x 81 | camera 2 MP, 4 MP, chung vỏ | `EBS-CAM-HDBW2249-HONG`, `-DUOI`, `-DE` |
| `DH-IPC-HDBW3249E-AS-IL` | D111.7 x 89.1 | camera 2 MP | `EBS-CAM-HDBW3249-HONG`, `-DUOI`, `-DE` |
| `DH-WB2-60N-I` | 168 x 88 x 57.6 | cầu không dây thang máy | `EBS-CAU-WB2-60N-TRUOC`, `-HONG`, `-SAU` |
