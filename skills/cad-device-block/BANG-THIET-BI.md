# Bảng thiết bị đã dựng block
Chỉ ghi mã gốc của hãng. **Không** ghi giá, **không** ghi mã đã đổi. Đổi thiết bị thì mở lại datasheet, không suy từ bảng này.

## Camera tìm xe (vỏ chung, rộng 120 x sâu 136 x cao 105; ren M33 x 1.5, lắp đáy máng cáp; PoE/PoE+ hoặc 12 VDC)
| Mã gốc | Số chỗ | Ống kính | Ký hiệu mặt bằng | Mặt dưới 1:1 |
|---|---|---|---|---|
| `ITC214-PH5B-F3-POE` | 2 | 1 x 3.6 mm | `EBS-CAMERA-ITC-02` | `EBS-CAMERA-CT-DUOI-02` |
| `ITC414-PH5B-F2-POE` | 3 | 1 x 2.8 mm | `EBS-CAMERA-ITC-03` | `EBS-CAMERA-CT-DUOI-03` |
| `ITC414-PH5B-TF2-POE` | 6 | 2 ống kính, hai phía | `EBS-CAMERA-ITC-06` | `EBS-CAMERA-CT-DUOI-06` |

Cảm biến: `ITC214` 2 MP, `ITC414` 4 MP. Lỗ trần Ø35.

Nguyên bộ và đấu dây riêng từng mã: `EBS-<mã>-CHI-TIET`, `EBS-<mã>-DAU-DAY` (ví dụ `EBS-ITC414-PH5B-F2-POE-DAU-DAY`). Bản PoE: mỗi camera một cổng PoE+ trên switch, bỏ trống giắc nguồn 12 VDC.

Mặt dùng chung: `EBS-CAMERA-CT-TRUOC`, `-SAU-KIN` (phía không có ống kính), `-HONG`, `-HONG-LOA`, `-TREN`, `-3D`, `-LAP-MANG`.

## Camera tìm xe giải pháp PON, bản nối tầng (không đuôi POE, vỏ và lắp đặt giống bản PoE)
| Mã gốc | Số chỗ | Công suất | Nối tầng theo datasheet | Theo hướng dẫn sử dụng V2.0.0 |
|---|---|---|---|---|
| `ITC214-PH5B-F3` | 2 | < 8.5 W | 6 máy | 8 máy một cảm biến |
| `ITC414-PH5B-F2` | 3 | < 8.5 W | 6 máy | 8 máy một cảm biến |
| `ITC414-PH5B-TF2` | 6 | < 12 W | 4 máy | 4 máy hai cảm biến |

Cùng vỏ 120 x 136 x 105, cùng số cổng và công suất, dùng chung hình: `ITC214-PH5B-F6` (+`-POE`) như `F3`; `ITC414-PH5B-F3` (+`-POE`) như `F2`; `ITC414-PH5B-TF3` (+`-POE`) như `TF2`. Datasheet `TF3` ghi số máy nối tầng chỗ 4 chỗ 6: hỏi hãng.

- Nguyên bộ và đấu dây: `EBS-ITC214-PH5B-F3-...`, `EBS-ITC414-PH5B-F2-...`, `EBS-ITC414-PH5B-TF2-...`. Không vẽ lẫn hai giải pháp PON và PoE trong một sơ đồ.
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

Mặt: `TRUOC`, `SAU`, `TREN`, `LAP-TRAN`; `CHI-TIET`, `DAU-DAY` (1 cáp mạng, nguồn 100-240 VAC riêng); dùng chung `EBS-LED-TRONG-HONG`, `EBS-LED-TRONG-HONG-LAP-TRAN`.

## LED ngoài trời (thân rộng 700, dày 144.1; đế 840 x 260 x 6, 6 lỗ Ø24, bu lông M16 x 150; ô LED 320 x 160; 100-240 VAC, số cổng mạng = số dòng)
| Mã gốc | Số dòng | Cao | Block |
|---|---|---|---|
| `IPMPGI-211AA` | 1 | 2006 | `EBS-LED-NGOAI-1D-...` |
| `IPMPGI-221AB` | 2 | 2006 | `EBS-LED-NGOAI-2D-...` |
| `IPMPGI-231AB` | 3 | 2006 | `EBS-LED-NGOAI-3D-...` |
| `IPMPGI-241AB` | 4 | 2206 | `EBS-LED-NGOAI-4D-...` |
| `IPMPGI-251AB` | 5 | 2406 | `EBS-LED-NGOAI-5D-...` |
| `IPMPGI-261AB` | 6 | 2606 | `EBS-LED-NGOAI-6D-...` |

Mặt: `TRUOC`, `SAU`, `HONG`, `CHI-TIET`, `DAU-DAY` (n dòng thì n cáp mạng); dùng chung `EBS-LED-NGOAI-MAT-BANG`, `-DE`, `-LAP-MONG`. Bản vẽ hãng của `231AB` và `261AB` là ảnh nên vị trí chi tiết trên thân sai số khoảng ±3 mm; kích thước bao theo số hãng ghi.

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

- Nguyên bộ và đấu dây đúng số chân 2-21 trên bo: `EBS-IPMECD-2031-...`, `EBS-IPMECD-2032-...`.
- Mặt theo cỡ cần: `DONG` (cần hạ), `MO` (cần nâng), `MAT-BANG`; dùng chung `EBS-BARRIER-HONG`, `-DE` (4 bu lông M12 x 120, lỗ 195 x 160), `-LAP-SAN`. Vẽ cần phải, cần trái dùng `MIRROR`.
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

## Switch theo mã (115 mẫu, 197 mã)
Vẽ 2026-12-27. Hình: `-TRUOC`, `-SAU`, `-HONG`, `-NGUON`, `-MAT-BANG`, `-CHI-TIET` (nguyên bộ có kích thước, bảng mã, ghi chú). Máy 19 inch có tai rack, điểm chèn mép trái thân, giữa U. Mẫu trùng tên với bộ cũ ở trên thì mặt sau là `-LUNG`, mặt nguồn là `-HONG-NGUON`; bộ cũ giữ nguyên cho bản vẽ đã chèn. Dấu (*): hãng không có bản vẽ, kích thước bao đúng còn vị trí cổng vẽ theo ảnh.

### Switch PoE

**4 port, dòng CS**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CS4005-4GT-36`, `DH-CS4005-4GT-60`, `DH-CS4005-4ET1GT-36`, `DH-CS4005-4ET1GT-60` | 115 x 84 x 27 | 5 RJ45 (4 PoE, tổng 36/60 W) | `EBS-SWITCH-CS4005-4GT-36-...` |
| `DH-CS4006-4GT-36`, `DH-CS4006-4GT-60-V2`, `DH-CS4006-4GT-60`, `DH-CS4006-4ET2GT-36`, `DH-CS4006-4ET2GT-60` | 115 x 84 x 27 | 6 RJ45 (4 PoE, tổng 36/60 W) | `EBS-SWITCH-CS4006-4GT-36-...` |
| `DH-CS4006-4ET-60` | 130 x 90 x 26 | 6 RJ45 (4 PoE, tổng 60 W) | `EBS-SWITCH-CS4006-4ET-60-...` |
| `DH-CS4006-4ET2ET-60` | 130 x 90 x 26 | 6 RJ45 (4 PoE, tổng 60 W) | `EBS-SWITCH-CS4006-4ET2ET-60-...` |

**4 port, dòng PFS**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-PFS3005-4ET-36` | 170 x 100 x 35 | 5 RJ45 (4 PoE, tổng 36 W) (*) | `EBS-SWITCH-PFS3005-4ET-36-...` |
| `DH-PFS3005-4ET-60` | 130 x 85 x 26 | 5 RJ45 (4 PoE, tổng 60 W) | `EBS-SWITCH-PFS3005-4ET-60-...` |
| `DH-PFS3005-4GT-36` | 170 x 100 x 35 | 5 RJ45 (4 PoE, tổng 36 W) | `EBS-SWITCH-PFS3005-4GT-36-...` |
| `DH-PFS3006-4ET-36` | 194 x 108.1 x 35 | 6 RJ45 (4 PoE, tổng 36 W) | `EBS-SWITCH-PFS3006-4ET-36-...` |
| `DH-PFS3006-4GT-60`, `DH-PFS3006-4ET-60` | 130 x 85 x 26 | 6 RJ45 (4 PoE, tổng 60 W) | `EBS-SWITCH-PFS3006-4GT-60-...` |

**6, 8 port, dòng CS, S**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CS4008-6GT-90` | 160 x 88.1 x 27 | 8 RJ45 (6 PoE, tổng 90 W) | `EBS-SWITCH-CS4008-6GT-90-...` |
| `DH-CS4009-8GT-60`, `DH-CS4009-8GT-110`, `DH-CS4009-8ET1GT-60`, `DH-CS4009-8ET1GT-110` | 184.6 x 103.3 x 27 | 9 RJ45 (8 PoE, tổng 60/110 W) | `EBS-SWITCH-CS4009-8GT-60-...` |
| `DH-CS4010-8ET-60`, `DH-CS4010-8ET-110` | 190 x 106 x 30 | 10 RJ45 (8 PoE, tổng 60/110 W) | `EBS-SWITCH-CS4010-8ET-60-...` |
| `DH-CS4010-8GT-110-V2`, `DH-CS4010-8GT-60-V2`, `DH-CS4010-8GT-60`, `DH-CS4010-8GT-110`, `DH-CS4010-8ET2GT-60`, `DH-CS4010-8ET2GT-110` | 184.6 x 103.3 x 27 | 10 RJ45 (8 PoE, tổng 60/110 W) | `EBS-SWITCH-CS4010-8GT-110-V2-...` |
| `DH-CS4210-8GT-110` | 184.6 x 103.3 x 27 | 8 RJ45 (8 PoE, tổng 110 W) + 2 SFP | `EBS-SWITCH-CS4210-8GT-110-...` |
| `DH-S4100-8ET2GT-96-C` | 190 x 100 x 30 | 10 RJ45 (8 PoE, tổng 96 W) | `EBS-SWITCH-S4100-8ET2GT-96-C-...` |
| `DH-S4210-8GT-110` | 240 x 104 x 28 | 8 RJ45 (8 PoE, tổng 110 W) + 2 SFP | `EBS-SWITCH-S4210-8GT-110-...` |
| `DH-S4210-8MGT-375` | 300 x 260 x 43.65 | 8 RJ45 (8 PoE, tổng 375 W) + 2 SFP+ | `EBS-SWITCH-S4210-8MGT-375-...` |

**8 port, dòng PFS3**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-PFS3008-8ET-60`, `DH-PFS3008-8GT-60`, `DH-PFS3008-8GT-96` | 190 x 100 x 30 | 8 RJ45 (4 PoE, tổng 60/96 W) | `EBS-SWITCH-PFS3008-8ET-60-...` |
| `DH-PFS3009-8ET-65` | 205 x 115 x 35 | 9 RJ45 (8 PoE, tổng 65 W) (*) | `EBS-SWITCH-PFS3009-8ET-65-...` |
| `DH-PFS3009-8ET-96` | 190 x 100 x 30 | 9 RJ45 (8 PoE, tổng 96 W) | `EBS-SWITCH-PFS3009-8ET-96-...` |
| `DH-PFS3010-8ET-65` | 242.5 x 122.9 x 35 | 10 RJ45 (8 PoE, tổng 65 W) | `EBS-SWITCH-PFS3010-8ET-65-...` |
| `DH-PFS3010-8GT-65` | 243 x 118 x 35 | 10 RJ45 (8 PoE, tổng 65 W) | `EBS-SWITCH-PFS3010-8GT-65-...` |
| `DH-PFS3010-8ET-96`, `DH-PFS3010-8GT-96` | 190 x 100 x 30 | 10 RJ45 (8 PoE, tổng 96 W) | `EBS-SWITCH-PFS3010-8ET-96-...` |
| `DH-PFS3110-8GT-65` | 243 x 118 x 35 | 9 RJ45 (8 PoE, tổng 65 W) + 1 SFP | `EBS-SWITCH-PFS3110-8GT-65-...` |
| `DH-PFS3110-8ET1GT1GF-96` | 240 x 105 x 28 | 9 RJ45 (8 PoE, tổng 96 W) + 1 SFP | `EBS-SWITCH-PFS3110-8ET1GT1GF-96-...` |
| `DH-PFS3210-8ET2GF-96` | 240 x 105 x 28 | 10 RJ45 (8 PoE, tổng 96 W) + 2 SFP | `EBS-SWITCH-PFS3210-8ET2GF-96-...` |

