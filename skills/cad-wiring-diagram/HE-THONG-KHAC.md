# Sơ đồ đấu nối các hệ ngoài tủ bãi xe

Rút từ bản tham khảo, chủ dự án chưa duyệt; hỏi lại trước khi áp dụng.

## Tủ trung tâm nhiều hệ
- **Thứ tự thiết bị** (từ trên xuống, cùng trục dọc, rộng 480 mm; khung mẫu ~1314 × 2591 mm): ODF SC Simplex → các ODF LC Duplex (cách 70 mm) → các switch SFP theo hệ (cách ~141 mm) → switch RJ45 CCTV → patch panel RJ45 → các NVR (cách ~103 mm) → switch hệ phụ (WiFi, TEL, DATA) → các PDU ở đáy; ONU đặt lệch trái ngoài trục chính.
- **Dây đi/đến**: ODF LC → các nhóm quang duplex bên trái xuống cổng SFP từng switch hệ (tách bước X ~30 mm; cách chia ODF và core dự phòng: cần hỏi); ODF SC → quang SM → ONU → CAT6 vào WiFi, DATA; TEL nhận CAT6 từ tủ tổng đài; WiFi/TEL/DATA ra tải bằng 1 dây đại diện/nhóm. Chuỗi CCTV: ODF LC → switch SFP CCTV → 1 quang duplex → switch RJ45 CCTV → 1 CAT6 đại diện (có khung nhóm cổng) → patch panel → từng NVR và workstation bằng CAT6 riêng (lồng nhau lệch trái bước 15 mm); NVR → màn hình bằng HDMI ngang bên phải (workstation → màn hình: cần hỏi). Dây đứng cắt dây ngang vẽ cầu vượt cung nửa tròn R6 mm.
- **Màu dây**: quang cyan (4), CAT6 xanh dương (5), HDMI magenta (6), nguồn đỏ (1); bề rộng chưa đo trực tiếp ở mẫu này (áp theo `SKILL.md`).
- **Nguồn**: bên phải thiết bị có đoạn dây đỏ ~69 mm nối vòng đỏ Ø24 (chữ vàng cao 14,4) ghi số PDU; ONU dùng vòng Ø20 (chữ cao 12) đặt dưới; nguồn workstation ngoài khung. PDU ghi số tương ứng trong thân phải + nhãn nguồn vào; kiểm số tải ≤ số ổ PDU (công suất/tiết diện nguồn: cần hỏi).
- **Nhãn**: thiết bị vàng cao 12 (2 dòng cách ~20 mm: ODF trên giữa, SFP trên phải, RJ45 trên trái, patch panel bên phải); nhãn cáp & MLeader xanh lá cao 12; số lượng đầu ra (AP/TEL/DATA) cao 10; tiêu đề sơ đồ xanh lá cao 50 căn giữa dưới khung.

## Tủ tầng nhiều hệ
- **Thứ tự thiết bị**: từ trên xuống xếp switch các hệ (cùng hệ liền nhau, giảm dần No. từ trên xuống), ODF lệch phải dưới các switch, PDU ở đáy. Khi có ONU (tầng nhận quang thuê bao), đặt ONU dưới switch DATA và bên trái ODF.
- **Dây đi/đến**: không có patch panel trên mẫu (tùy dự án: cần hỏi); CAT6 từ thiết bị vào thẳng nhóm cổng switch có khung DASHED và dây đại diện. Mỗi hệ (CCTV, ACS, VDP) 1 đường quang từ ODF vào switch No.01; switch cùng hệ nối tầng CAT6 (03 → 02 → 01). Khi có ONU: ODF → quang SM → ONU → 2 CAT6 riêng vào DATA và WiFi; DATA có thể kéo CAT6 nối lên tủ tầng trên.
- **Màu dây**: quang mạng cyan (4) w1, CAT6 xanh dương (5) w1, khung nhóm cổng xanh dương (5) DASHED w0, nguồn đỏ (1) w2.
- **Nguồn**: PDU ở đáy, mỗi thiết bị (gồm cả ONU) 1 nhánh dây đỏ đi vòng bên trái. Nguồn cấp vào từ UPS trung tâm và có thể kéo tiếp lên tầng trên (tiết diện/tuyến cấp tiếp: cần hỏi).
- **Nhãn**: ghi hệ, số No. trên từng switch, loại cáp quang trục và patchcord; ghi rõ nguồn đi/đến ở đầu dây nguồn; không để số cổng mơ hồ (số cổng thực dùng: cần hỏi).