**8, 16 port, dòng PFS4**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-PFS4212-8GT-110`, `DH-PFS4212-8GT-96` | 220 x 135 x 30 | 10 RJ45 (8 PoE, tổng 96/110 W) + 2 SFP | `EBS-SWITCH-PFS4212-8GT-110-...` |
| `DH-PFS4210-8GT-150` | 340 x 200 x 44 | 8 RJ45 (8 PoE, tổng 150 W) + 2 SFP (*) | `EBS-SWITCH-PFS4210-8GT-150-...` |
| `DH-PFS4218-16ET-190`, `DH-PFS4218-16ET-240` | 440 x 300 x 44 | 18 RJ45 (16 PoE, tổng 190/240 W) + 2 SFP | `EBS-SWITCH-PFS4218-16ET-190-...` |
| `DH-PFS4218-16GT-130`, `DH-PFS4218-16GT-230` | 440 x 185.8 x 44 | 18 RJ45 (16 PoE, tổng 130/230 W) + 2 SFP | `EBS-SWITCH-PFS4218-16GT-130-...` |
| `DH-PFS4218-16GT-190`, `DH-PFS4218-16GT-240` | 440 x 300 x 44 | 16 RJ45 (16 PoE, tổng 190/240 W) + 2 SFP (*) | `EBS-SWITCH-PFS4218-16GT-190-...` |
| `DH-PFS4420-16GT-240` | 440 x 330 x 44 | 16 RJ45 (16 PoE, tổng 240 W) + 4 SFP (*) | `EBS-SWITCH-PFS4420-16GT-240-...` |

**16 port, dòng CS, S, PFS3**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CS4220-16GT-135-V2`, `DH-CS4220-16GT-190-V2`, `DH-CS4220-16GT-240-V2`, `DH-CS4220-16GT-135`, `DH-CS4220-16GT-190`, `DH-CS4220-16GT-240`, `DH-CS4218-16ET-135-V2`, `DH-CS4218-16ET-190-V2`, `DH-CS4218-16ET-240-V2`, `DH-CS4218-16ET-135`, `DH-CS4218-16ET-190`, `DH-CS4218-16ET-240` | 440 x 228.81 x 43.65 | 18 RJ45 (16 PoE, tổng 135/190/240 W) + 2 SFP | `EBS-SWITCH-CS4220-16GT-135-V2-...` |
| `DH-S3220-16GT-190`, `DH-S3218-16ET-135`, `DH-S3218-16ET-190`, `DH-S3218-16ET-240` | 440 x 220 x 44 | 18 RJ45 (16 PoE, tổng 135/190/240 W) + 2 SFP | `EBS-SWITCH-S3220-16GT-190-...` |
| `DH-S4220-16GT-240`, `DH-S4220-16GT-190` | 440 x 300 x 44 | 18 RJ45 (16 PoE, tổng 190/240 W) + 2 SFP | `EBS-SWITCH-S4220-16GT-240-...` |
| `DH-PFS3016-16GT-190` | 285 x 104.6 x 28 | 16 RJ45 (16 PoE, tổng 190 W) | `EBS-SWITCH-PFS3016-16GT-190-...` |
| `DH-PFS3117-16ET-135` | 340 x 200 x 43 | 17 RJ45 (16 PoE, tổng 135 W) + 1 SFP (*) | `EBS-SWITCH-PFS3117-16ET-135-...` |
| `DH-PFS3218-16GT-135` | 285 x 189.5 x 43.7 | 16 RJ45 (16 PoE, tổng 135 W) + 2 SFP | `EBS-SWITCH-PFS3218-16GT-135-...` |
| `DH-PFS3220-16GT-190`, `DH-PFS3220-16GT-240` | 440 x 300 x 44 | 18 RJ45 (16 PoE, tổng 190/240 W) + 2 SFP | `EBS-SWITCH-PFS3220-16GT-190-...` |

**24, 48 port, dòng CS, S**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CS4228-24GT-240-V2`, `DH-CS4228-24GT-375-V2`, `DH-CS4228-24GT-240`, `DH-CS4228-24GT-375`, `DH-CS4226-24ET-240-V2`, `DH-CS4226-24ET-375-V2`, `DH-CS4226-24ET-240`, `DH-CS4226-24ET-375` | 440 x 228.81 x 43.65 | 26 RJ45 (24 PoE, tổng 240/375 W) + 2 SFP | `EBS-SWITCH-CS4228-24GT-240-V2-...` |
| `DH-S3228-24GT-240`, `DH-S3226-24ET-240`, `DH-S3226-24ET-375` | 440 x 220 x 44 | 26 RJ45 (24 PoE, tổng 240/375 W) + 2 SFP | `EBS-SWITCH-S3228-24GT-240-...` |
| `DH-S4228-24GT-240`, `DH-S4228-24GT-360` | 440 x 300 x 44 | 26 RJ45 (24 PoE, tổng 240/360 W) + 2 SFP | `EBS-SWITCH-S4228-24GT-240-...` |
| `DH-S5428-24GT4XF-360` | 440 x 306 x 44 | 24 RJ45 (24 PoE, tổng 360 W) + 4 SFP+ | `EBS-SWITCH-S5428-24GT4XF-360-...` |
| `DH-S5452-48GT4XF-400`, `DH-S5452-48GT4XF-750`, `DH-S5452-48GT4XF` | 440 x 391 x 44 | 48 RJ45 (48 PoE, tổng 400/750 W) + 4 SFP+ | `EBS-SWITCH-S5452-48GT4XF-400-...` |

**24 port, dòng PFS**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-PFS3226-24ET-240` | 440 x 300 x 44 | 26 RJ45 (24 PoE, tổng 240 W) + 2 SFP | `EBS-SWITCH-PFS3226-24ET-240-...` |
| `DH-PFS3228-24GT-240`, `DH-PFS3228-24GT-360` | 440 x 300 x 44 | 26 RJ45 (24 PoE, tổng 240/360 W) + 2 SFP | `EBS-SWITCH-PFS3228-24GT-240-...` |
| `DH-PFS4226-24ET-240`, `DH-PFS4226-24ET-360` | 440 x 300 x 44 | 26 RJ45 (24 PoE, tổng 240/360 W) + 2 SFP | `EBS-SWITCH-PFS4226-24ET-240-...` |
| `DH-PFS4226-24GT-230`, `DH-PFS4226-24GT-370` | 440 x 290.7 x 43.3 | 26 RJ45 (24 PoE, tổng 230/370 W) + 2 SFP | `EBS-SWITCH-PFS4226-24GT-230-...` |
| `DH-PFS4226-24GT-240`, `DH-PFS4226-24GT-360` | 440 x 300 x 44 | 24 RJ45 (24 PoE, tổng 240/360 W) + 2 SFP (*) | `EBS-SWITCH-PFS4226-24GT-240-...` |
| `DH-PFS4428-24GT-370` | 440 x 330 x 44 | 24 RJ45 (24 PoE, tổng 370 W) + 4 SFP (*) | `EBS-SWITCH-PFS4428-24GT-370-...` |

**PoE đường dài**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-PFT1500` | 150 x 100 x 30 | 5 RJ45 (4 PoE, tổng 90 W) | `EBS-SWITCH-PFT1500-...` |
| `DH-LR2110-8ET-120` | 150 x 100 x 42 | 9 RJ45 (8 PoE, tổng 120 W) + 1 SFP | `EBS-SWITCH-LR2110-8ET-120-...` |
| `DH-LR2218-16ET-240` | 440 x 300 x 44 | 18 RJ45 (16 PoE, tổng 240 W) + 2 SFP | `EBS-SWITCH-LR2218-16ET-240-...` |
| `DH-LR2226-24ET-360` | 440 x 300 x 44 | 26 RJ45 (24 PoE, tổng 360 W) + 2 SFP | `EBS-SWITCH-LR2226-24ET-360-...` |

### Switch không PoE, quang, công nghiệp

**Để bàn, không PoE**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-SF1005L` | 86.4 x 52 x 24 | 5 RJ45 | `EBS-SWITCH-SF1005L-...` |
| `DH-PFS3008-8ET-L`, `DH-PFS3008-8GT-L`, `DH-SF1008L` | 132.9 x 62.4 x 24 | 8 RJ45 | `EBS-SWITCH-PFS3008-8ET-L-...` |
| `DH-PFS3008-8GT` | 133.5 x 56 x 22 | 8 RJ45 | `EBS-SWITCH-PFS3008-8GT-...` |
| `DH-CS4006-4GT` | 130 x 90 x 26 | 6 RJ45 | `EBS-SWITCH-CS4006-4GT-...` |
| `DH-CS4210-8GT` | 190 x 106 x 30 | 8 RJ45 + 2 SFP | `EBS-SWITCH-CS4210-8GT-...` |
| `DH-AS4300-8GT2GF` | 266 x 161 x 43.6 | 8 RJ45 + 2 SFP | `EBS-SWITCH-AS4300-8GT2GF-...` |

**16 port, không PoE**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CS4220-16GT` | 440 x 164 x 44 | 18 RJ45 + 2 SFP | `EBS-SWITCH-CS4220-16GT-...` |
| `DH-S3016-16GT` | 294 x 119 x 44 | 16 RJ45 | `EBS-SWITCH-S3016-16GT-...` |
| `DH-SG1016` | 440 x 155 x 43.7 | 16 RJ45 | `EBS-SWITCH-SG1016-...` |
| `DH-SG4020` | 440 x 163.85 x 43.65 | 18 RJ45 + 2 SFP | `EBS-SWITCH-SG4020-...` |
| `DH-PFS3016-16GT-M` | 235 x 103 x 27 | 16 RJ45 | `EBS-SWITCH-PFS3016-16GT-M-...` |
| `DH-PFS3016-16GT` | 294 x 178 x 44 | 16 RJ45 (*) | `EBS-SWITCH-PFS3016-16GT-...` |
| `DH-AS4300-16GT4GF` | 330 x 230 x 44 | 16 RJ45 + 4 SFP | `EBS-SWITCH-AS4300-16GT4GF-...` |

**24 port, không PoE**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CS4228-24GT` | 440 x 164 x 44 | 26 RJ45 + 2 SFP | `EBS-SWITCH-CS4228-24GT-...` |
| `DH-S3024-24GT` | 294 x 119 x 44 | 24 RJ45 | `EBS-SWITCH-S3024-24GT-...` |
| `DH-SG1024` | 440 x 155 x 43.7 | 24 RJ45 | `EBS-SWITCH-SG1024-...` |
| `DH-SG4028` | 440 x 163.85 x 43.65 | 26 RJ45 + 2 SFP | `EBS-SWITCH-SG4028-...` |
| `DH-PFS3024-24GT` | 294 x 178 x 44 | 24 RJ45 (*) | `EBS-SWITCH-PFS3024-24GT-...` |

**24, 48 port, uplink 10G**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-SG5028X`, `DH-S5428-24GT4XF` | 440 x 308.3 x 44 | 24 RJ45 + 4 SFP+ | `EBS-SWITCH-SG5028X-...` |
| `DH-PFS5428-24GT` | 440 x 300 x 44 | 24 RJ45 + 4 SFP+ | `EBS-SWITCH-PFS5428-24GT-...` |
| `DH-AS5500-24GT4XF` | 440 x 160 x 43.6 | 24 RJ45 + 4 SFP+ | `EBS-SWITCH-AS5500-24GT4XF-...` |
| `DH-AS5600-24GT4XF` | 440 x 400 x 43.6 | 24 RJ45 + 8 SFP + 4 SFP+ | `EBS-SWITCH-AS5600-24GT4XF-...` |
| `DH-S5500-48GT4XF-E` | 482.6 x 300 x 43.6 | 48 RJ45 + 4 SFP+ | `EBS-SWITCH-S5500-48GT4XF-E-...` |
| `DH-S5600-48GT4XF` | 440 x 360 x 43.6 | 48 RJ45 + 4 SFP+ (*) | `EBS-SWITCH-S5600-48GT4XF-...` |
| `DH-S6452-48GT4XF` | 440 x 370 x 44 | 48 RJ45 + 4 SFP+ | `EBS-SWITCH-S6452-48GT4XF-...` |

**Quang SFP**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-S5428-12GF12GT4XF` | 440 x 164 x 44 | 12 RJ45 + 12 SFP + 4 SFP+ | `EBS-SWITCH-S5428-12GF12GT4XF-...` |
| `DH-S5436-24GF8GT4XF`, `DH-SG5036FX` | 440 x 308.3 x 44 | 8 RJ45 + 24 SFP + 4 SFP+ | `EBS-SWITCH-S5436-24GF8GT4XF-...` |
| `DH-PFS5936-24GF8GT4XF` | 440 x 304 x 44 | 8 RJ45 + 24 SFP + 4 SFP+ | `EBS-SWITCH-PFS5936-24GF8GT4XF-...` |
| `DH-AS5600-24GF4XF-V2`, `DH-AS5600-24GF4XF`, `DH-S5500-24GF4XF-E` | 440 x 400 x 43.6 | 8 RJ45 + 24 SFP + 4 SFP+ | `EBS-SWITCH-AS5600-24GF4XF-V2-...` |
| `DH-AS5600-48GF4XF-V2`, `DH-AS5600-48GF4XF` | 440 x 400 x 43.6 | 2 RJ45 + 48 SFP + 4 SFP+ | `EBS-SWITCH-AS5600-48GF4XF-V2-...` |
| `DH-AS5500-48GF4XF` | 440 x 400 x 43.6 | 2 RJ45 + 48 SFP + 4 SFP+ | `EBS-SWITCH-AS5500-48GF4XF-...` |
| `DH-AS6600-24XF2QF-V2`, `DH-AS6600-24XF2QF` | 440 x 385 x 43.6 | 24 SFP+ + 2 QSFP | `EBS-SWITCH-AS6600-24XF2QF-V2-...` |
| `DH-S6500-48XF2QF` | 440 x 360 x 43.6 | 48 SFP+ + 2 QSFP (*) | `EBS-SWITCH-S6500-48XF2QF-...` |

**Khung lõi**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-S7803` | 436 x 420 x 216 | khung lõi, tủ khung rời card | `EBS-SWITCH-S7803-...` |
| `DH-S7806` | 436 x 420 x 575 | khung lõi, tủ khung rời card | `EBS-SWITCH-S7806-...` |
| `DH-S10506` | 440 x 520 x 442 | khung lõi, tủ khung rời card | `EBS-SWITCH-S10506-...` |
| `DH-S10508` | 440 x 640 x 531 | khung lõi, tủ khung rời card | `EBS-SWITCH-S10508-...` |

**Công nghiệp, 2, 4 port**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CHS4106-4ET-60`, `DH-CHS4106-4ET` | 154.3 x 110.4 x 30 | 5 RJ45 (4 PoE, tổng 60 W) + 1 SFP | `EBS-SWITCH-CHS4106-4ET-60-...` |
| `DH-CHS4206-4ET-60`, `DH-CHS4206-4ET-90`, `DH-CHS4206-4GT-90`, `DH-CHS4206-4GT-60` | 154.3 x 110.4 x 30 | 4 RJ45 (4 PoE, tổng 60/90 W) + 2 SFP | `EBS-SWITCH-CHS4206-4ET-60-...` |
| `DH-HS4408-4ET-60`, `DH-HS4408-4ET-96` | 152.9 x 110.4 x 42 | 4 RJ45 (4 PoE, tổng 60/96 W) + 4 SFP | `EBS-SWITCH-HS4408-4ET-60-...` |
| `DH-HS4208-4GT-60`, `DH-HS4208-4GT-90` | 42 x 123.6 x 162 | 6 RJ45 (4 PoE, tổng 60/90 W) + 2 SFP | `EBS-SWITCH-HS4208-4GT-60-...` |
| `DH-IS4204-2GT-120`, `DH-PFS4204-2GT-DP` | 53.5 x 94.4 x 135 | 2 RJ45 (2 PoE, tổng 120 W) + 2 SFP | `EBS-SWITCH-IS4204-2GT-120-...` |
| `DH-IS4207-4GT-120`, `DH-PFS4207-4GT-DP` | 53.5 x 94.4 x 135 | 5 RJ45 (4 PoE, tổng 120 W) + 2 SFP | `EBS-SWITCH-IS4207-4GT-120-...` |
| `DH-PFS4307-4ET-96` | 150 x 110 x 42 | 4 RJ45 (4 PoE, tổng 96 W) + 3 SFP | `EBS-SWITCH-PFS4307-4ET-96-...` |
| `DH-PFS3206-4P-96`, `DH-PFS3206-4P-120`, `DH-PFS4206-4P-96`, `DH-PFS4206-4P-120` | 30 x 100 x 150 | 4 RJ45 (4 PoE, tổng 96/120 W) + 2 SFP (*) | `EBS-SWITCH-PFS3206-4P-...` |
| `DH-PFS3106-4T` | 30 x 100 x 150 | 5 RJ45 + 1 SFP (*) | `EBS-SWITCH-PFS3106-4T-...` |