## Tủ quang chính và tủ quang tầng
- **Thứ tự thiết bị**: tủ quang chính xếp dọc các ODF 3U (mặt đứng bước 132 mm, sơ đồ đấu nối bước 157 mm hở 25 mm) theo thứ tự cụm/tầng rồi tới nhánh phụ. Tủ quang tầng đặt 1 ODF.
- **Dây đi/đến**: tủ quang chính có patchcord SM dài 250 mm bên trái mỗi ODF tới OLT nhà mạng (ánh xạ ODF–OLT và số thuê bao: cần hỏi) và 1 tuyến cáp trục SM đại diện dài 250 mm bên phải tới tủ quang tầng/nhánh phụ; hai phía đấu lệch cao độ 45 mm. Tủ quang tầng nhận cáp trục SM vào cạnh phải ODF, từ đáy ODF chia quang SM thuê bao tới điểm cuối (vẽ 2 tuyến ngoài + dấu ba chấm ở giữa).
- **Màu dây**: cáp trục và patchcord mạng cyan (4) w1, kết thúc bằng `_Integral`; dây quang thuê bao từ đáy ODF tầng magenta (6) w1.
- **Nguồn**: tủ quang thụ động trên mẫu không thể hiện nguồn điện.
- **Nhãn**: ghi số sợi và tủ đích trên từng nhánh phải tủ quang chính; 1 chú thích chung cho nhóm patchcord bên trái; ghi nhãn đích trên nhánh ra đáy tủ quang tầng.

## Tủ tổng đài
- **Thứ tự thiết bị** (từ trên xuống): tổng đài IP-PBX → PDU → chống sét 1 pha → các OLT nhà mạng → đáy gồm UPS và bộ ắc quy đặt ngang nhau.
- **Dây đi/đến**: tín hiệu từ IP-PBX kéo 1 CAT6 tới switch TEL tủ trung tâm (không thấy dây tín hiệu trực tiếp IP-PBX–OLT: cần hỏi). Đường điện: nguồn 220VAC → UPS → chống sét → PDU → IP-PBX; các OLT rẽ vào 1 trục nguồn riêng lấy từ UPS (không qua PDU trên); UPS có nhánh cấp sang tủ dữ liệu trung tâm và nối ngang sang bộ ắc quy bằng cáp nguồn pin mở rộng.
- **Màu dây**: theo quy ước `SKILL.md` (CAT6 xanh dương (5) w1, nguồn đỏ (1) w2).
- **Nguồn**: cấp 220VAC qua UPS tại tủ; tách nhánh qua chống sét + PDU cho tổng đài và nhánh riêng từ UPS cho OLT/tủ khác (công suất, tiết diện cáp: cần hỏi).
- **Nhãn**: ghi tên từng thiết bị, đầu vào 220VAC, đích cấp nguồn của từng nhánh UPS, nhãn cáp nối ắc quy và đích đường CAT6 sang switch TEL.

## Tủ âm thanh PA
- **Thứ tự thiết bị**: mặt đứng xếp cùng loại (switch → giao tiếp báo cháy → phát âm thanh → quản lý mạng → các bộ điều khiển PA liền nhau → các bộ mở rộng vùng liền nhau → dãy ampli → bộ nguồn 24VDC → PDU đáy). Sơ đồ đấu nối ghép cặp theo nhóm điều khiển (PA-01 → mở rộng vùng 01 → PA-02 → mở rộng vùng 02) rồi dãy ampli (cách tâm ~108–109 mm) → nguồn 24VDC → PDU đáy.
- **Dây đi/đến**: switch (khung DASHED w0) kéo CAT6 ra micro và rẽ nhánh (có chấm nối) tới bộ quản lý + các bộ PA; bộ báo cháy nhận tín hiệu báo cháy vào và nối CAT6 trực tiếp tới PA; từng PA nối riêng tới bộ mở rộng vùng tương ứng và ampli đầu nhóm; các ampli nối tiếp CAT6 (cấu hình nối chuỗi qua ampli nối 2 trục: cần hỏi); không thấy dây trực tiếp bộ mở rộng vùng → ampli. Bộ phát âm thanh nối audio tới các PA; bộ quản lý xuất HDMI ra màn hình. Dây loa chia trục riêng theo từng nhóm PA/mở rộng vùng và dãy ampli tương ứng (ampli nối cả 2 trục có 2 đầu riêng; vai trò dự phòng và điện áp loa: cần hỏi). Đầu ra vùng loa xuất riêng từ từng PA và bộ mở rộng vùng.
- **Màu dây**: CAT6 xanh dương (5) w1; audio & HDMI magenta (6) w1; dây loa giữa ampli và bộ phân vùng vàng (2) w1; đầu ra vùng loa xanh lá (3) w1; nguồn đỏ (1) w2; tín hiệu báo cháy vào đỏ (1) w1 (không phải nguồn).
- **Nguồn**: đánh số vòng tròn theo nguồn cấp thực tế (vd số 1 = 24VDC cấp bộ báo cháy, phát âm thanh, PA, bộ mở rộng vùng; số 2 = AC từ PDU cấp switch, bộ quản lý, dãy ampli; PDU cấp trực tiếp bộ nguồn 24VDC; UPS cấp vào PDU). Kiểm số ổ PDU; tiết diện cáp và tải vùng: cần hỏi.
- **Nhãn**: ghi số lượng CAT6, loại cáp (AUDIO CABLE, POWER CORD), dải số vùng loa liên tục không trùng/thiếu ở từng PA và bộ mở rộng vùng, cùng số vòng tròn nguồn tương ứng.