**Công nghiệp, 8 port**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-CHS4110-8ET-110`, `DH-CHS4110-8ET` | 154.4 x 110.4 x 42 | 9 RJ45 (8 PoE, tổng 110 W) + 1 SFP | `EBS-SWITCH-CHS4110-8ET-110-...` |
| `DH-CHS4110-8ET-90-F` | 158 x 35 x 130 | 10 RJ45 (8 PoE, tổng 90 W) + 1 SFP | `EBS-SWITCH-CHS4110-8ET-90-F-...` |
| `DH-PFS3111-8ET-96-F` | 158 x 25 x 130 | 10 RJ45 (8 PoE, tổng 96 W) + 1 SFP (*) | `EBS-SWITCH-PFS3111-8ET-96-F-...` |
| `DH-CHS4210-8GT-110` | 162 x 122 x 42 | 8 RJ45 (8 PoE, tổng 110 W) + 2 SFP | `EBS-SWITCH-CHS4210-8GT-110-...` |
| `DH-CHS4212-8GT-110`, `DH-CHS4212-8GT` | 162 x 122 x 42 | 10 RJ45 (8 PoE, tổng 110 W) + 2 SFP | `EBS-SWITCH-CHS4212-8GT-110-...` |
| `DH-CHS4412-8GT-125` | 162 x 122 x 42 | 8 RJ45 (8 PoE, tổng 125 W) + 4 SFP | `EBS-SWITCH-CHS4412-8GT-125-...` |
| `DH-HS4412-8ET-96`, `DH-HS4412-8ET-120` | 152.9 x 110.4 x 42 | 8 RJ45 (8 PoE, tổng 96/120 W) + 4 SFP | `EBS-SWITCH-HS4412-8ET-96-...` |
| `DH-HS4210-8GT-90`, `DH-HS4210-8GT-110` | 42 x 123.6 x 162 | 8 RJ45 (8 PoE, tổng 90/110 W) + 2 SFP | `EBS-SWITCH-HS4210-8GT-90-...` |
| `DH-IS4210-8GT-120`, `DH-PFS4210-8GT-DP` | 53.5 x 125 x 175 | 8 RJ45 (8 PoE, tổng 120 W) + 2 SFP | `EBS-SWITCH-IS4210-8GT-120-...` |

**Công nghiệp khác, đổi quang**

| Mã gốc (chung một mẫu) | Rộng x sâu x cao | Cổng | Block |
|---|---|---|---|
| `DH-PFS4410-6GT-DP`, `DH-IS4410-6GT-120` | 53.5 x 125 x 175 | 6 RJ45 (6 PoE, tổng 120 W) + 4 SFP | `EBS-SWITCH-PFS4410-6GT-DP-...` |
| `DH-HS4420-16GT-190` | 64.8 x 123.4 x 171 | 16 RJ45 (16 PoE, tổng 190 W) + 4 SFP | `EBS-SWITCH-HS4420-16GT-190-...` |
| `DH-IS4420-16GT-240`, `DH-PFS4420-16GT-DP` | 75 x 125.4 x 175 | 16 RJ45 (16 PoE, tổng 240 W) + 4 SFP | `EBS-SWITCH-IS4420-16GT-240-...` |
| `DH-PFS3409-4GT` | 42 x 110 x 150 | 5 RJ45 + 4 SFP (*) | `EBS-SWITCH-PFS3409-4GT-...` |
| `DH-PFS3211-8GT` | 42 x 110 x 150 | 9 RJ45 + 2 SFP (*) | `EBS-SWITCH-PFS3211-8GT-...` |
| `DH-PFS3102-1T` | 30 x 100 x 150 | 1 RJ45 + 1 SFP (*) | `EBS-SWITCH-PFS3102-1T-...` |

Cần hỏi hãng trước khi đặt hay vẽ:
- Chưa có tài liệu, chưa vẽ: `DH-S4412-8GT4MF-190`, `DH-S4420-16GT4MF-190/240`, `DH-S4428-24GT4GF`, `DH-S4428-24GT4MF-240/375`, `DH-S5436-24GT8GF4XF-840`, `DH-S5452-48GT4XF-840`, `DH-S6436-24GF8GT4XF`, `DH-S6436-24GT8GF4XF`, `PFS3218-16ET-135`, card và nguồn rời của `S78xx`, `S105xx`.
- `S3016-16GT`, `S3024-24GT`: tổng 16 và 24 cổng đã gồm 2 cổng uplink. `PFS3409-4GT` có 5 cổng đồng, `PFS3211-8GT` có 9 cổng đồng, không khớp số trong tên.
- Độ sâu trên bản vẽ lệch bảng thông số ở `AS6600-24XF2QF`, `S5500-48GT4XF-E`, `CHS4110-8ET-90-F`, `S10506`, `S10508` và vài loại nhỏ; khối `-CHI-TIET` có ghi cả hai số.

## Đồ mạng đúng mã

**PFM3973M, đúng mã**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `PFM3973M-6U-24`, `PFM3973M-5EU-24` | 482.6 x 44 x 88.5 | Patch panel 24 cổng Cat6 UTP | `EBS-MANG-PFM3973M-6U-24-...` |
| `PFM3973M-6F-24`, `PFM3973M-5EF-24` | 482.6 x 44.2 x 130 | Patch panel 24 cổng Cat6 FTP | `EBS-MANG-PFM3973M-6F-24-...` |
| `PFM3973M-6U-48` | 482.6 x 88.4 x 90.7 | Patch panel 48 cổng Cat6 UTP | `EBS-MANG-PFM3973M-6U-48-...` |
| `PFM3973M-24` | 482.5 x 44 x 106.6 | Patch panel trống 24 cổng UTP | `EBS-MANG-PFM3973M-24-...` |
| `PFM3973M-48` | 482.6 x 88.5 x 96.2 | Patch panel trống 48 cổng UTP | `EBS-MANG-PFM3973M-48-...` |

**Quản lý cáp**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `PFM3974-12` | 482.6 x 44.7 x 44.7 | Thanh quản lý cáp, Rack 19", 1U, 12 khe | `EBS-MANG-PFM3974-12-...` |
| `PFM3974-24` | 482.6 x 44 x 68.5 | Thanh quản lý cáp, Rack 19", 1U, 24 khe | `EBS-MANG-PFM3974-24-...` |

**Nhân mạng, dây nhảy đúng mã**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `PFM3970-6U`, `PFM3970-5EU` | 16.8 x 22.4 x 29.7 | Nhân mạng Cat6 UTP 180° | `EBS-MANG-PFM3970-6U-...` |
| `PFM3970-6U-1`, `PFM3970-6AU-1` | 20.7 x 22.1 x 35.3 | Nhân mạng Cat6 UTP 90° | `EBS-MANG-PFM3970-6U-1-...` |
| `PFM3970-6U-2`, `PFM3970-6AU-2` | 16.9 x 23.3 x 37.4 | Nhân mạng Cat6 UTP 180° | `EBS-MANG-PFM3970-6U-2-...` |
| `PFM3970-6F` | 16.6 x 22.6 x 32.5 | Nhân mạng Cat6 FTP 180° | `EBS-MANG-PFM3970-6F-...` |
| `PFM3972-6U-02`, `PFM3972-6U-03`, `PFM3972-6U-05`, `PFM3972-6U-06`, `PFM972-6U-1`, `PFM972-6U-2`, `PFM972-6U-3`, `PFM3972-6AU-1`, `PFM3972-5EU-1` | 117.3 x 14.4 | Dây nhảy RJ45 Cat5e, Cat6, Cat6A, 0.2 đến 3 m (*) | `EBS-MANG-DAY-NHAY-RJ45-...` |

**Module quang**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `GSFP-1310-20-SMF`, `GSFP-850-MMF` | 13.9 x 12.3 x 56.2 | Module quang, 1 Gbps, SMF, 2 sợi, 1310 nm, LC, 20 km | `EBS-MANG-GSFP-1310-20-SMF-...` |
| `GSFP-1310T-20-SMF` | 13.7 x 12.1 x 55.5 | Module quang, 1 Gbps, SMF, 1 sợi, TX 1310/RX 1550 nm, LC, 20 km | `EBS-MANG-GSFP-1310T-20-SMF-...` |

**WB2 V2, PFWB5, bộ quang điện**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `WB2-60N-I-V2` | 86 x 168.3 x 42.5 | Cầu nối Wi-Fi, 2.4 GHz, 500 m; nguồn 12 VDC, 0.5 A hoặc PoE thụ động 12 V | `EBS-MANG-WB2-60N-I-V2-...` |
| `PFWB5-30n` | 97.3 x 128 x 39.4 | Cầu nối Wi-Fi, 5 GHz, 3000 m; nguồn 100–240 VAC, PoE đầu vào 24 V/0.5 A (*) | `EBS-MANG-PFWB5-30N-...` |
| `OTE100T-G`, `OTE100R-G` | 70 x 26 x 104.6 | Bộ chuyển đổi quang điện, 1 Gbps, SMF, SC, TX 1310/RX 1550 nm, 20 km; nguồn 5–12 VDC | `EBS-MANG-OTE100T-G-...` |

- `PFWB5-30n` cấp nguồn PoE thụ động 24 V, không cắm vào switch PoE chuẩn 48 V.
- `PFM3973M-48`: bảng thông số ghi sâu 86.2, bản vẽ đo được 96.2.
- Đuôi mã dây nhảy là chiều dài.

## Chuông hình (35 mẫu, 55 mã)
Thêm hình `-DAY` (nhìn dưới), `-DAU-DAY` (đủ tên chân).

**Màn hình VTH2, VTH5**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `VTH2621G-WP`, `VTH2621G-P`, `VTH5321GB-W`, `VTH5321GW-W` | 189.6 x 134.6 x 26 | Màn hình trong nhà, 7" TFT, Wi-Fi, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH2621G-...` |
| `VTH5721A-WP`, `SCP3022A-B-S`, `SCP3022A-B-S-E1` | 176.2 x 103.1 x 18.6 | Màn hình trong nhà, 7 inch, Wi-Fi, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH5721A-WP-...` |
| `VTH5721A-WP-F`, `SCP3022A-B`, `SCP3024A-B` | 176.2 x 103.1 x 32.2 | Màn hình trong nhà, 7 inch, Wi-Fi, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH5721A-WP-F-...` |
| `VTH5421HB`, `VTH5421HW` | 189 x 130 x 26.9 | Màn hình trong nhà, 7" TFT, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH5421HB-...` |
| `VTH5341G-W` | 260.6 x 170 x 25.4 | Màn hình trong nhà, 10 inch TFT LCD, Wi-Fi, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH5341G-W-...` |
| `VTH5441G` | 260 x 170 x 28.1 | Màn hình trong nhà, 10 inch TFT LCD, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH5441G-...` |
| `VTH5744A-WP-F`, `SCP3044A-BZ` | 246.5 x 156.1 x 33 | Màn hình trong nhà, 10.1 inch, Wi-Fi, analog 4 dây, PoE; nguồn 12 VDC 1.5 A / PoE | `EBS-CHUONG-VTH5744A-WP-F-...` |

**Màn hình VTH8**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `VTH8A21KMS-CW` | 185 x 147 x 23.3 | Màn hình trong nhà, 7", 2 MP, Wi-Fi, PoE; nguồn 12–24 VDC, 1 A; PoE tiêu chuẩn | `EBS-CHUONG-VTH8A21KMS-CW-...` |
| `VTH8A21KMS-W` | 185 x 147 x 23.3 | Màn hình trong nhà, 7", Wi-Fi, PoE; nguồn 12–24 VDC, 1 A; PoE tiêu chuẩn | `EBS-CHUONG-VTH8A21KMS-W-...` |
| `VTH8A41KMS-W` | 250 x 190 x 23.5 | Màn hình trong nhà, 10", Wi-Fi, PoE; nguồn 12–24 VDC, 1 A; PoE tiêu chuẩn | `EBS-CHUONG-VTH8A41KMS-W-...` |
| `VTH8641KMS-WP` | 250 x 190 x 23.5 | Màn hình trong nhà, 10" TFT, Wi-Fi, PoE; nguồn 12 VDC 1 A / PoE | `EBS-CHUONG-VTH8641KMS-WP-...` |

**Bảng điều khiển SCP**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `SCP3022B-CBZ-S`, `SCP3022B-CBZ-S-E1` | 210.2 x 103.6 x 18.6 | Bảng điều khiển thông minh, 7 inch, Wi-Fi, kỹ thuật số 2 dây, PoE; nguồn 48 VDC, 0.5 A / PoE | `EBS-CHUONG-SCP3022B-CBZ-S-...` |
| `SCP3022B-IBZ` | 210.2 x 103.1 x 32.2 | Bảng điều khiển thông minh, 7 inch, Wi-Fi, kỹ thuật số 2 dây, PoE; nguồn 48 VDC, 0.5 A / PoE | `EBS-CHUONG-SCP3022B-IBZ-...` |
| `SCP3022B-IBZ-S`, `SCP3022B-IBZ-S-E1`, `VTH5722BW-IWP` | 210.2 x 103.1 x 18.6 | Bảng điều khiển thông minh, 7 inch, Wi-Fi, kỹ thuật số 2 dây, PoE; nguồn 48 VDC, 0.5 A / PoE | `EBS-CHUONG-SCP3022B-IBZ-S-...` |
| `SCP3024B-CBZ` | 210.2 x 103.7 x 32.2 | Bảng điều khiển thông minh, 7 inch, Wi-Fi, analog 4 dây, PoE; nguồn 12 VDC, 2 A / PoE | `EBS-CHUONG-SCP3024B-CBZ-...` |
| `SCP3042A-BZ-S`, `SCP3042A-BZ-S-E1`, `VTH5741A-WP` | 246.5 x 156.1 x 19.4 | Bảng điều khiển thông minh, 10.1 inch, Wi-Fi, kỹ thuật số 2 dây, PoE; nguồn 48 VDC, 0.5 A / PoE | `EBS-CHUONG-SCP3042A-BZ-S-...` |

**Trạm cửa nhà riêng**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `VTO0301R-W` | 50.7 x 140.7 x 29.6 | Trạm cửa thoại Wi-Fi, 12–33 VDC | `EBS-CHUONG-VTO0301R-W-...` |
| `VTO1301R-W` | 50.7 x 140.7 x 29.6 | Trạm cửa, 2 MP, Wi-Fi; nguồn 12–33 VDC, 1 A | `EBS-CHUONG-VTO1301R-W-...` |
| `VTO2101E-P-S2` | 73 x 163.1 x 55 | Trạm cửa, 2 MP, PoE; nguồn 12 VDC, 1 A / PoE | `EBS-CHUONG-VTO2101E-P-S2-...` |
| `VTO2111D-P-S3` | 70.6 x 135.1 x 34.5 | Trạm cửa, 2 MP, PoE, 1 nút; nguồn 12 VDC, 1 A / PoE | `EBS-CHUONG-VTO2111D-P-S3-...` |
| `VTO2201F-P-S2` | 96 x 130.1 x 40.7 | Trạm cửa, 2 MP, PoE, 1 nút; nguồn 12 VDC, 2 A, PoE (802.3af/at) | `EBS-CHUONG-VTO2201F-P-S2-...` |
| `VTO2211G-P-S2`, `VTO2211G-WP-S2` | 100 x 150 x 25.3 | Trạm cửa, 2 MP, PoE, 1 nút; nguồn 12 VDC, 1 A / PoE | `EBS-CHUONG-VTO2211G-P-S2-...` |
| `VTO2301R-P`, `VTO2311R-WP` | 50 x 160.1 x 32.5 | Trạm cửa, 2 MP, PoE; nguồn 12–33 VDC, 1 A; PoE tiêu chuẩn | `EBS-CHUONG-VTO2301R-P-...` |
| `VTO3311Q-WP` | 108.1 x 191.1 x 44.1 | Trạm cửa, 2 MP, Wi-Fi, PoE, tùy chỉnh số nút; nguồn 12 VDC, 1 A; PoE tiêu chuẩn | `EBS-CHUONG-VTO3311Q-WP-...` |

**Trạm cửa tòa nhà**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `VTO3511UB-P`, `VTO3511US-P` | 85.9 x 162.9 x 41.3 | Trạm cửa, 5 MP, PoE, 1 nút; nguồn 12 VDC, 2 A khi cấp nguồn ra, 1 A khi không cấp nguồn ra / PoE | `EBS-CHUONG-VTO3511UB-P-...` |
| `VTO3511UB-PC2`, `VTO3511US-PC2` | 85.9 x 170.9 x 41.3 | Trạm cửa, 5 MP + 2 MP, PoE, 1 nút; nguồn 12 VDC, 2 A khi cấp nguồn ra, 1 A khi không cấp nguồn ra / PoE | `EBS-CHUONG-VTO3511UB-PC2-...` |
| `VTO7531G-S3`, `VTO7541G-S3` | 145 x 390 x 43.5 | Trạm cửa, 8 inch, 2 MP, PoE; nguồn 12 VDC, 3 A / PoE | `EBS-CHUONG-VTO7531G-S3-...` |
| `VTO7631Q` | 113.4 x 219.5 x 24.3 | Trạm cửa, 7 inch, 2 MP; nguồn 12 VDC, 3 A | `EBS-CHUONG-VTO7631Q-...` |
| `VTO9541D-S3` | 175.3 x 476.2 x 58.6 | Trạm cửa, 10.1 inch, 2 MP, PoE; nguồn 12 VDC, 3 A / PoE | `EBS-CHUONG-VTO9541D-S3-...` |
| `VTO9631Q` | 162.3 x 295.8 x 25.1 | Trạm cửa, 10.1 inch, 2 MP; nguồn 12 VDC, 3 A | `EBS-CHUONG-VTO9631Q-...` |

**Đế, máy trực, gọi khẩn**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `VTM121` | 143 x 373.3 x 67.5 | Đế âm tường, 373×143×67.5 mm | `EBS-CHUONG-VTM121-...` |
| `VTM96` | 152 x 293.8 x 39 | Đế âm tường, 293.9×152.0×35.9 mm | `EBS-CHUONG-VTM96-...` |
| `VTM50B1` | 50.7 x 140.7 x 27 | Mô-đun nút gọi, 140.7×50.7×27 mm | `EBS-CHUONG-VTM50B1-...` |
| `VTS5A40B`, `VTS8A40B-CG` | 345 x 224.6 x 64.4 | Máy trực bảo vệ, 10.1 inch; nguồn 12 VDC, 4 A (*) | `EBS-CHUONG-VTS5A40B-...` |
| `VTA2511G` | 120 x 190 x 42 | Trạm gọi khẩn cấp, PoE; nguồn 12 VDC, 3 A / PoE (*) | `EBS-CHUONG-VTA2511G-...` |

- Đi kèm: `DHI-VTO9631Q` dùng đế `DHI-VTM96` và nguồn `DH-PFM320S-150`; `DHI-VTO7541G-S3` dùng đế `DHI-VTM121`.
- `VTH8A21KMS-CW` có camera, `VTH8A21KMS-W` không có. Hai file kích thước trên web hãng bị đăng nhầm cho nhau, block vẽ theo ảnh và datasheet.
- `VTA2511G`: nút gọi vẽ gần đúng theo ảnh, bản vẽ hãng không thể hiện.
- `VTO7631Q`, `VTO9631Q` không có PoE, dùng nguồn 12 VDC 3 A.
- `VTO7531G-S3`, `VTO7541G-S3`: dùng đầu ra 12 V khi cấp PoE thì chọn switch 802.3at.
- Hãng gắn nhầm bản vẽ giữa `VTM50B1` và `VTO1301R-W`; hình đã xếp lại theo ảnh máy.
- Chưa có tài liệu, chưa vẽ: `LG-282411-C3`, `DH-VTH9A21Z`, `DHI-VTH5721Z-WP-F`, `DH-PFM320D-EN`.

## Màn hình (19 mẫu)

**22, 24, 32 inch**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `LM22-F200` | 492.2 x 378.5 x 170 | Màn hình, 21.5 inch, 1920×1080 | `EBS-MAN-HINH-LM22-F200-...` |
| `LM24-L200` | 557.9 x 424.5 x 160.1 | Màn hình, 24", 1920×1080 | `EBS-MAN-HINH-LM24-L200-...` |
| `LM32-F200` | 731.4 x 487.9 x 177.3 | Màn hình, 32 inch, 1920×1080 | `EBS-MAN-HINH-LM32-F200-...` |
| `LM32-B200` | 715 x 507.4 x 188.7 | Màn hình, 32", 1920×1080 (FHD) (*) | `EBS-MAN-HINH-LM32-B200-...` |

**43 inch**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `LM43-F200` | 968.7 x 619.8 x 234.7 | Màn hình, 43 inch, 1920×1080 | `EBS-MAN-HINH-LM43-F200-...` |
| `LM43-F200N` | 954.7 x 626.1 x 220.8 | Màn hình, 43 inch, 1920×1080 | `EBS-MAN-HINH-LM43-F200N-...` |
| `LM43-S200` | 966.4 x 555.1 x 70.4 | Màn hình, 43 inch, 1920×1080 | `EBS-MAN-HINH-LM43-S200-...` |
| `LM43-F400` | 957 x 606 x 206.9 | Màn hình, 43 inch, 3840×2160 | `EBS-MAN-HINH-LM43-F400-...` |
| `LM43-F400N` | 957 x 601.1 x 208 | Màn hình, 43 inch, 3840×2160 | `EBS-MAN-HINH-LM43-F400N-...` |

**49, 50, 55 inch**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `LM49-S200` | 1090.4 x 621.3 x 45.5 | Màn hình, 49", 1920×1080 (FHD) (*) | `EBS-MAN-HINH-LM49-S200-...` |
| `LM49-S400` | 1091.5 x 623.2 x 67 | Màn hình, 49", 3840×2160 (UHD) | `EBS-MAN-HINH-LM49-S400-...` |
| `LM50-F400` | 1113 x 710.4 x 247.9 | Màn hình, 50", 3840×2160 (UHD) | `EBS-MAN-HINH-LM50-F400-...` |
| `LM55-S200` | 1235.3 x 706.8 x 70.2 | Màn hình, 55 inch, 1920×1080 | `EBS-MAN-HINH-LM55-S200-...` |
| `LM55-F400N` | 1225.6 x 762 x 230.8 | Màn hình, 55 inch, 3840×2160 | `EBS-MAN-HINH-LM55-F400N-...` |
| `LM55-S400N` | 1234.6 x 705.5 x 76.8 | Màn hình, 55 inch, 3840×2160 | `EBS-MAN-HINH-LM55-S400N-...` |

**65, 75, 98 inch**

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `LM65-F400` | 1446.3 x 883.1 x 283.5 | Màn hình, 65", 3840×2160 (UHD) | `EBS-MAN-HINH-LM65-F400-...` |
| `LM75-S400` | 1706.6 x 984.6 x 94.8 | Màn hình, 75 inch, 3840×2160 | `EBS-MAN-HINH-LM75-S400-...` |
| `LM98-S400` | 2216.6 x 1274.4 x 125.5 | Màn hình, 98 inch, 3840×2160 | `EBS-MAN-HINH-LM98-S400-...` |
| `LCH65-MC410-B` | 1485.4 x 913.2 x 144.1 | Màn hình tương tác | `EBS-MAN-HINH-LCH65-MC410-B-...` |

- `LCH65-MC410-B` vẽ theo tài liệu `MC420-B-S2`, đối chiếu máy thật trước khi làm khung.
- Chưa có tài liệu, chưa vẽ: `LM22-A221`, `LM22-C200`, `LM24-P301AY`, `LM32-P301AY`, giá treo `DHL42/43/49/55-BG`.

## Radar an ninh, giá đỡ

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `PFR4K-D300`, `PFR4K-D450`, `PFR4K-B240` | 244.8 x 184.8 x 122.8 | Radar an ninh, 24 GHz, người 300 m, xe 450 m; nguồn 12 VDC (±30%), 24 VAC (±30%), PoE (802.3at) | `EBS-RADAR-PFR4K-D300-...` |
| `PFR4Q-E120` | 157.9 x 204.9 x 134.8 | Radar an ninh, 61 GHz, người 120 m, xe 150 m; nguồn 12 VDC (±30%), 24 VAC (±30%), PoE (802.3at) | `EBS-RADAR-PFR4Q-E120-...` |
| `ITARD-024SA-ST` | 209.9 x 209.9 x 112.2 | Radar giao thông, (24.150 ± 0.045) GHz, 18–28 m khi lắp cao khoảng 6 m; nguồn 12 VDC | `EBS-RADAR-ITARD-024SA-ST-...` |
| `PFB510W` | 134.4 x 134.8 x 196.4 | Giá đỡ radar, hợp kim nhôm, lắp tường hoặc trần | `EBS-RADAR-PFB510W-...` |
| `PFB414W` | 139.8 x 243 x 562.4 | Giá đỡ radar và PTZ, hợp kim nhôm, lắp tường | `EBS-RADAR-PFB414W-...` |

- `PFR4K`, `PFR4Q`: hãng không ghi tên chân dây báo động, xem tem trên dây.
- `PFB414W`: bảng thông số ghi 384.5 x 285.5 x 149.6, bản vẽ hãng 562.7 x 243.2; hỏi hãng trước khi khoan.

## Nguồn DC đúng mã

| Mã gốc (chung một mẫu) | Rộng x cao x sâu | Là gì | Block |
|---|---|---|---|
| `PFM320S-150` | 97 x 30 x 159 | Bộ nguồn, 12 VDC, 12.5 A, 150 W (*) | `EBS-NGUON-PFM320S-150-...` |
| `PFM320S-50` | 82 x 30 x 99 | Bộ nguồn, 12 VDC, 4.2 A, 50 W (*) | `EBS-NGUON-PFM320S-50-...` |
| `DRL-48V120W1AA` | 40 x 128.8 x 125.7 | Bộ nguồn Delta, 48 VDC, 2.5 A, 120 W | `EBS-NGUON-DRL-48V120W1AA-...` |

- `PFM320S-150` vẽ lại đủ mặt, có `-DAU-DAY`; tên cũ `EBS-NGUON-12V-150W-...` giữ file cho bản vẽ đã chèn.
- `PFM320S`: gạt công tắc điện áp về 230 V trước khi đóng điện.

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
| Dell `PowerEdge R760` | 2U, mặt trước tính cả tai 482 x 86.8 | - | `EBS-SERVER-R760-TRUOC-24`, `-TRUOC-12`, `-SAU`, `-HONG`, `-MAT-BANG`, `-DAU-DAY`, `-CHI-TIET` |