## Tủ UPS và ắc quy
- **Thứ tự thiết bị**: tách sơ đồ đấu nối (trái) và mặt bố trí rack (phải); trong rack các bộ UPS và bộ pin mở rộng đặt nửa dưới, có khay đỡ cố định. Tủ ắc quy ngoài thể hiện đủ 6 hình chiếu (trên: ngoài trước/sau/bên; dưới: trong trước/sau/bên) với các tầng kệ bình và MCB ở kệ mặt trước phía dưới.
- **Dây đi/đến**: mỗi UPS có 1 đường INPUT 220VAC, 1 đường OUTPUT (có thể dùng 1 dây đại diện ghi nhiều nhánh đích như PDU tủ trung tâm, các tủ tầng) và 1 đường nối sang tủ ắc quy ngoài hoặc nối tiếp ngang sang các bộ pin mở rộng bằng cáp nguồn pin (phân nhánh DC, cấu hình nối bình bên trong, tiết diện cáp DC và căn cứ chọn MCB: cần hỏi).
- **Màu dây**: nguồn đỏ (1) w2, đầu vào/ra kết thúc bằng `_Integral`.
- **Nguồn**: ghi rõ nguồn vào 220VAC 50–60Hz và toàn bộ đích cấp ra của từng UPS; công suất UPS, số bình, tiết diện cáp chỉ ghi khi dự án đã chốt (cần hỏi).
- **Nhãn**: ghi đủ INPUT, OUTPUT, hệ thống, PDU/tủ đích ở cả hai đầu đi và đến; tủ ắc quy kèm bảng thông số (kích thước, số tầng, hướng cáp vào từ dưới phía sau, tổng số bình = số bình mặt bên × số tầng × số tủ).

## Lỗi thường gặp trong bản mẫu
- **Nhãn & thông tin thiếu/sai**: còn chữ mẫu `x PORT`; NVR thiếu tên/số kênh; nhãn thiết bị chồng chữ khi xuống dòng; dây đại diện không chỉ rõ thứ tự cổng vật lý; tên block ODF đếm theo sợi nhưng nhãn ghi gấp đôi theo cổng duplex.
- **Lệch mặt đứng, sơ đồ và block**: số cổng switch khác nhau giữa sơ đồ và mặt đứng; tên hệ hoặc cỡ tủ trên nhãn khác tên block/hệ thực tế; ONU dùng block của loại thiết bị khác; chiều cao bao hình chiếu bình ắc quy không khớp giữa mặt trước và mặt bên, bao bình mặt bên chồng nhau (không dùng bao block làm kích thước chế tạo).
- **Sai nguồn & thiếu ổ**: số tải vẽ vượt số ổ PDU; nhãn hệ trên thân PDU lệch với số vòng tròn nguồn ở thiết bị; sao chép nhầm tham chiếu nguồn tầng đi/đến (tự trỏ về chính nó hoặc hai tầng trỏ vòng nhau); mặc định mọi số vòng tròn là PDU hay mọi dây đỏ là nguồn, mọi dây magenta là audio.
- **Lỗi vẽ dây & thiếu đường trục**: đầu dây nguồn hở không chạm mép thiết bị (lệch vài mm); đoạn dây rẽ chồng lên nhau; chuỗi CAT6 nối tiếp giữa các ampli xung đột với nhánh cấp trực tiếp từ bộ điều khiển; thiếu nhãn đường trục quang MM ở tầng có ONU.