Mặt trước có hai kiểu. Chọn `TRUOC-24` cho 24 ổ 2.5 inch, `TRUOC-12` cho 12 ổ 3.5 inch.

## Đầu đọc thẻ tầm xa (mặt `TRUOC`, `SAU`, `HONG`, `DUOI`)
| Mã gốc | Rộng x cao x dày | Tầm đọc | Block |
|---|---|---|---|
| ZKTeco `UHF5 Pro` | 308.5 x 308.5 x 67.5 | khoảng 4 m | `EBS-DAU-DOC-UHF-05-...` |
| ZKTeco `UHF10 Pro` | 445 x 445 x 67.5 | khoảng 8 m | `EBS-DAU-DOC-UHF-10-...` |
| Magnet `AR300U` | 225 x 215 x 52 | khoảng 4 m | `EBS-DAU-DOC-AR300U-...` |

UHF5 Pro và UHF10 Pro bắt lưng bằng 4 lỗ M6, 80 x 80; ở UHF10 Pro cụm lỗ thấp hơn tâm khoảng 20 mm. Mỗi đầu đọc có thêm `CHI-TIET` và `DAU-DAY`. AR300U hãng chỉ ghi số bao: lỗ lưng và mặt hông ước lượng từ hình, phải đo máy thật trước khi khoan.

**Nguồn LED:** datasheet các mã trên ghi nguồn 100-240 VAC. Chủ dự án chốt 2026-12-25: LED (trong nhà và ngoài trời) cấp nguồn 100-240 VAC riêng, lấy từ tủ rack gần nhất, RJ-45 chỉ truyền dữ liệu; PoE chỉ dùng cho camera PoE. Không tính LED vào công suất PoE của switch.

## Đầu ghi, máy chủ quản lý
| Mã gốc | Kích thước | Điện | Block |
|---|---|---|---|
| `DHI-NVR5464-EI2` | thân 440 x 76 sâu 415.6, tai rack 2U | - | `EBS-NVR5464-EI2-TRUOC`, `-SAU`, `-MAT-BANG` |
| `DHI-NVR5208-EI` | thân 375 x 56 sâu 284.4, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5208-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5208-EI2` | thân 375 x 56 sâu 284.8, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5208-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-EI2` | thân 375 x 56 sâu 284.8, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5216-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-EI` | thân 375 x 56 sâu 284.4, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5232-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-EI` | thân 375 x 56 sâu 284.4, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5216-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-EI2` | thân 375 x 56 sâu 284.8, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5232-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-2N-EI2` | thân 375 x 56 sâu 284.8, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5232-2N-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5208-8P-EI` | thân 375 x 53 sâu 329.4, 1U, 2 ổ cứng, PoE 8 | 100–240 VAC, 47-63 Hz | `EBS-NVR5208-8P-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5416-EI` | thân 440 x 70 sâu 415.1, 1.5U, 4 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5416-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5208-8P-EI2` | thân 375 x 53 sâu 329.6, 1U, 2 ổ cứng, PoE 8 | 100–240 VAC, 50/60 Hz | `EBS-NVR5208-8P-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-8P-EI` | thân 375 x 53 sâu 329.4, 1U, 2 ổ cứng, PoE 8 | 100–240 VAC, 47-63 Hz | `EBS-NVR5216-8P-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5416-EI2` | thân 440 x 76 sâu 415.6, 1.5U, 4 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5416-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-8P-EI2` | thân 375 x 53 sâu 329.6, 1U, 2 ổ cứng, PoE 8 | 100–240 VAC, 50/60 Hz | `EBS-NVR5216-8P-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-8P-EI` | thân 375 x 53 sâu 329.4, 1U, 2 ổ cứng, PoE 8 | 100–240 VAC, 47-63 Hz | `EBS-NVR5232-8P-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-16P-EI` | thân 375 x 53 sâu 329.3, 1U, 2 ổ cứng, PoE 16 | 100–240 VAC, 47-63 Hz | `EBS-NVR5216-16P-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-8P-EI2` | thân 375 x 53 sâu 329.6, 1U, 2 ổ cứng, PoE 8 | 100–240 VAC, 50/60 Hz | `EBS-NVR5232-8P-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-16P-EI2` | thân 375 x 53 sâu 329.6, 1U, 2 ổ cứng, PoE 16 | 100–240 VAC, 50/60 Hz | `EBS-NVR5216-16P-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-16P-EI` | thân 375 x 53 sâu 329.3, 1U, 2 ổ cứng, PoE 16 | 100–240 VAC, 47-63 Hz | `EBS-NVR5232-16P-EI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5232-16P-EI2` | thân 375 x 53 sâu 329.6, 1U, 2 ổ cứng, PoE 16 | 100–240 VAC, 50/60 Hz | `EBS-NVR5232-16P-EI2-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5416-16P-EI` | thân 440 x 70 sâu 415.1, 1.5U, 4 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5416-16P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5216-XI` | thân 375 x 56 sâu 282.9, 1U, 2 ổ cứng | 12 VDC, 4 A | `EBS-NVR5216-XI-{TRUOC,SAU,MAT-BANG,TRUOC-RACK,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5432-16P-EI` | thân 440 x 70 sâu 415.1, 1.5U, 4 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5432-16P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5464-EI` | thân 440 x 70 sâu 415.1, 1.5U, 4 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5464-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5432-EI` | thân 440 x 70 sâu 415.1, 1.5U, 4 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5432-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5432-EI2` | thân 440 x 76 sâu 415.6, 1.5U, 4 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5432-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5464-16P-EI` | thân 440 x 70 sâu 415.1, 1.5U, 4 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5464-16P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5816-EI` | thân 439.9 x 89 sâu 457.9, 2U, 8 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5816-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5424-24P-EI` | thân 440 x 76 sâu 415.6, 1.5U, 4 ổ cứng, PoE 24 | 100–240 VAC, 50/60 Hz | `EBS-NVR5424-24P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5424-24P-EI2` | thân 440 x 76 sâu 415.6, 1.5U, 4 ổ cứng, PoE 24 | 100–240 VAC, 50/60 Hz | `EBS-NVR5424-24P-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5816-EI2` | thân 440 x 94.9 sâu 458.4, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5816-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832-EI` | thân 439.9 x 89 sâu 457.9, 2U, 8 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5832-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832-EI2` | thân 440 x 94.9 sâu 458.4, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5832-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5816-16P-EI` | thân 440.1 x 89.1 sâu 457.9, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5816-16P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864-EI` | thân 439.9 x 89 sâu 457.9, 2U, 8 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5864-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5816-16P-EI2` | thân 440 x 94.9 sâu 458.4, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50/60 Hz | `EBS-NVR5816-16P-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864-EI2` | thân 440 x 94.9 sâu 458.4, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5864-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832-16P-EI` | thân 440.1 x 89.1 sâu 457.9, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5832-16P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5416-XI` | thân 440 x 76 sâu 412.7, 1.5U, 4 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5416-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832-16P-EI2` | thân 440 x 94.9 sâu 458.4, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50/60 Hz | `EBS-NVR5832-16P-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5432-XI` | thân 440 x 76 sâu 412.7, 1.5U, 4 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5432-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864-16P-EI` | thân 440.1 x 89.1 sâu 457.9, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5864-16P-EI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864-16P-EI2` | thân 440 x 94.9 sâu 458.4, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50/60 Hz | `EBS-NVR5864-16P-EI2-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832H-XI` | thân 440 x 95 sâu 459.6, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5832H-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5816H-XI` | thân 440 x 95 sâu 459.6, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5816H-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832-XI` | thân 440 x 94.9 sâu 452.5, 2U, 8 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5832-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5432-16HP-XI/Pro` | thân 440 x 76 sâu 411.4, 1.5U, 4 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5432-16HP-XI-PRO-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864-XI` | thân 440 x 94.9 sâu 452.5, 2U, 8 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5864-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5432-XI/Pro` | thân 440 x 76 sâu 411.5, 1.5U, 4 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5432-XI-PRO-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864H-XI` | thân 440 x 95 sâu 459.6, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5864H-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR616H-32-XI` | thân 485 x 133.2 sâu 508.3, 3U, 16 ổ cứng | 100–240 VAC, 50±2% Hz | `EBS-NVR616H-32-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5816RH-XI` | thân 444 x 95 sâu 476, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5816RH-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832RH-XI` | thân 444 x 95 sâu 476, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR5832RH-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5832-16P-XI/Pro` | thân 440 x 94.9 sâu 451.3, 2U, 8 ổ cứng, PoE 16 | 100–240 VAC, 50-60 Hz | `EBS-NVR5832-16P-XI-PRO-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR5864-XI/Pro` | thân 440 x 94.9 sâu 451.3, 2U, 8 ổ cứng | 100–240 VAC, 50-60 Hz | `EBS-NVR5864-XI-PRO-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR608RH-128-XI` | thân 444 x 95 sâu 476, 2U, 8 ổ cứng | 100–240 VAC, 50/60 Hz | `EBS-NVR608RH-128-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR616DH-64-XI` | thân 485 x 133.2 sâu 521.9, 3U, 16 ổ cứng | 100–240 VAC, 50±2% Hz | `EBS-NVR616DH-64-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR616DH-128-XI` | thân 485 x 133.2 sâu 521.9, 3U, 16 ổ cứng | 100–240 VAC, 50±2% Hz | `EBS-NVR616DH-128-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR616DRH-64-XI` | thân 485 x 133.2 sâu 542.6, 3U, 16 ổ cứng | 100–240 VAC, 50±2% Hz | `EBS-NVR616DRH-64-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DHI-NVR616DRH-128-XI` | thân 485 x 133.2 sâu 542.6, 3U, 16 ổ cứng | 100–240 VAC, 50±2% Hz | `EBS-NVR616DRH-128-XI-{TRUOC,SAU,MAT-BANG,DAU-DAY,CHI-TIET}` (`blocks/dau-ghi`) |
| `DSS7116D` | 444.8 x 133.2 sâu 522.2, 3U | - | `EBS-SERVER-DSS7116D-TRUOC`, `-SAU`, `-MAT-BANG`, `-DAU-DAY`, `-CHI-TIET` |

- Chân `P` trên cầu đấu một số đầu ghi: tài liệu hãng không giải thích.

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
| `DH-IPC-HFW2241T-ZS` | 238.5 x D90.7, mặt 79 x 75, đế 3 lỗ D4.7 trên vòng D70 | camera thân 2 MP, ống kính motor 2.7-13.5; 12 VDC hoặc PoE 802.3af | `EBS-CAM-HFW2241-...` |
| `DH-IPC-HDBW3249E-AS-IL` | D111.7 x 89.1 | camera 2 MP | `EBS-CAM-HDBW3249-HONG`, `-DUOI`, `-DE` |
| `DH-WB2-60N-I` | 168 x 88 x 57.6 | cầu không dây thang máy | `EBS-CAU-WB2-60N-TRUOC`, `-HONG`, `-SAU` |

## Cảm biến chỗ đỗ radar (mỗi ô một cảm biến)

| Mã | Thông số chính | Nguồn, kết nối | Block |
|---|---|---|---|
| `DHI-IPMPGS-R1` | 109.7 x 93.2 x 48.4, radar 24 GHz, đo 1-5 m, lắp cao 2-3 m, đèn 8 màu, IP65 | POWERBUS 12-48 VDC, 1 W | `EBS-IPMPGS-R1-{TRUOC,SAU,HONG,TREN,DUOI,KY-HIEU,3D,LAP-MANG,LAP-TRAN,VI-TRI,DAU-DAY,CHI-TIET}` |
| `DHI-IPMPGG-R1` | 333.5 x 273.5 x 84.8, treo tường, tối đa 250 cảm biến, 1 hoặc 2 nhánh, mỗi nhánh tối đa 500 m | 100-240 VAC, 320 W, 3 cổng RJ45 | `EBS-IPMPGG-R1-{TRUOC,SAU,HONG,DUOI,TRONG,LAP-TUONG,LO-KHOAN,BUS,DAU-DAY,CHI-TIET}` |
| `DHI-ITSXS-1801-RG` | 790 x 740 x 100, P10, vùng 640x480 và 640x160, IP54, trụ 130-160 | 100-240 VAC, 200 W, 1 RJ45 | `EBS-ITSXS-1801-RG-{TRUOC,SAU,HONG,TREN,DUOI,3D,LAP-TRU,DAU-DAY,CHI-TIET}` |

- Dây bus: 2 lõi không phân cực 1.5-2.5 mm2; 300-500 m bắt buộc 2.5 mm2. Giá đỡ trần `IPMPGB-C1` mua riêng.
- Ký hiệu mặt bằng phóng 5 lần, không dùng để đo kích thước.

## Camera bãi xe ITC514 (5 MP, F3.6, PoE+)

| Mã | Bao (mm) | Kênh đỗ / làn | Khối lượng | Ra 12 VDC | Block |
|---|---|---|---|---|---|
| `DHI-ITC514-PH6D-Q20-F36-POE` | 200.0 x 202.4 x 131.2 | 1, 2 / không | 0.97 kg | tối đa 0.4 A | `EBS-CAMERA-ITC514-Q20-...` |
| `DHI-ITC514-PH6D-Q21-F36-POE` | 200.3 x 202.4 x 131.2 | 1, 3 / 2 | 1.02 kg | 1 A (datasheet), 0.4 A (DOCX) | `EBS-CAMERA-ITC514-Q21-...` |
| `DHI-ITC514-PH6D-Q22-F36-POE` | 200.6 x 202.4 x 131.2 | 1, 3 / 2, 4 | 1.07 kg | 1 A (datasheet), 0.4 A (DOCX) | `EBS-CAMERA-ITC514-Q22-...` |

- Tối đa 12 ô đỗ, có đọc biển số thì 8 ô. Q20 có 2 mắt nhìn hai phía ô đỗ, Q21 có 3 mắt, Q22 có 4 mắt.
- Đèn ngoài `IPMPGU-3203-DC12` cần tới 0.5 A ở 12 V, quá mức 0.4 A của camera: kiểm tải trước khi đấu.
- Nguồn 12-48 VDC hoặc PoE+, dưới 24 W; 1 RJ45 và 6 chân (nguồn, ra 12 V, RS-485). Ren treo M33 x 1.5.

## Barrier, camera biển số, máy tự phục vụ, bảng LED làn xe

| Mã | Là gì | Block |
|---|---|---|
| `IPMECB-1121-12`, `IPMECB-1121` | Trụ gá camera | `EBS-IPMECB-1121-12-...` |
| `IPMECD-103A-RSM-M15`, `IPMECD-103A-RSM-M45` | Barrier Lite | `EBS-IPMECD-103A-RSM-M15-...` |
| `IPMECD-1053-RM45-T60`, `IPMECD-105X` | Barrier cần rào 4,5 m | `EBS-IPMECD-1053-RM45-T60-...` |
| `IPMECD-1061`, `IPMECD-1062` | Barrier WingX Origin | `EBS-IPMECD-1061-...` |
| `IPMECD-2061`, `IPMECD-2062`, `IPMECD-2067` | Barrier WingX Neo | `EBS-IPMECD-2061-...` |
| `IPMECD-206E-RF-ML`, `IPMECD-206E-RS-ML` | Barrier WingX Neo-E | `EBS-IPMECD-206E-RF-ML-...` |
| `IPMECD-3141-RV4-LCD`, `IPMECD-3142-RV4-LCD`, `IPMECD-3143-RV4-LCD`, `IPMECD-3147-RV4-LCD` | Barrier tích hợp ANPR và LCD | `EBS-IPMECD-3141-RV4-LCD-...` |
| `IPMECR-A6` | Radar chống va đập 60 GHz | `EBS-IPMECR-A6-...` |
| `IPMECS-2234-IZ`, `IPMECS-2234` | Bộ ANPR kèm bảng hiển thị | `EBS-IPMECS-2234-IZ-...` |
| `IPMECS-3624-E44-F4` | Camera ANPR liền tủ | `EBS-IPMECS-3624-E44-F4-...` |
| `ITC413-PW4D-Z1`, `ITC413-PW4D-IZ1`, `ITC413-PW4D-Z3`, `ITC413-PW4D-IZ3`, `ITC413-PW4D` | Camera biển số ITC413 | `EBS-ITC413-PW4D-Z1-...` |
| `ITC416-PL8I-IZ` | Camera biển số dạng tủ | `EBS-ITC416-PL8I-IZ-...` |
| `ITC436-PW9H-IZ`, `ITC436-PW9H` | Camera biển số ITC436 | `EBS-ITC436-PW9H-IZ-...` |
| `ITC436-PW9H-IZP`, `ITC436-PW9H KIT` | Camera biển số kèm trụ | `EBS-ITC436-PW9H-IZP-...` |
| `ITSXS-1201-44` | Màn hình LED cổng vào ra, 4 dòng, có loa; điều khiển qua RS-485, không có cổng mạng | `EBS-ITSXS-1201-44-...` |
| `IPMECZ-1013-ISA` | Trạm lối ra, quét mã QR; không có ngõ ra mở barrier, lệnh mở đi qua mạng | `EBS-IPMECZ-1013-ISA-...` |
| `IPMECZ-1013-ITA` | Máy tự phục vụ làn xe | `EBS-IPMECZ-1013-ITA-...` |

- `ITC413`, `ITC436`: PoE 802.3at hoặc 12 VDC 2 A, chỉ dùng một nguồn. `ITC416`: 12 VDC 3 A, không cấp qua PoE.
- Radar chống đập đấu vào bo barrier, không đấu vào camera.
- Số bao giữa hình và bảng thông số còn lệch ở `IPMECB-1121`, `IPMECD-105X`, `IPMECR-A6`, `ITC436-PW9H`: đối chiếu trước khi gia công.

## Thanh cần barrier

| Mã | Là gì | Block |
|---|---|---|
| `IPMECD-0151-M1515` | Cần gập 2 × 1500 mm | `EBS-IPMECD-0151-M1515-...` |
| `IPMECD-0151-M1525` | Cần gập 1500 + 2500 mm | `EBS-IPMECD-0151-M1525-...` |
| `IPMECD-0151-M2525` | Cần gập 2 × 2500 mm | `EBS-IPMECD-0151-M2525-...` |
| `IPMECD-0152-M30` | Cần thẳng 3000 mm | `EBS-IPMECD-0152-M30-...` |
| `IPMECD-0152-M3040` | Cần rút 3000–4000 mm | `EBS-IPMECD-0152-M3040-...` |
| `IPMECD-0152-M4050` | Cần rút 4000–5000 mm | `EBS-IPMECD-0152-M4050-...` |
| `IPMECD-0152-M5060` | Cần rút 5000–6000 mm | `EBS-IPMECD-0152-M5060-...` |
| `IPMECD-0153-LM30` | Cần rào trái 3000 mm | `EBS-IPMECD-0153-LM30-...` |
| `IPMECD-0153-LM35` | Cần rào trái 3500 mm | `EBS-IPMECD-0153-LM35-...` |
| `IPMECD-0153-LM40` | Cần rào trái 4000 mm | `EBS-IPMECD-0153-LM40-...` |
| `IPMECD-0153-LM45` | Cần rào trái 4500 mm | `EBS-IPMECD-0153-LM45-...` |
| `IPMECD-0153-RM30` | Cần rào phải 3000 mm | `EBS-IPMECD-0153-RM30-...` |
| `IPMECD-0153-RM35` | Cần rào phải 3500 mm | `EBS-IPMECD-0153-RM35-...` |
| `IPMECD-0153-RM40` | Cần rào phải 4000 mm | `EBS-IPMECD-0153-RM40-...` |
| `IPMECD-0153-RM45` | Cần rào phải 4500 mm | `EBS-IPMECD-0153-RM45-...` |
| `IPMECD-0161-M1515` | Cần gập 2 × 1500 mm | `EBS-IPMECD-0161-M1515-...` |
| `IPMECD-0161-M2020` | Cần gập 2 × 2000 mm | `EBS-IPMECD-0161-M2020-...` |
| `IPMECD-0162-M2745` | Cần rút 2700–4500 mm | `EBS-IPMECD-0162-M2745-...` |
| `IPMECD-0162-M30` | Cần thẳng 3000 mm | `EBS-IPMECD-0162-M30-...` |
| `IPMECD-0162-M40` | Cần thẳng 4000 mm | `EBS-IPMECD-0162-M40-...` |
| `IPMECD-0261-M1515-LED` | Cần gập LED 2 × 1500 mm | `EBS-IPMECD-0261-M1515-LED-...` |
| `IPMECD-0261-M2020-LED` | Cần gập LED 2 × 2000 mm | `EBS-IPMECD-0261-M2020-LED-...` |
| `IPMECD-0261-M2525-LED` | Cần gập LED 2 × 2500 mm | `EBS-IPMECD-0261-M2525-LED-...` |
| `IPMECD-0262-M2745` | Cần rút 2700–4500 mm | `EBS-IPMECD-0262-M2745-...` |
| `IPMECD-0262-M30-LED` | Cần thẳng LED 3000 mm | `EBS-IPMECD-0262-M30-LED-...` |
| `IPMECD-0262-M4560` | Cần rút 4500–6000 mm | `EBS-IPMECD-0262-M4560-...` |
| `IPMECD-0262-M50-LED` | Cần thẳng LED 5000 mm | `EBS-IPMECD-0262-M50-LED-...` |
| `IPMECD-0262-M60-LED` | Cần thẳng LED 6000 mm | `EBS-IPMECD-0262-M60-LED-...` |
| `IPMECD-0267-M30` | Cần tròn 3000 mm | `EBS-IPMECD-0267-M30-...` |
| `IPMECD-0267-M40` | Cần tròn 4000 mm | `EBS-IPMECD-0267-M40-...` |
| `IPMECD-F-ML-M1515` | Cần gập LED 2 × 1500 mm | `EBS-IPMECD-F-ML-M1515-...` |
| `IPMECD-F-ML-M2020` | Cần gập LED 2 × 2000 mm | `EBS-IPMECD-F-ML-M2020-...` |
| `IPMECD-LZ-L-M30` | Cần rào trái 3000 mm | `EBS-IPMECD-LZ-L-M30-...` |
| `IPMECD-LZ-L-M40` | Cần rào trái 4000 mm | `EBS-IPMECD-LZ-L-M40-...` |
| `IPMECD-RZ-L-M30` | Cần rào phải 3000 mm | `EBS-IPMECD-RZ-L-M30-...` |
| `IPMECD-RZ-L-M40-LED` | Cần rào phải LED 4000 mm | `EBS-IPMECD-RZ-L-M40-LED-...` |
| `IPMECD-S-L-M2745` | Cần rút 2700–4500 mm | `EBS-IPMECD-S-L-M2745-...` |
| `IPMECD-S-L-M4560` | Cần rút 4500–6000 mm | `EBS-IPMECD-S-L-M4560-...` |
| `IPMECD-S-ML-M2745` | Cần rút LED 2700–4500 mm | `EBS-IPMECD-S-ML-M2745-...` |
| `IPMECD-S-ML-M30` | Cần thẳng LED 3000 mm | `EBS-IPMECD-S-ML-M30-...` |
| `IPMECD-S-ML-M40` | Cần thẳng LED 4000 mm | `EBS-IPMECD-S-ML-M40-...` |
| `IPMECD-0262-M40-LED` | Cần thẳng LED 4000 mm, dựng theo họ vì hãng đưa nhầm hồ sơ bản 6 m | `EBS-IPMECD-0262-M40-LED-...` |

- Cần có đèn cắm một giắc vào ngõ đèn cần của barrier. Các mã `LZ-L-M30`, `LZ-L-M40`, `RZ-L-M30`, `S-L-M2745`, `S-L-M4560` không có đèn, không đấu dây.
- Datasheet `RZ-L-M40-LED` ghi dùng cho dòng 1062: hỏi lại hãng.

## Đèn ô đỗ, camera ngoài trời, bảng LED, RFID

| Mã | Là gì | Block |
|---|---|---|
| `IPMPGU-3203-DC12` | Đèn báo ô đỗ rời | `EBS-IPMPGU-3203-DC12-...` |
| `ITC218-RC3A-LF4`, `ITC218-RC3A-TLF4` | Trụ camera nhận diện biển số | `EBS-ITC218-RC3A-LF4-...` |
| `ITC439-PW1H-Z` | Camera giám sát ô đỗ ngoài trời | `EBS-ITC439-PW1H-Z-...` |
| `ITC439-PW1H-Z1050` | Camera giám sát ô đỗ ngoài trời | `EBS-ITC439-PW1H-Z1050-...` |
| `ITSXS-1301-12` | Bảng LED ngoài trời, 1 dòng | `EBS-ITSXS-1301-12-...` |
| `ITSXS-1301-22` | Bảng LED ngoài trời, 2 dòng | `EBS-ITSXS-1301-22-...` |
| `ITSXS-1301-32` | Bảng LED ngoài trời, 3 dòng | `EBS-ITSXS-1301-32-...` |
| `DHIYT009E`, `YT109E` | Đầu đọc RFID tích hợp | `EBS-DHIYT009E-...` |
| `DHIZM009E`, `ZM109E` | Máy phát hành thẻ RFID | `EBS-DHIZM009E-...` |
| `PJTX09-0A` | Anten RFID rời | `EBS-PJTX09-0A-...` |
| `RF-VT-C0I0A` | Tem RFID 6C | `EBS-RF-VT-C0I0A-...` |
| `PJKX08-0A` | Cáp nối anten RFID | `EBS-PJKX08-0A-...` |

- `ITC514-PH6D-Q20/Q21/Q22` bản F21, F28 dùng chung block với bản F36.
- `ITC218`: giải pháp PON, 24 VDC, nối tầng tối đa 20 trụ, tổng cáp mạng tối đa 100 m.
- `ITC439`: chỉ dùng một trong ba nguồn PoE+, 12 VDC hoặc 24 VAC.

## Gá khóa, dò vòng từ, gờ giảm tốc, UPS, đầu ghi 608H, đèn nóc xe

| Mã | Là gì | Block |
|---|---|---|
| `BBK-700` | Gá chữ U lắp khóa chốt cửa kính, 208 x 45.5 x 57 | `EBS-BBK-700-...` |
| `PSA02` | Bộ dò vòng từ 1 kênh, 220 VAC, 78 x 40 x 108; rơ le d1: 6 chung, 5 thường hở, 10 thường đóng; d2: 4 chung, 3 thường hở, 11 thường đóng | `EBS-PSA02-...` |
| `CC-B01` | Gờ giảm tốc cao su, 1000 x 350 x 50 (mẫu 1, 2); 1000 x 350 x 42 (mẫu 3, 4); 500 x 320 x 50 (mẫu 5) | `EBS-CC-B01-...` |
| `CC-B07` | Gờ giảm tốc cao su CC-B07, Thân 500 x 600 x 50; đầu bo 250 x 600 x 50 | `EBS-CC-B07-...` |
| `CC-B32` | Gờ giảm tốc cao su CC-B32, Thân 1000 x 300 x 50 (±5%); đầu bo tròn 160 x 300 x 60 | `EBS-CC-B32-...` |
| `CC-B33` | Gờ giảm tốc cao su CC-B33, 1000 x 150 x 30 (±5%) | `EBS-CC-B33-...` |
| `CC-VN1` | Gờ giảm tốc cao su CC-VN1, 500 x 200 x 30 (±5%) | `EBS-CC-VN1-...` |
| `CC-C02` | Cao su ốp cột CC-C02, 800 x 100 (cánh) x 10 (dày) | `EBS-CC-C02-...` |
| `CC-C06` | Cao su ốp cột CC-C06, 1000 x 100 (cánh) x 10 (dày) | `EBS-CC-C06-...` |
| `CC-C07` | Cao su ốp cột CC-C07, 1000 x 100 (cánh) x 20 (dày) | `EBS-CC-C07-...` |
| `CC-C08` | Cao su ốp cột CC-C08, 1200 x 100 (cánh) x 10 (dày) | `EBS-CC-C08-...` |
| `CC-WP01` | Cao su ốp cột CC-WP01, 1000 x 200 x 8 (±5%) | `EBS-CC-WP01-...` |
| `CC-D02` | Chặn bánh xe CC-D02, 500 x 150 x 100 | `EBS-CC-D02-...` |
| `CC-D05` | Chặn bánh xe CC-D05, 560 x 160 x 100 | `EBS-CC-D05-...` |
| `CC-D07` | Chặn bánh xe CC-D07, 750 x 150 x 120 (±3%) | `EBS-CC-D07-...` |
| `CC-D11` | Chặn bánh xe CC-D11, 900 x 160 x 110 | `EBS-CC-D11-...` |
| `CC-D13` | Chặn bánh xe CC-D13 (mẫu 1), 560 x 160 x 110 | `EBS-CC-D13-...` |
| `CC-D18` | Chặn bánh xe CC-D18, 1000 x 150 x 100 | `EBS-CC-D18-...` |
| `CC-D119` | Chặn bánh xe CC-D119, 550 x 150 x 100 | `EBS-CC-D119-...` |
| `PKC-0100` | Gương cầu lồi trong nhà PKC, đường kính 1000 | `EBS-PKC-0100-...` |
| `PKC-0080` | Gương cầu lồi trong nhà PKC, đường kính 800 | `EBS-PKC-0080-...` |
| `PKC-0060` | Gương cầu lồi trong nhà PKC, đường kính 600 | `EBS-PKC-0060-...` |
| `PKC-0045` | Gương cầu lồi trong nhà PKC, đường kính 450 | `EBS-PKC-0045-...` |
| `PKCI-0060` | Gương cầu lồi trong nhà PKCI, đường kính 600 | `EBS-PKCI-0060-...` |
| `PKCI-0045` | Gương cầu lồi trong nhà PKCI, đường kính 450 | `EBS-PKCI-0045-...` |
| `WL870S-100` | Gương cầu lồi inox WL870, đường kính 1000 | `EBS-WL870S-100-...` |
| `WL870S-80` | Gương cầu lồi inox WL870, đường kính 800 | `EBS-WL870S-80-...` |
| `WL870S-60` | Gương cầu lồi inox WL870, đường kính 600 | `EBS-WL870S-60-...` |
| `WL870S-30` | Gương cầu lồi inox WL870, đường kính 300 | `EBS-WL870S-30-...` |
| `WL870G-100` | Gương cầu lồi inox WL870, đường kính 1000 | `EBS-WL870G-100-...` |
| `WL870G-80` | Gương cầu lồi inox WL870, đường kính 800 | `EBS-WL870G-80-...` |
| `WL870G-60` | Gương cầu lồi inox WL870, đường kính 600 | `EBS-WL870G-60-...` |
| `KLF-120` | Gương chỏm cầu KLF, đường kính 1200 | `EBS-KLF-120-...` |
| `KLF-100` | Gương chỏm cầu KLF, đường kính 1000 | `EBS-KLF-100-...` |
| `KLF-80` | Gương chỏm cầu KLF, đường kính 800 | `EBS-KLF-80-...` |
| `KLF-60` | Gương chỏm cầu KLF, đường kính 600 | `EBS-KLF-60-...` |
| `KLF-50` | Gương chỏm cầu KLF, đường kính 500 | `EBS-KLF-50-...` |
| `KLF-40` | Gương chỏm cầu KLF, đường kính 400 | `EBS-KLF-40-...` |
| `KLTC-030-2245` | Gương cầu lồi kiểm tra KLTC-030-2245, đường kính 300 | `EBS-KLTC-030-2245-...` |
| `3C20KS-LCD-30P` | UPS 20 kVA, 248 x 500 x 565 | `EBS-3C20KS-LCD-30P-...` |
| `DHI-NVR608H-32-XI`, `DHI-NVR608H-64-XI`, `DHI-NVR608H-128-XI` | Đầu ghi 2U, 8 ổ cứng (mỗi mã một block) | `EBS-NVR608H-<32|64|128>-XI-...` |
| `DHI-ITSYJ-3201-2110`, `DHI-ITSYJ-3301-0110`, `DHI-ITSYJ-P` | Đèn nóc xe tích hợp camera, máy tính bảng | `EBS-ITSYJ-<3201-2110|3301-0110|P>-...` |

- Các mã này còn số cần đối chiếu (ghi trên bản CHI-TIET). `SW02` chưa vẽ vì thiếu bề dày hộp.

## Trụ inox bãi xe (vẽ theo tham số)

Chỉ vẽ trụ; đầu đọc, camera chèn riêng.

| Hạng mục | Quy cách |
|---|---|
| Vật liệu | inox SUS304, không đánh xước |
| Ống | D60 dày 1.0, cao 1200 hoặc 2200 |
| Đế | 150 x 150 x 5, 4 lỗ D14, tâm lỗ 88 |
| Gân tăng cứng | 4 gân, cao 50, dày 5 |
| Đầu trụ | tấm bít phẳng lồng trong lòng ống, hàn kín |
| Block | `EBS-TRU-INOX-H<cao>-D<ống>-T<dày>-B<đế>-TD<dày đế>-KC<tâm lỗ>-L<lỗ>-<hình>` |
| Hình | `TRUOC`, `HONG`, `MAT-BANG`, `CHI-TIET` (tô màu inox, để trình bày), `SAN-XUAT` (không tô, đủ kích thước gia công và ghi chú vật tư) |

Đổi cỡ bằng `DOIDOI`: chiều cao, đường kính, dày ống, đế, lỗ, hình.
