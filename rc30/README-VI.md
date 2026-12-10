# FULL8 RC30 (RC26 gốc + face Ronaldo 2017, không có Master League / V32)

Áp y hệt RC26: chép đè `assets/` + `classes5.dex` vào APK V19.1, ký khóa cũ, cập nhật đè (không xóa data).

## RC30.1
- Nền: FULL8 RC26 TRANSFER RESTORE + face Ronaldo 2017 (NR17) cho 88044950524330. Không có quỹ đạo bóng, không có Master League.
- My League Y17 Champion League: 3 lượt, 33 vòng (mùa mới; mùa đang đá giữ lịch cũ).
- Sức mạnh 2016/17: Real Madrid, Barcelona đỉnh cao; Bayern, Juventus, Liverpool bám sát; PSG, Chelsea, Man City, Atlético; Spurs, Roma, Man United.
- Ghi bàn / kiến tạo đội máy theo mùa 2016/17: Messi, Ronaldo thời đỉnh cao: số bàn xấp xỉ hoặc hơn số trận (thường 33-43 bàn / 33 trận), kiến tạo Messi nhiều hơn Ronaldo; Suárez, Neymar, Lewandowski, Kane, Cavani, Salah, Agüero, Griezmann, Džeko, Dybala, Costa...; kiến tạo De Bruyne, Eriksen, Messi, Neymar, Di María, Müller, Kroos, Modrić...
- Tỉ số Y17 giữa các đội lớn: ít 0-0, nhiều trận mở.
- Tên CLB đầy đủ cho UCL và Y17 (Paris Saint-Germain, FC Bayern München, Atlético de Madrid, Tottenham Hotspur, Inter, AC Milan, Napoli...).
- Ảnh thẻ Ronaldo 2017: thẻ 88042803047215 (thẻ Honda đã áp Ronaldo) và 88044950524330 luôn hiện ảnh Ronaldo, cả ảnh mini 128x128 lẫn ảnh thẻ lớn 184x256 (nền xám), qua cơ chế ảnh tùy chỉnh của game. Ảnh bạn tự nhập sau đó vẫn thay được.

## RC30.2 - đội hình Y17 chuẩn 2016/17 - 2017/18 (sửa trong thư viện game libselect_team.so)
- Mỗi cầu thủ chỉ ở một CLB, số áo đúng mùa đó, đội hình chính 11 người hợp lý:
  - Real Madrid: Hazard số 7 thay Ronaldo; thêm Lucas Vázquez (17); bỏ Pepe.
  - Barcelona (11 -> 16): thêm Cillessen (13), Nélson Semedo (2), Digne (19), André Gomes (21), Denis Suárez (6).
  - Chelsea 2016/17: bỏ Hazard, Lampard, Mata, Čech, Oscar; thêm Begović (1), Chalobah (14), Aké (16), Christensen (27); Costa ở lại Chelsea.
  - Juventus: bỏ Alves, Pirlo, Pogba, Vidal, Thuram; thêm Szczęsny (23), Douglas Costa (11), Lemina (18), Rincón (28), Pjaca (20), Rugani (24), Kean (34); Benatia ở Juve.
  - Bayern: bỏ Benatia, Bernat, Ulreich; thêm Javi Martínez (8).
  - Liverpool 2017/18: bỏ Alisson, Fabinho, Shaqiri, Origi, thêm Emre Can (23), Alberto Moreno (18).
  - PSG: bỏ Zlatan, Sirigu; thêm Mbappé (29), Lo Celso (18); Alves, Lucas Moura ở PSG.
  - Man City: thêm Bernardo Silva (20).
  - Atlético: bỏ Diego Costa, Forlán, Trippier; thêm Santiago Arias (4), Thomas Partey (5), Vietto (20).
  - Tottenham: Trippier (2) về Spurs; bỏ Bale, Lucas Moura, Ndombélé, Lo Celso, Reguilón; thêm Gazzaniga (22), Davinson Sánchez (6), Walker-Peters (37), Janssen (9).
  - Roma: Alisson ở Roma; bỏ Benatia, Candela, Aldair, Candreva, Paredes; thêm Juan Jesus (5), Vermaelen (15), Gerson (30), Schick (14).
  - Man United: bỏ Rooney, Fletcher, Evans, Blind; thêm Lukaku (9), Lindelöf (2), Luke Shaw (23).
- Dữ liệu game không có nhiều cầu thủ thời đó (Pjanić, Khedira, Matuidi, Higuaín, Mandžukić, Boateng, Robben, Dele Alli, Dembélé (Spurs), Fàbregas, Nainggolan, Manolas, Juanfran, Filipe Luís...) nên chỉ dùng người có thẻ trong game.
- Messi và Ronaldo (đội máy): 33-37 bàn mỗi mùa 33 trận, theo nhịp từng mùa; vẫn có trận tịt ngòi khi gặp đội khó.

## RC30.4
- Bỏ trang League ngoài launcher (RC30.3). Mọi thứ nằm trong **My League trong game**: tỉ số, bảng xếp hạng, tab Score/Assist.
- Người ghi bàn/kiến tạo của máy trong Y17 theo đúng tỉ lệ đóng góp thực tế mùa 2016/17–2017/18 của từng cầu thủ (Lewandowski, Kane, Salah, Cavani, Džeko, Dybala, Costa, Griezmann, Agüero... là chân sút chính; Eriksen, De Bruyne, Koke, Müller, Di María, Pogba... là người kiến tạo chính).
- Messi: luôn 33–37 bàn mỗi mùa 33 trận, khoảng 5–13 kiến tạo; đạt mốc rồi thì không ghi thêm.
- Barça và Real chênh rõ hơn với phần còn lại; Liverpool/Juve/Bayern bám sau.
- Trận bạn đá: Score/Assist lấy đúng người ghi bàn/kiến tạo thật trong trận.

## RC30.5
- **Sửa lỗi không vào được game** (RC30.1–30.4): `noodle_hair.py` lệch checksum với `noodle_bundle.json` → mod dừng ở BLOCKED_MOD_NOT_READY. Từ bản này mỗi build đều được kiểm tra lại toàn bộ checksum trước khi đẩy.
- Y17: nhóm mạnh nhất Barcelona, Bayern, Juventus, Liverpool; Real (mất Ronaldo) xuống nhóm 2 cùng PSG, City, Atlético, Chelsea; Spurs, Roma, United nhóm 3.
- Không có tab/trang thống kê riêng nào; chỉ luật giải, tỉ số và người ghi bàn/kiến tạo trong My League của game.

## RC30.6
- **Áo Juventus My League (Y17)**: sân nhà = template trắng-đen bạn gửi (Jeep, Cygames sau lưng, scudetto, logo Serie A), sân khách = áo xanh camo bạn gửi dựng lại theo layout áo của game. Font số Adidas (như áo Real 2017), số đen trên áo nhà, trắng trên áo khách; có cả ảnh áo trong menu chọn áo.
- Kỹ thuật: giống cách áo Real 2017 (đội 351) — texture trong gói áo pc9303 + file đồng phục trong dt870, gắn vào đội ảo "eFootball FC KIT1" (5063) nên không đè áo của câu lạc bộ thật nào; Juventus Y17 trỏ áo sang đó.

## RC30.7
- **Sửa áo Juventus không đổi**: bảng "đội → áo" của My League được biên dịch cứng trong `libselect_team.so`, RC30.6 chỉ đổi file JSON nên game vẫn dùng áo cũ. Giờ vá cả trong `.so`.
- Font số áo Juve: đen trên áo nhà, trắng trên áo khách (RC30.6 lỡ dùng font xanh của Real).
- **Áo PSG Y17**: sân nhà = template bạn gửi (Fly Emirates, sọc đỏ giữa, Nike), số trắng; sân khách = bản trắng cùng logo, số navy. Gắn vào đội ảo "eFootball FC KIT2" (5064).
- **Neymar sang PSG** số 10 (cánh trái, PSG 2017/18), Mbappé cánh phải, Di María lùi giữa, Draxler dự bị, Lucas Moura rời đội. Neymar ~20% bàn và ~17% kiến tạo của PSG (mô phỏng: 13–15 bàn, 9–12 kiến tạo/mùa).
- **Barça kiểu 2018/19**: Ousmane Dembélé số 11 thay Neymar ở cánh trái.

## RC30.8
- **5 mặt GLB của bạn** chuyển bằng chính bộ chuyển GLB→mặt của V32 (chạy trên máy build), đóng thành mặt riêng như cách RC24 thêm Ronaldo 2007/2020, gắn vào 5 thẻ Cristiano Ronaldo chưa có mặt riêng:
  - Cris05 → thẻ 52784879636906 (profile RQ05, pc9504)
  - Criswc06 → thẻ 52847425098154 (RQ06, pc9505)
  - cris20 → thẻ 105802492809642 (RQ20, pc9506)
  - Cris21 → thẻ 106723780071850 (RQ21, pc9507)
  - Ronaldo_JR → thẻ 105773233344938 (RQJR, pc9508)
- 5 thẻ này được gắn sao sẵn trong Favorites của launcher (một lần; bỏ sao thì không tự thêm lại).
- Lưu ý: bộ chuyển V32 tự ghi chú mặt là "gameReady: false" (pháp tuyến/SRO tạm, khớp miệng chờ engine) — cần thử trên máy.

## RC30.9
- **Sửa lỗi không vào được game ở RC30.8**: 5 container mặt mới (pc9504–pc9508) chỉ được ghi vào release-manifest, thiếu trong ui6-runtime-manifest (danh sách file game giải nén ra máy) → lúc đăng nhập mod tìm không thấy pc9504 và dừng. Giờ ghi vào cả hai; bước kiểm tra trước khi đẩy cũng kiểm luôn điều này.

## RC30.10
**Launcher (thiết kế lại giao diện, không đổi tính năng)**
- Tông xanh biển mới cho mọi trang và mục con: Home, Players (danh sách, chi tiết, 5 tab Abilities/Positions/Skills/Boosters/Appearance), Player Catalogue, bộ lọc, các bảng chọn, Cards, Saves, Storage.
- Thanh trạng thái tài nguyên chỉ ở Home; trang con có tiêu đề gọn một dòng. Bỏ các lối tắt trùng với thanh dưới; mỗi lối tắt có icon riêng (UCL cúp, World Cup quả địa cầu, Match Settings thanh trượt).
- Tab không còn xuống 2 dòng; thanh "Select multiple / sắp xếp / lưới" gọn một hàng; giỏ hàng chỉ hiện khi đang chọn.
- Dọn chữ Trung/Việt lẫn trong Saves, Storage, Help.
- **Chống lag/chậm**: bỏ nền cố định khi cuộn, bỏ blur và đổ bóng nặng (nguyên nhân giật khi cuộn trong WebView); ảnh thẻ tải song song 8 ảnh, tải trước khi sắp cuộn tới; ảnh thẻ lấy từ mạng được **lưu lại trong máy** — lần sau hiện ngay, không chờ mạng.

**Mặt / ảnh thẻ**
- Thẻ **89138556572074**: mặt Ronaldo 2017 (profile NR17, cùng mặt của thẻ ảnh Honda 88042803047215) và ảnh thẻ của 89138288266704 (mini + ảnh lớn).
- 5 mặt GLB: sửa lỗi không hiện — material tóc HQ của bộ chuyển V32 cần texture `T_4522_Hair_High_SRO` (dữ liệu CR7 của V32) mà RC26 không có; giờ dùng material tóc như mặt Ronaldo 2007 của RC26 (không phụ thuộc gì thêm). Tất cả tài nguyên ngoài mà 5 mặt cần đều là tài nguyên mặt Ronaldo 2007 cũng dùng.
- Log chẩn đoán (`noodle-hair-status.json`) có thêm bộ đếm của hook mặt và profile/đường dẫn mặt gần nhất, để soi nếu còn lỗi.

**Nhập GLB trong Card studio (như V32)**
- Card studio có nút **◉ GLB Face**: nhập ID thẻ, chọn file .glb (≤32MB) → máy tự chuyển (bộ chuyển GLB của V32, chạy trên máy) → đóng và mở lại app là thẻ mang mặt mới. Tối đa 8 thẻ, có nút xoá.
- Kỹ thuật: thêm lớp mã hoá texture `FaceTextureCodec` của V32 vào `classes5.dex`; thư viện numpy/Pillow (gói requirements của V32, giữ nguyên các thư viện cũ); 20 module chuyển mặt của V32 đổi tên `v32_*` để không đụng module RC26; `libnoodle_hair.so` có 8 khe mặt động (RU01–RU08) mà Python điền ID thẻ lúc chạy.
- **Bản này có `classes5.dex` mới — nhớ chép cả `classes5.dex`.**

## RC30.11
- **Sửa lỗi màu ảnh Ronaldo đè ảnh Honda** (thẻ 88042803047215 và 88044950524330): ảnh bị lưu sai thứ tự kênh màu (đỏ/xanh đảo) nên da xanh, áo đỏ. Đã sửa, và tự thay trên máy đã lưu bản lỗi (ảnh bạn tự nhập cho 2 thẻ này thì giữ nguyên).
- **Chép ảnh thẻ** (Card studio → ◉ GLB Face → Copy card pictures): nhập ID thẻ nguồn và thẻ đích → chép cả ảnh mini lẫn ảnh thẻ lớn, lấy đúng ảnh gốc trong dữ liệu game (không có thì tải từ efootballhub). Thẻ 89138556572074 tự nhận ảnh gốc của 89138288266704 ngay lần mở đầu tiên.
- **Saudi Pro League** thay Eredivisie trong My League (giải 125), 34 vòng:
  - CLB thật trong game (đội hình, áo, logo gốc): Al Nassr, Al Hilal, Al Ahli, Al Ittihad.
  - 14 CLB đè lên đội Hà Lan (đổi tên trong game): Al Qadsiah (Feyenoord), Al Shabab (PSV), Al Ettifaq, Al Taawoun, Al Fateh, Al Khaleej, Al Fayha, Al Riyadh, Al Okhdood, Al Kholood, Damac, Al Najma, Neom, Al Hazem.
  - Ivan Toney (Al Ahli) và Julián Quiñones (Al Qadsiah) mỗi mùa 26–30 bàn; Al Nassr/Al Hilal mạnh nhất.
  - Logo 14 CLB đè: chưa có (game không có dữ liệu logo các CLB này; tải logo từ Wikipedia bị chặn).

## RC30.12
- **Kit Studio** (launcher → Shortcuts → Kit Studio): chọn giải (UCL, Saudi Pro League, World Nation League, Y17, Y08) → đội → Home/Away → chọn ảnh → Preview → Save kit. Đóng và mở lại app để thấy áo trong game.
  - "Shirt photo": ảnh áo thật (mặt trước, nền trơn; ảnh mặt sau tuỳ chọn). Thân trước lấy từ ảnh, thân sau lấy hoạ tiết áo, tay/quần/tất/cổ áo/số áo chỉnh màu được.
  - "Kit template": texture áo PES/eFootball (ảnh vuông) dùng nguyên.
  - Tối đa 80 áo tự tạo; nút Remove để trả lại áo gốc.
- **Real Madrid 2017 (Y17)**: áo sân khách tím 2016/17; áo sân nhà giữ nguyên.
- **Saudi Pro League**: Al Hilal mạnh nhất; top 5 luôn là Al Hilal, Al Nassr, Al Ittihad, Al Ahli, Al Qadsiah; khoảng 3 bàn/trận, hoà ~25%. Logo 14 CLB thay trong game. Al Okhdood → Abha, Damac → Al Faisaly, Al Najma → Diriyah (theo logo bạn gửi).
- **Transfer**: có thêm giải Saudi Pro League.
- **Thẻ 88044950524330**: ảnh thẻ Ronaldo Juventus 2020 (Big Time) và face GLB Ronaldo Juve 2020 (tự gắn ở lần mở app đầu tiên, hiện từ lần mở sau).

## RC30.13
- **Sửa lỗi không vào được game** (RC30.12: "Newer local live resource is missing or changed: pc9521"): bước kiểm tra tài nguyên lúc đăng nhập giờ tìm đúng container face GLB (pc9521–pc9528) và áo Kit Studio (pc9540) trong thư mục con của chúng.
- **Al Qadsiah**: tiền đạo cắm đá chính được thay bằng Julián Quiñones (ID 105624788652267) trong đội hình thật. App tự lưu thành một chỉnh sửa Transfer của giải 125 khi đã có ảnh chụp đội hình (vào game 1 lần → mở lại app → vào game).
- **Y17 – thẻ không có mặt**: Harry Kane dùng thẻ thường 47287 (thẻ cũ cần mẫu mặt không có trong dữ liệu). Cầu thủ không có mặt trong dữ liệu game được thay bằng cầu thủ cùng CLB có mặt: Chalobah → Loftus-Cheek, Begović → Zappacosta, Zouma → Tammy Abraham, Denis Suárez → Paulinho, Pjaca → Bernardeschi, Javi Martínez → Juan Bernat, Draxler → Paredes, Gaitán → Rodri, Mata → Daley Blind.
- **Giao diện**: toàn bộ hộp thoại Java của launcher (Transfer, chỉnh đội, Equipment, Single Player, Diagnostics…) có nền xanh biển bo góc, nút bo góc viền xanh, nút chính gradient, ô nhập bo góc. Catalogue gọn lại: nút ←, tiêu đề và số thẻ trên một dòng.
- **Bấm nhanh hơn**: thao tác người dùng (mở thẻ, danh sách, catalogue) luôn chạy trước. Ảnh thẻ chỉ tải khi rảnh, tối đa 2 cái một lúc, nên không còn xếp hàng sau ảnh.

## RC30.14
- **Sửa lỗi kẹt khi vào game sau đăng nhập**: game luôn tải container theo tên phẳng `/livedata/<tên file>`, nên container face GLB (pc9521…) và áo Kit Studio (pc9540) nằm trong thư mục con bị 404. Giờ chúng luôn có bản phẳng trong `livedata/` (file cũ trên máy được tự chuyển ở lần mở app tới), và khi xoá face/áo thì bản phẳng cũng xoá theo.

## RC30.15
- **Kit Studio và GLB Face nằm trong Card studio** (web view của launcher không có bộ chọn file, nên không chọn được ảnh). Nút "Kit Studio" và "GLB Face" ở launcher mở Card studio và tự mở đúng bảng. Trong Card studio còn có nút nổi "👕 Kit Studio" phía trên "◉ GLB Face".
- **Transfer · Edit Member → "Name & Shirt Name"**: đổi tên cầu thủ và tên in trên áo cho bất kỳ thẻ nào (không cần sở hữu). Lưu chung vào hồ sơ tên theo ID thẻ mà game áp dụng native; có hiệu lực từ lần vào game tiếp theo.
- **Ảnh thẻ tải nhanh hơn**: gom một lần gọi cho cả màn hình thẻ (tối đa 24) thay vì mỗi thẻ một lần. Ảnh lưu trong máy được thu nhỏ đúng cỡ hiển thị (nhỏ hơn khoảng 10 lần). Ảnh chưa có thì trình duyệt tải song song, không đi qua cầu nối.

## RC30.16
- **Sửa face GLB không hiện**: đầu chuyển từ V32 tham chiếu vật liệu lông mi `MI_Head_Eyelash04Occlusion00`, vật liệu này chỉ có ở V32, V19 không có. Thiếu gói này nên game bỏ qua cả cái đầu. Giờ mọi đầu GLB trỏ tới `MI_Head_Eyelash01Occlusion00` của V19 (giống đầu R7A2 vẫn chạy được):
  - 5 face Ronaldo tĩnh (pc9504–pc9508) đã build lại;
  - face nhập trong Card studio được sửa ngay lúc chuyển đổi;
  - face đã nhập sẵn trên máy (ví dụ Ronaldo Juve 2020, pc9521) tự được sửa ở lần mở app đầu tiên.
- Diagnostics giữ lại bộ đếm hook face (`rc30_stats`, `last_face_profile`, `last_asset_path`…) sau khi thoát game, để còn kiểm tra nếu face vẫn chưa hiện.

## RC30.17 (chẩn đoán face)
- Thư viện face (libnoodle_hair.so) ghi lại 32 ID thẻ gần nhất mà game đưa vào hook nạp đầu. Diagnostics hiển thị chúng ở `rc30_face_cards`, kèm bảng slot GLB (`rc30_glb_table`) và trạng thái ghi bảng (`rc30_glb_status`), giữ lại cả sau khi thoát game. Mục đích: biết chính xác ID mà game dùng khi nạp đầu cho các thẻ Ronaldo GLB.

## RC30.18
- Thẻ **88044145348047** dùng face **CR JR** (profile RQJR, container pc9508, dùng chung với thẻ 105773233344938).
- Vẫn giữ bộ ghi ID thẻ của hook face (RC30.17) để kiểm tra.

## RC30.19 (chẩn đoán face)
- Bản chụp hook face không còn bị phiên mở game không đá trận ghi đè. Danh sách `rc30_face_cards` ghi đủ 32 ô, kể cả ID 0.

## RC30.20 - sửa face GLB không hiện
- Nguyên nhân (đã chạy thử chính hook face trong trình giả lập ARM64): hook RC26 luôn tìm mặt theo tên có hậu tố biến thể, ví dụ `SK_RQ05ep00v0313_Face`. Face codex có đủ 4 tên (`R7A2`, `R7A2ep00v0313`, `R7A2ep01v0291`, `R7A2lg00v0000`), còn gói GLB của mình trước đây chỉ có tên trơn `SK_RQ05_Face`, nên game không tìm thấy mặt.
- Năm face tĩnh (RQ05, RQ06, RQ20, RQ21, CR JR) và mọi slot GLB nhập từ Card Studio giờ có đủ 4 tên, mỗi gói khoảng 7 MB.
- Slot GLB nhập từ Card Studio được ưu tiên hơn face cũ của cùng thẻ. Trước đây thẻ 88044950524330 vẫn ra NV17 của RC26.
- Slot GLB đã nhập trên máy được dựng lại tự động một lần khi mở app. Sau khi mở app, chờ khoảng 1 phút rồi tắt hẳn app và mở lại.

## RC30.21 - face CR JR + Team Tactics
- **CR JR (88044145348047):** GLB gốc chỉ có một lưới gộp, không có răng/khoang miệng và lớp nhãn cầu riêng, nên bộ chuyển đổi dùng miệng mẫu (miệng khép, móm). Đã ghép răng/khoang miệng và nhãn cầu của bản 105802492809642, căn theo môi và mắt của JR (sai lệch trung bình 1,5 mm). Giờ JR chuyển đổi giống hệt 105802492809642: 977 đỉnh răng, 3296 đỉnh mắt, miệng dùng hình học răng thật.
- **Team Tactics (nút mới trong launcher, cạnh Transfer):** chọn giải (UEFA, Saudi, World, Y17, Y08), rồi chọn đội:
  - Lối chơi: Possession Game, Quick Counter, Long Ball Counter, Long Ball, Out Wide, Overload.
  - Độ ăn ý (độ thông thạo lối chơi của HLV): 1–99.
  - Phong độ A–E cho toàn đội trong My League, hoặc Auto.
  - Lối chơi và độ ăn ý được ghi thẳng vào bảng Tactics/Coach trong bộ nhớ game, không sửa file game. Phong độ đi qua hook phong độ có sẵn. Có hiệu lực từ trận tiếp theo.
- Chỉ thị nâng cao (advanced instructions) không có trong dữ liệu đội của game này, nên chưa làm.

## RC30.22
- **Thẻ 89138556572074:** trở lại mặt R9D2 "Ronaldo 2027" như RC26 gốc. Ảnh thẻ chép từ 89138288266704 vẫn giữ.
- **Ronaldo 2027 (R9D2):** chỉnh texture da cả 4 biến thể. Da mặt bớt cam để cùng tông với da cổ và thân; vệt bóng tối vẽ sẵn dưới hàm được làm đều, nên chỗ nối cổ không còn bị ngấn. Môi, lưỡi, răng và mắt giữ nguyên.
- **CR JR:** da chuyển về đúng tông của bản 105802492809642, các đốm sáng vẽ sẵn được nén lại nên mặt hết bóng loáng. Toàn bộ chuỗi mip được ghi lại.
- **Team Tactics:** thêm hai phần:
  - Sức mạnh đội trong giải (hạng 1 mạnh nhất đến hạng yếu nhất), ảnh hưởng tỉ số máy với máy và bảng xếp hạng.
  - Bàn thắng/kiến tạo từng cầu thủ: Rare, Normal, Good, High, Star, Superstar. Từ Star trở lên, cầu thủ thành chân sút chính của đội.
- Không thêm đội nào vào các giải (theo yêu cầu).

## RC30.23
Có 2 bản: **FULL8-RC30** (không quỹ đạo) và **FULL8-RC30-KNUCKLE** (bật quỹ đạo sút kiểu Ronaldo).
- **Face:**
  - 106781745353130: mặt Ronaldo 2017 (NR17, giống thẻ Honda).
  - 106734785925546: mặt Ronaldo 2027 (R9D2).
  - Ronaldo 2027 mở miệng được: trọng số xương hàm cho môi dưới, răng dưới và cằm được làm lại (trước chỉ khoảng 11%). Môi trên giữ nguyên.
  - Ronaldo 2027: da mặt sáng hơn, bớt cam để khớp với cổ và thân.
  - Ronaldo JR: khe miệng há vẽ sẵn trên texture được tô lại thành môi khép, có đường môi mềm. Hết vết nứt khi cử động.
- **Ảnh thẻ:** 105802492809642 = Ronaldo Juventus, 106781745353130 = Ronaldo Real Madrid (từ hai file zip). Thẻ 88044145348047 đổi tên thành "Ronaldo JR".
- **Card Studio:** thêm nút "🖼 Card Photo" để căn ảnh thẻ 184×256 và miniface 128×128 bằng khung (kéo/zoom). Ảnh lưu vĩnh viễn vào thẻ.
- **Kit Studio:** áo được đăng ký cho cả mã giải My League của đội (trước chỉ đăng ký mã 0, nên trận My League không nhận). Trạng thái hiện trong diagnostics (`rc30_kits_status`).
- **Transfer (launcher):** UCL đúng 18 đội My League với tên chuẩn (trước lẫn các đội của Event Mode). Event editor giữ nguyên.
- **Match Settings:** thêm Slow Motion (0.75× / 0.65× / 0.5×).
- **90/120 FPS:** tự khởi động lại tính năng fps gốc nếu chưa chạy, và lưu trạng thái lúc trong trận vào diagnostics (`rc30_fps`).
- **Launcher:** giao diện đen–vàng kiểu CR7.

## RC30.24
- Ronaldo 2027 (R9D2): quay về màu da RC26; cổ nối liền với mặt (màu quai hàm kéo xuống cổ, có vân da); răng/lưỡi hết đốm đen, khoang miệng màu đỏ sẫm; mở miệng tròn tự nhiên; thẻ 106734785925546 dùng bảng da thân số 2 cho khớp đầu.
- Ronaldo JR: môi ghép từ face Ronaldo Juve (105802492809642).
- Ronaldo 2017 (NR17): mắt nâu, lòng trắng sạch như Ronaldo 2027.
- Kit Studio: đi đúng đường của áo Juventus 2017 (đội ảo 5101–5140, áo nhà/khách của một đội chung một đội ảo); đội chỉ có áo nhà thì mặc áo đó cho cả hai lượt.
- Saudi Pro League: tên + logo giải (RSL), chọn được Al Nassr / Al Hilal, logo Al Ahli, Al Ittihad, Al Ettifaq.
- Game Speed: thêm +0.5 / +0.65 / +0.75 (bỏ Slow Motion).
- Miniface 105802492809642 và 106781745353130 căn theo tỉ lệ thẻ gốc của game.
- Launcher: ảnh poster Ronaldo của anh (giữ nguyên, chân ảnh hòa vào nền tối), tiêu đề CRISTIANO RONALDO font League Gothic + "The Goat" nghiêng xám, icon số 7; các mục xếp theo nhóm; danh mục cầu thủ không bị dựng lại mỗi lần tải ảnh, ảnh thẻ tải song song, khởi động Python nhẹ hơn.
- Trong tệp có hai gói delta: RC30-DELTA.zip + RC30-DELTA-2.zip.

## RC30.25
- Kit Studio: thêm đường native — hook áo của game (kit_hook) đổi đội có áo tự làm sang đội áo ảo (5101–5140) trước khi game lấy áo; Python không còn nhầm phía nhà/khách.
- Ronaldo 2027: hàm mở vừa phải (không biến dạng khi điều khiển), răng trên hiện đủ thân răng, khe răng không còn lỗ đen; thân/cổ dùng bảng da 3 (một lần; chỉnh lại được ở Player editor).
- Ronaldo JR: môi của chính JR khép lại, tông môi nam; rig miệng mới (môi không bị kéo, chỉ cằm theo hàm) vì đầu GLB không có khoang miệng.
- Logo Al Ittihad / Al Ahli: dùng huy hiệu riêng (id ảo 5150/5151) thay cho huy hiệu cũ trong dữ liệu game.
- Miniface 2 thẻ Ronaldo Juve/Real: đầu thấp và lệch phải như thẻ gốc, nền phía nhãn CF/chỉ số dịu lại.

## RC30.26
- Ronaldo 2027 (R9D2): hàm mở theo trọng số của Ronaldo 2017 (đã làm mượt, không rách môi), tấm chắn trong miệng lùi ra sau răng, khoang miệng đỏ sẫm.
- 106734785925546: đầu R9D2 + thân/tóc/chuyển động lấy theo 89138556572074 (bản Ronaldo 2027 thứ hai).
- Ảnh thẻ 89138556572074: ảnh Al Nassr mới, nền xanh như RC26.
- Player editor: nhóm lại (Looks / Abilities / Movement / Profile), chọn màu da có ô màu, Quick Abilities (99 hàng loạt).
- Team Tactics: nâng chỉ số cả đội trong Transfer.
- Tìm cầu thủ không dấu (Quinones → Quiñones).
- Kit Studio: tuỳ chọn hiện/ẩn tên cầu thủ trên áo.
- Saudi Pro League: tên cầu thủ thật cho 14 CLB (trừ Al Hilal, Al Nassr, Al Ahli, Al Ittihad).
- RC30.26b: 89138556572074 đi cùng đường đầu với 106734785925546 (cổ không lệch màu); tóc Ronaldo JR hết viền đen (nứt); launcher dựng sẵn danh sách cầu thủ và catalogue ngay khi mở app.

## RC30.27
- Ronaldo 2027: cổ (dưới hàm đến vai) dùng trọng số xương cổ/xương đòn của Ronaldo 2017, không xoay theo đầu nên không nứt ngang ở cổ áo.
- Ảnh thẻ: Ronaldo Juve / Real Madrid trở lại ảnh DIY ban đầu; 89138556572074 trở lại ảnh thẻ gốc.
- Logo Al Ahli / Al Ittihad: bỏ cách đổi id huy hiệu (làm mất logo), dùng lại huy hiệu riêng theo id thật.
- Bản KNUCKLE: bóng lên cao hơn, cắm mạnh hơn, áp từ lực sút thấp.

## RC30.28
- Ronaldo JR: miệng mở thật như Ronaldo 2017 — khép kín khi không cử động; khi há: môi trên đứng yên, môi dưới + cằm theo hàm, góc miệng bo tròn, không rách/không giãn màng; răng trên hiện khi há (men răng sạch, chân răng màu lợi), răng dưới/lưỡi theo hàm; đường nối cằm–cổ không nứt. Ảnh kiểm tra: preview/jr_mouth_rc30_28.png.
- Kit Studio (My League, Transfer): chỉnh cỡ tên và số áo (lưng, ngực, quần) bằng thanh trượt 60–108 %, xem trước bản vẽ theo tỉ lệ với chiều cao in tính bằng mm.
- Saudi Pro League: tên thật cho TẤT CẢ cầu thủ của 14 CLB (trừ Al Hilal, Al Nassr, Al Ahli, Al Ittihad), theo đội hình hiện tại trên Wikipedia, khớp vị trí; tên bản RC30.26 được thay, tên bạn tự đặt được giữ.
- Launcher: mở nhanh hơn (bỏ một lượt gọi dịch không cần thiết, gọi info song song).
- Bản KNUCKLE: ghi chẩn đoán cú sút (10 lần/giây, 40 giây cuối: các trường thay đổi của quả bóng + sự kiện sút) vào rc30-ball-trace.json và báo cáo chẩn đoán.
- My League > 20 đội: phần lịch thi đấu hỗ trợ (đã thử 22/24/26 đội: mỗi cặp gặp đúng 2 lần); cấu hình native được biên dịch sẵn và khoá hash nên chưa đổi số đội — cần thử trên máy trước.

## RC30.29
- Ronaldo 2027 — cổ: cả dải dưới cằm (z 150–161) dùng trọng số cổ/xương đòn của Ronaldo 2017 (trước đây chia đều cho 5 xương, có cả xương hàm, nên cổ bị kéo méo khi điều khiển cầu thủ); màu cổ lấy theo da cằm.
- Ronaldo 2027 — miệng: mở hình bầu dục, khoé không còn vuông; hàng răng trên hiện rõ khi há như Ronaldo 2017; bỏ lớp răng phụ phía sau (gây gai nhọn), mặt trong môi trên đứng yên theo đầu; mỗi khối răng chuyển động liền một khối; lưỡi đỏ sẫm, không còn trông như hở lợi.
- Ronaldo JR: da rám nắng như ảnh thật, lông mày dày, thẳng, đen đậm, đuôi thon; thân thẻ 88044145348047 mặc định tông da 3 (giữ nếu bạn đã tự chọn).
- Bản KNUCKLE — chỉ knuckle và dipping: knuckle chỉ áp từ ~72 km/h (≈ 45 % lực) trở lên, bóng bốc lên lâu hơn rồi cắm mạnh; dipping lên cao hơn và chúi gắt hơn. Độ cao đỉnh 2,56–2,60 m chưa đo được trên máy — gửi rc30-ball-trace.json sau vài cú sút để chỉnh chính xác.

## RC30.30
- Ronaldo 2027 — kiểm tra lỗi "kéo dài khi điều khiển": khung xương và bảng xương 2 phần lưới khớp với Ronaldo 2017 (không có LOD lệch xương). 674 đỉnh môi/khoé/lông mày đang gắn vào xương mặt 9, 16–20 (Ronaldo 2017 không dùng) được chuyển sang xương đầu/hàm — loại một nguyên nhân nghi ngờ; cần thử trên máy để xác nhận. JR giữ nguyên (bạn xác nhận JR không lỗi).
- Ronaldo 2027: răng trên gọn và ngắn hơn (chân răng rút 12 %), răng dưới hiện ra khi há như Ronaldo 2017, lợi đỏ sẫm (hết mảnh hồng), bỏ dải lưới kéo gai ở hai khoé; da cổ dưới mịn, cùng tông với da cằm (hết sọc kéo dãn).
- Ronaldo JR: môi vẽ lại theo hình 3D (mỏng như ảnh thật, đường khép trùng chỗ tách khi há), ria mép nhạt tuổi 17, da rám, lông mày dày đen thẳng.

## RC30.31
- **Nguyên nhân thật của lỗi "gai/kéo dài khi điều khiển" (Ronaldo 2027) và "mắt, môi, lông mày, tóc không dính vào đầu" (Ronaldo JR):** cả hai mặt có 2 LOD. LOD xa (dùng khi điều khiển, góc camera xa) có bảng xương riêng và ngắn hơn: R2027 chỉ có 6 xương (4, 5, 6, 7, 72, 106) và phần thứ hai chỉ có 1 xương. Các bản trước ghi trọng số theo bảng của LOD gần vào cả LOD xa, nên chỉ số xương trỏ ra ngoài bảng; với JR, số 4 ở LOD xa lại là xương 14 chứ không phải xương hàm. Từ bản này, mọi chỉnh sửa trọng số làm trên một bảng chung rồi chiếu đúng vào bảng của từng phần và từng LOD; xương nào LOD xa không có thì gộp về xương cha (đầu). Đã kiểm tra tất cả mặt trong bản: không còn chỉ số nào ngoài bảng. Bỏ bước chuyển 674 đỉnh của RC30.30 (đoán sai), nên mặt R2027 giữ lại đủ biểu cảm.
- Ronaldo 2027: môi về màu môi nam tự nhiên (hết hồng tím như son); răng màu ngà, tối dần về phía trong cung răng; trong miệng tối; hàng răng dưới hiện ở giữa miệng khi há (hết mảnh xám xanh hai bên, lấp vết đen giữa răng); răng trên lộ vừa phải. Cổ dưới: da thật ghép từ chính texture mặt (cùng mật độ điểm ảnh), hết mảng phẳng như nhựa.
- Ronaldo JR: môi bớt đỏ (môi nam), răng màu ngà (hết trắng bệch và viền hồng ở mép răng), trong miệng tối (hết mảng đỏ dưới răng), sàn miệng theo hàm (không hở khi há to).
- Edit Player > Card Background: thêm ô "Copy full card from player ID". Nhập ID bất kỳ rồi bấm nút: ảnh thẻ lớn, miniface và nền thẻ của cầu thủ đó được chép sang thẻ đang sửa (lấy từ file game, không có thì tải từ efootballhub). Mở lại app để thấy.
- Logo Al Ittihad: hiện logo thật. Đội 17734 dùng huy hiệu của ô 351, một CLB gốc không hiển thị ở đâu. File huy hiệu mới (e_017734) game không nạp, nên trước đây hiện logo khác.

## RC30.32
- **Ronaldo JR — nguyên nhân "mắt, lông mày, môi, tóc như một lớp riêng":**
  - Normal map của JR (từ bộ chuyển GLB) phẳng hoàn toàn.
  - Map SRO gần như đen: độ nhám khoảng 0,1 làm da bóng như nhựa ướt, và kênh che sáng (AO) bằng 0.
  - Vì vậy game chiếu sáng mặt như một tấm phẳng bóng, nét vẽ trên texture trông như dán lên.
  - Bản này làm lại cả hai map theo chuẩn mặt legacy của game (giống Ronaldo 2017):
    - da: S khoảng 40, độ nhám khoảng 175, AO khoảng 215;
    - lông mày và chân tóc nhám hơn, môi hơi ẩm;
    - AO lấy từ các hốc trên texture (hốc mắt, cánh mũi, khe môi, dưới cằm);
    - trong miệng (răng, lợi, lưỡi) bị che tối như miệng thật;
    - normal map có chi tiết nhỏ: lỗ chân lông, sợi lông mày, viền môi, nếp da.
- **Ronaldo 2027 — cổ dưới:** màu cổ đã khớp với da má, nhưng cổ sáng đều như ống trụ còn mặt có bóng sẵn trong texture. Đã thêm bóng vào cổ:
  - bóng hàm đổ xuống mặt trước cổ;
  - hai bên và phía sau tối hơn;
  - tối dần xuống cổ áo.
  - Lưu ý: cổ là một phần texture của đầu, nên đổi màu da trong palette chỉ đổi thân, không đổi cổ (Ronaldo 2017 cũng vậy).
- **UCL My League — tên thật:** 8 đội (Liverpool, PSG, Man United, AC Milan, Inter, Roma, Napoli, Galatasaray) có tên thật trong trận qua bảng tên native. RC30.32b: sửa lỗi "native config differs from compiled v11" (bản RC30.32 đã đổi nhầm file cấu hình My League bị khoá hash; file đó vốn đã có tên thật).
- **Transfer:** danh sách đội của mỗi giải chỉ gồm đúng các CLB My League của giải đó; các đội của cup Event không còn lẫn vào.
- **Transfer > Edit team > Mass edit:**
  - Chọn cầu thủ: tất cả, bỏ chọn, chỉ thủ môn, chỉ cầu thủ ngoài sân, hoặc tích từng người.
  - Chọn chỉ số: theo nhóm (Tất cả, Tấn công, Chuyền, Phòng ngự, Thể lực, Thủ môn) hoặc từng chỉ số.
  - Chế độ: lên 99, +5, +10, hoặc đặt đúng một giá trị.
  - Phong độ A–E (hoặc Auto) cho các cầu thủ đã chọn; ghi đè phong độ của đội, áp dụng từ trận sau.
  - Phụ kiện (10 loại: Original / Off / On) và tay áo cho các cầu thủ đã chọn.
- **Kit Studio:** áo Kit Studio của chính CLB giờ luôn được ưu tiên trong trận My League. Trước đây, nếu CLB từng được chọn mượn áo đội khác trong Transfer, áo Kit Studio bị bỏ qua (trường hợp Chelsea).

## RC30.33
- **Ronaldo 2027 — vết cắt ngang cổ:**
  - Nguyên nhân: đường nối giữa mảnh lưới mặt và mảnh lưới cổ có hai hàng đỉnh nằm sát nhau nhưng mang trọng số xương khác nhau. Khi đầu ngửa hoặc cúi, đường nối tách ra thành khe hở, đã kiểm chứng bằng mô phỏng ngửa đầu.
  - Đã sửa:
    - các đỉnh cách nhau dưới 0,06 cm dùng chung một bộ trọng số;
    - trọng số cổ được làm mượt theo lưới, nên cổ cong đều chứ không gập thành đường kẻ;
    - bỏ hai chấm sẫm dưới hàm.
  - ID 106734785925546 dùng chung đúng đầu này (R9D2) với 89138556572074, nên hai thẻ giống hệt nhau.
- **Chiến thuật (lối chơi, chemistry) — trước đây không hoạt động:** Android từ chối mở `/proc/self/mem`, nên bảng chiến thuật của game chưa bao giờ được tìm thấy (`applied: 0`). Giờ đọc ghi bằng `process_vm_readv` / `process_vm_writev` trên chính tiến trình game. Cần kiểm tra trên máy: log chẩn đoán phải hiện `tactics_table` khác null và `applied` lớn hơn 0.
- **Knuckle / dipping — trước đây không hoạt động:** cùng nguyên nhân `/proc/self/mem`, nên quỹ đạo knuckle chưa từng được áp (`patched: []`). Đã chuyển sang cách đọc ghi mới (module `rc30_vm.py`).

## RC30.34
- Ronaldo JR: đã thử dựng lại trên đầu Ronaldo 2017, nhưng không giống JR bằng bản GLB, nên bỏ. Giữ bản GLB (như RC30.33).

## RC30.35 — Ronaldo JR dựng lại từ ảnh thật
- Khung đầu: face mod Ronaldo 2017. Giữ nguyên lưới, răng trên/dưới, lưỡi, nhãn cầu, xương, LOD và material, nên miệng, mắt và cổ chuyển động như R2017.
- Hình mặt: MediaPipe đo 468 điểm mặt trên 3 ảnh JR thật chính diện, rồi uốn lưới R2017 cho khớp. So với R2017, JR thật có hai mắt xa hơn khoảng 6%, miệng rộng hơn 14%, mũi rộng hơn 9%. Hình mặt được ép đối xứng trái phải.
- Da mặt chiếu từ ảnh thật: lông mày, mí và lông mi, ria mỏng, nốt ruồi trên má. Ánh sáng trong ảnh được làm đều. Phần răng lộ ra trong ảnh được lấp bằng màu môi.
- Tóc: da đầu vùng tóc nặn phồng thành khối tóc xoăn (cao khoảng 3,5 cm trên đỉnh, có mái, hai bên và gáy ngắn), phủ texture tóc xoăn đen. Lớp lọn tóc nằm sát mặt khối.
- Ảnh kiểm tra: `preview/jr_rc30_35.png`.

## RC30.36
- Ronaldo JR: trở lại đầu GLB như RC30.34; bản dựng lại vẫn đang làm.
- **Ronaldo 2027:**
  - Cổ dưới:
    - Da từ dưới hàm xuống cổ áo được vẽ lại liền một lớp theo vị trí 3D, không theo bố cục texture, nên không còn vết cắt hay bậc màu ở đường nối, và hết các vệt dọc do tam giác bị kéo dãn.
    - Màu lấy theo da hai bên hàm, có bóng hàm đổ xuống, tối dần về hai bên và gáy, kèm vân da 3D.
    - Đường nối giữa mảnh lưới mặt và mảnh lưới cổ được hàn lại: 103 cặp đỉnh dùng chung vị trí và pháp tuyến.
  - Răng:
    - Toàn bộ răng, lợi và lưỡi trước đây lệch sang trái 2,2 mm; giờ đã đặt đúng đường giữa mặt.
    - Hai hàng răng được vẽ lại thành từng chiếc theo kích thước thật (răng cửa, răng nanh, răng hàm), có khe giữa các răng, màu ngà, mép cắn hơi trong, tối dần vào trong.
    - Hàng răng dưới lộ vừa phải và ngả vào trong, không chĩa lên.
- **Sút dipping (bản KNUCKLE):** chỉ áp cho dipping, ở mọi khoảng cách và mọi lực sút. Bóng bay lên lâu hơn (giảm tốc lên 0,25), qua tầm xà rồi cắm rất gắt (giảm tốc xuống 40). Knuckle trả về giá trị gốc của game.

## RC30.37
- **R2027 (89138556572074 và 106734785925546, dùng chung đầu):**
  - Cổ dưới được uốn lại đúng theo cổ R2017 gốc của game. Mép sau và hai bên trước kết thúc cao hơn 4–6 đơn vị, mũi V phía trước chĩa sâu hơn 3,7 đơn vị; giờ khớp trong khoảng 1 đơn vị.
  - Trọng số xương lấy theo R2017 (cổ + hai xương đòn), nên cổ dưới đứng yên đúng như đầu gốc khi đầu quay, cúi, ngửa, nghiêng. Không còn lòi khung cổ hay hở.
  - Hàn đường nối dưới tai (trước hở tới 1,56 khi quay đầu 50°).
  - Bóng đổ trên cổ được tính lại, hết vệt sọc dọc; vân da mịn hơn, cùng màu với cổ trên.
  - Ảnh: `preview/r2027_neck_motion.png`.
- **Ronaldo JR:** miệng kín đáy, không hở.
- **Team Tactics > Goals & assists:** bấm tên cầu thủ để đặt khoảng % bàn thắng / kiến tạo của đội (ví dụ 30–40%). My League bốc giá trị trong khoảng này, mỗi 4 vòng một lần.
- **Card Background > Card type:** Epic / Big Time / Original, kèm ô nhập nhiều ID để sửa hàng loạt. Thẻ nhận khung nền của một thẻ Epic (Italy 2000) hoặc Big Time (Big Time Brazil '02) thật. Mở lại app để thấy.
- **Coaches (mục mới trên launcher):** sửa HLV của mọi đội ở mọi giải My League.
  - 6 mức thành thạo lối chơi, 2 booster, 2 link-up, tuổi.
  - Đổi HLV của CLB.
  - Sửa hàng loạt.
  - Ghi vào dữ liệu game khi game đã nạp.

## RC30.38
- **R2027 (89138556572074, 106734785925546):**
  - Hết vệt tối dọc giữa cổ (trước đây lấy nhầm màu râu dưới cằm). Cổ một tông da đều, có bóng mờ dần xuống cổ áo.
  - Normal map của cổ có vân da như mặt, nên chất liệu khớp và ở chỗ tối không còn phẳng lì, dị dạng.
  - Phần loe cổ dưới rộng hơn cổ R2017 2 đơn vị và sâu hơn 1,5 đơn vị, luôn nằm dưới cổ áo khi ngửa hoặc quay đầu; hết lỗ ở hai bên cổ áo.
- **Ronaldo JR:** gỡ mặt GLB; thẻ 105773233344938 dùng mặt mặc định của game.
- **Coaches > Link-up:** hiển thị dạng "Centre Piece → Key Man" (ví dụ Orchestrator → Prolific Winger, như Klopp). Sửa được lối chơi của Centre Piece và Key Man; thay đổi áp cho mọi HLV có link-up đó.
- **Sân vận động My League:**
  - Đội nào cũng có sân thật, không còn sân mặc định (gồm cả Saudi Pro League).
  - Old Trafford chỉ cho Manchester United.
  - Arsenal → Emirates, Barcelona → Camp Nou, Inter → Giuseppe Meazza, AC Milan → San Siro, Dortmund → Signal Iduna Park.
  - Các đội khác chia đều 5 sân còn lại.
- **Sút dipping (bản KNUCKLE):**
  - Thêm lượt quét dự phòng để tìm bảng xoáy trong bộ nhớ game (bản trước không tìm thấy nên chưa có tác dụng).
  - Áp cho mọi khoảng cách và mọi lực: bóng bay lên lâu (0,25) rồi cắm gắt (40).
  - Trạng thái ở mục chẩn đoán: `APPLIED` hoặc `APPLIED_TOPSPIN`.

## RC30.39
- **Sửa lỗi không vào được game ở RC30.38** (`KeyError: 'pc9508_mobile_and.pak'`). Do gỡ gói mặt Ronaldo JR mà danh sách gói vẫn còn tên gói đó, không phải do phần sửa HLV. Từ giờ gói nào bị bỏ thì được bỏ qua, không còn chặn đăng nhập.
- **Launcher không tự vào game khi đang sửa:** đếm ngược 10 giây chỉ chạy một lần lúc vừa mở app. Chạm, gõ, cuộn hay mở bất kỳ mục nào là hủy hẳn cho cả phiên.
- **Coaches > My club managers:** sửa HLV đội của bạn (HLV đang sở hữu).
  - Sửa được 6 mức thành thạo lối chơi, 2 booster, 2 link-up (dạng Centre Piece → Key Man), tuổi; có sửa hàng loạt.
  - Áp vào cả bản lưu chính lẫn My League. Mở lại app để áp dụng.
- **Sút dipping bật ở cả bản thường** (không cần bản KNUCKLE): mọi khoảng cách, mọi lực; bóng bay lên lâu rồi cắm gắt.
- **Kit Studio:** tự dựng lại gói áo nếu thiếu, và ghi trạng thái quảng bá gói áo vào chẩn đoán (`rc30_kits_status.advertise`) để dò lỗi áo không đổi.

## RC30.40
- **Sửa lỗi không vào được game ở RC30.39** (`BLOCKED_MOD_NOT_READY`, "V19 appearance runtime was not ready"). Bộ quét bóng dipping và bộ quét bảng HLV / chiến thuật quét toàn bộ bộ nhớ bằng Python ngay khi game vừa nạp, chiếm hết CPU của các luồng khởi động mod khác, khiến hook mặt chờ quá hạn. Cách sửa:
  - Hai bộ quét chỉ chạy 45 giây sau khi hook mặt và hook đội đã chạy xong.
  - Nhường CPU sau mỗi khối đọc.
  - Mỗi lượt chỉ quét một bảng.

## RC30.41
- **Kit Studio theo đúng cách áo Juventus:**
  - Khi lưu áo, launcher dựng một bản `dt870` riêng, trong đó áo của chính CLB (ví dụ Chelsea 102) trỏ tới texture áo mới.
  - Lúc đăng nhập, game tải bản `dt870` này thay cho bản gốc.
  - Trước đây CLB vẫn mặc áo cũ vì đường chuyển sang đội ảo không có tác dụng trong trận.
- **Dipping:**
  - Trong vùng dữ liệu bóng của engine (quanh 2 chỗ khớp chữ ký), cặp giá trị xoáy (10, 1) được thay bằng giá trị dipping mới. Bản trước chỉ ghi vào một bản sao không được dùng.
  - Chẩn đoán có thêm `near_signature_patched` và `probe` (dữ liệu quanh chỗ khớp) để dò tiếp nếu cần.
- **R2027:**
  - Phần loe cổ dưới rộng thêm (3,5) và sâu thêm (3) để hai bên không bị lộ khi cử động.
  - Pháp tuyến phần loe kéo về gần phương ngang nên không còn sáng hơn cổ trên.
  - Tông da cổ dưới tối dần xuống cổ áo, vân da rõ hơn.

## RC30.42
- **Sửa lỗi không vào được game ở RC30.41** (`Published live CPK differs from login metadata`):
  - Bộ phục vụ tệp giờ trả về đúng bản `dt870` của Kit Studio khi bản đó được quảng bá; mã băm ghim của gateway cũng được cập nhật theo.
  - Nếu gateway vẫn báo lệch, launcher tự tắt `dt870` của Kit Studio và đăng nhập lại bằng bản gốc, nên không bao giờ chặn vào game. Chẩn đoán ghi `rc30_kits_status.dt870 = DISABLED_AT_LOGIN` kèm lỗi.

## RC30.43
- **Sửa lỗi không vào được game ở RC30.41 / RC30.42:** gỡ hẳn đường áo qua `dt870` riêng của Kit Studio. Cơ chế kiểm tra `dt870` của gateway (module được bảo vệ) không chấp nhận bản `dt870` dựng lại. Đường đăng nhập giờ giống hệt RC30.40, bản đã vào game được.
- Vẫn giữ: dipping ghi vào vùng dữ liệu bóng của engine (kèm `probe` trong chẩn đoán); cổ R2027 loe rộng hơn, sâu hơn, tối hơn.

## RC30.44
- **Sửa lỗi không vào được game** (`V19 appearance runtime was not ready`, mod BLOCKED): bước chờ runtime V19 lúc khởi động tăng từ 15 lên 60 giây. Máy khởi động chậm sẽ không còn bị chặn đăng nhập; máy nhanh vẫn đi tiếp ngay.
- **Dipping chỉ có ở bản KNUCKLE.** Bản thường tắt hẳn, không chạy luồng quét nào.
- **Kit Studio tạm tắt để thử:** không quảng bá gói áo, không ghi bảng áo, không đổi áo trong trận. Launcher vẫn tạo được áo nhưng chưa vào game.

## RC30.45
- **Sân Saudi Pro League:** save My League tạo từ bản cũ (danh sách CLB khác bản hiện tại) không còn bị rơi về sân mặc định. Sân và thời tiết giờ theo đúng giải, như UCL.
- **Kit Studio → Export kits (zip):** làm áo trong Kit Studio, bấm Export kits để ra file `Download/RC30-Kits/RC30-KITS-<ngày giờ>.zip`. Chép thư mục `assets` trong zip đè lên RC30, cài như mọi lần rồi mở game. Cách đóng áo giống áo Juventus (pc9303 + dt870, cập nhật mã kiểm tra). Muốn bỏ áo đã cài thì cài lại RC30 sạch.
- **Quỹ đạo bóng (dipping/knuckle):** gỡ hẳn, không còn bản KNUCKLE.

## RC30.46
- **Hai bản:** `FULL8-RC30` (bản thường) và `FULL8-RC30-SINGLEFIX` (giống hệt, thêm sửa Single Player).
- **Sửa Single Player (chỉ bản SINGLEFIX):** tắt `dfUserPositionAdjustEnable` trong bảng AI đội, nên khi đội bạn phòng ngự, game không còn tự kéo cầu thủ bạn điều khiển về vị trí phòng ngự. Các thông số AI khác giữ nguyên. Module tự tìm bảng trong bộ nhớ khoảng 45 giây sau khi mod sẵn sàng. Trạng thái nằm ở mục `rc30_singlefix` trong log chẩn đoán (`APPLIED` = đã áp, `NOT_FOUND` = không tìm thấy bảng).
- **Kit Studio:** nút Save kit chỉ lưu áo để Export (không dựng gói áo cũ không dùng tới nữa).
- **Sửa cầu thủ → Appearance** sắp lại: Body → Kit & Card (kèm Boots) → Motion → Identity. Quick Abilities và Ability Editor chuyển về tab Abilities.
- **Màn Kit, Accessories & Card:** mọi phụ kiện hiện sẵn phần State và Color, không còn phải bấm từng mục để mở; mở mục này không đóng mục khác.

## RC30.47
- **Launcher nhanh hơn:** mọi lệnh của trình sửa chạy chung một luồng với việc tải ảnh thẻ, nên bấm vào tính năng phải chờ sau các lô ảnh (5–6 giây). Giờ ảnh tải theo lô nhỏ (6 thẻ), mỗi lần một lô, và ảnh đã có được nhớ sẵn nên trả về ngay.
- **Sửa cầu thủ → Appearance làm lại:** bốn nhóm Body / Kit & Card / Motion / Identity, mỗi ô có biểu tượng và mở thẳng đúng trình sửa (Shirt/Sleeves/Socks, Accessories, Card Background, Celebrations, Copy Body & Motion, Name/Shirt name/Age), không còn qua menu native lẫn lộn.
- **Single Player (bản SINGLEFIX):** ngoài tắt `dfUserPositionAdjustEnable`, thời gian chờ trước khi kéo cầu thủ về (`dfUserPositionAdjustTime`) đặt 100000 khung hình (game: 30). Log chẩn đoán giờ có mục `rc30_singlefix` (state, writes, values).

## RC30.48
- **Appearance:** sửa lỗi giao diện RC30.47 (CSS không nạp nên biểu tượng to và mất khung). Giờ là các ô gọn có biểu tượng nhỏ, chia bốn nhóm.
- **Catalogue tìm nhanh:** trước đây mỗi lần gõ, launcher dịch lại tên và loại thẻ của hàng chục nghìn thẻ rồi mới so. Giờ chuỗi tìm kiếm của mỗi thẻ chỉ dựng một lần (lúc mở Catalogue), các lần gõ sau chỉ còn so chuỗi.

## RC30.49
- **Sân Saudi Pro League (giải 125, gốc là Eredivisie):** trong `Team.bin`, sân nhà của 18 CLB SPL đều là 100 (sân "eFootball" mặc định), và game lấy sân nhà từ đây cho giải này. Giờ mỗi CLB có sân thật cố định (Giuseppe Meazza, San Siro, Signal Iduna Park, Emirates, Camp Nou; không dùng Old Trafford), giống cách chia của bộ chọn sân. `dt870` và `kits_bundle.json` được pin lại theo bản mới.

## RC30.50
- Sửa lỗi RC30.49 "Legendary资源准备失败: source_version_mismatch dt870" khi mở trình sửa cầu thủ: bản sao `custom-resources/legends-v10/dt870` phải giống hệt `livedata/dt870` (như ở RC26 và mọi bản trước). Giờ cả ba bản `dt870` là cùng một file (đã có sân thật cho SPL).

## RC30.51
- **Single Player (bản SINGLEFIX):** RC30.50 đã ghi được bảng AI đội (`rc30_singlefix: APPLIED`), nhưng cầu thủ vẫn bị kéo về khi đội bạn cầm bóng, kể cả khi đang đẩy cần. Thư viện Single Player (`libsingle_player_live.so`, mã nguồn `rc30/src/single_live.c`) giờ kiểm tra sau mỗi khung hình: nếu engine bật lại cờ AI cho tay cầm hoặc đổi cầu thủ đang điều khiển, nó trả quyền lại cho cầu thủ bạn chọn.
- Bản thường chỉ đếm, không can thiệp. Log chẩn đoán (mục single_player → last_game.runtime) có thêm `defence_cursor_drift`, `ai_flag_frames`, `ai_flag_cleared`, `cursor_fixes`, `fix_on`.

## RC30.52
- **Single Player (bản SINGLEFIX):** log RC30.51 cho thấy khi đội bạn cầm bóng, engine đổi người điều khiển hơn 16 nghìn lần mỗi trận, qua chính hàm đã hook. Hook tự tắt vì hàm "phía/chủ tay cầm" báo lệch. Bản này giữ ép quyền điều khiển cả khi lệch (đếm ở `side_owner_mismatch`).
- **Nút 1P:** cùng kích thước nút AI của game, nằm sát bên trái nút AI, chữ đậm, bo góc như nút AI. **Bảng chọn cầu thủ** mới: nền sáng, lưới 4 cột chỉ có tên 11 cầu thủ trên sân, bấm một lần là chọn, chạm ra ngoài để đóng.
- **Sương mù tự làm:** 50% trận My League có sương mù (độ dày 0.55–0.85), là lớp sương mỏng dần từ khán đài xuống mặt sân, không nhận chạm, chỉ hiện trong trận.
- **Transfer → cầu thủ → Goals per season (My League):** nhập số bàn ít nhất / nhiều nhất trong một mùa (ví dụ 25 và 30). Mỗi mùa My League chọn một mục tiêu trong khoảng đó, mỗi trận phần bàn của cầu thủ theo tiến độ (chậm thì ghi nhiều hơn, đủ thì thôi). Áp cho các trận máy đấu máy. Trận bạn tự đá vẫn do bạn quyết định.

## RC30.53
- **Sương mù:** gỡ hẳn theo yêu cầu.
- **Nút Single Player:** hình tròn trong suốt, viền trắng, ký hiệu ◉ thay chữ "1P" (xanh khi bật, cam khi đang chờ), cùng chiều cao và cùng tâm dọc với nút AI, nằm sát bên trái.
- **AI phòng ngự (cả hai bản):** tăng `pressRate` của bảng AI đội từ 0.5 lên 0.8 và thời gian bám người (`matchUpContinueRate`) từ 30 lên 45, nên cầu thủ do AI điều khiển áp sát và tranh bóng nhiều hơn. Áp cho cả hai đội.
- **Ivan Toney / Julián Quiñones:** nhịp ghi bàn ở Saudi Pro League theo mùa 2026/27 thật (~1.2 bàn/trận, mục tiêu 38–42 và 36–40 bàn / 34 vòng); giới hạn phần bàn của đội cho hai người này nâng từ 48% lên 66%.
- **Saudi Pro League không có mùa đông.**

## RC30.54
- **Chỉnh lối chơi (mới, tiếng Việt):** 42 mục chia theo tab Phòng ngự · Tấn công · Tần suất AI · Sút · Chuyền · Tạt bóng · Khống chế & rê. Mỗi mục là hệ số nhân lên giá trị gốc của game (×1.00 = đúng như game gốc), có nút "Mặc định" từng mục và "Tất cả về mặc định". Mỗi mục hiện **giá trị gốc thật của game** (đọc trong trận gần nhất) và giá trị đang áp.
  - Chỉ 2 mục có mặc định khác ×1: Áp sát người cầm bóng ×1.6 (game 0.5 → 0.8) và Bám người ×1.5 (game 30 → 45) — đây là mức AI áp sát của RC30.53.
- **Link-up:** bỏ tên HLV trong danh sách, hiển thị "Link N: Centre Piece → Key Man", nhãn tiếng Việt.
- **Saudi Pro League:** 14 CLB dựng trên đội Eredivisie dùng **ID thẻ thật** của cầu thủ ở chỗ nào game có thẻ (118 cầu thủ; Al Qadsiah và Al Taawoun gần như đủ đội). Áp một lần như một chỉnh sửa Transfer, không đè đội bạn đã tự sửa.
- **Kiến tạo Saudi:** tỷ lệ bàn có kiến tạo 72% → 82%, và người kiến tạo chính được ưu tiên hơn.
- **Ivan Toney / Julián Quiñones:** 29–37 bàn/mùa tùy phong độ mùa đó.

## RC30.55
- **Link-up – vị trí:** thêm ô "Vị trí Centre Piece → Key Man": chọn 1 trong 32 mẫu vị trí của game (vd Mẫu 8: CMF → CF, đối chiếu đúng với Breakthrough Pass B của Wenger; ✓ = đã đối chiếu game thật), ghép với lối chơi tùy ý, cho cả link-up 1 và 2.
- **Booster HLV:** thêm "Mức cộng của booster" (thử nghiệm, áp cho mọi HLV): 1 = như game (+1, vài booster +2), tối đa +31 (ô dữ liệu 5 bit). Chỉ số cầu thủ vẫn tối đa 99.
- **Chỉnh lối chơi:** 10 mục Phòng ngự/Tấn công hiện giá trị gốc thật của game ngay (đọc từ constant_team của game), không cần đá 1 trận trước.
- **Single Player (bản SINGLEFIX):** chặn hàm tự chọn cầu thủ gần bóng của engine (libUE4 0x7344944) khi bạn đang khóa 1 cầu thủ — đây là chỗ ghi thẳng con trỏ chọn người mà các bản trước không chặn được. Chẩn đoán mới: auto_select_hooked / auto_select_calls / auto_select_blocked.
- **Launcher:** ảnh thẻ tải thẳng song song ngay khi thẻ hiện ra (không xếp hàng qua cầu nối Python); ảnh bạn tự nhập vẫn được ưu tiên.

## RC30.56 - chỉ còn 2 bản: SINGLEFIX và SINGLEFIX-TRAJECTORY
- Bỏ bản thường. **FULL8-RC30-SINGLEFIX** = bản chính (Single Player fix bật sẵn). **FULL8-RC30-SINGLEFIX-TRAJECTORY** = bản chính + quỹ đạo dipping mới. Cách áp như cũ: chép đè `assets/` + `classes5.dex`, ký, cập nhật đè.
- Single Player: khi đội bạn cầm bóng, chỉ gạt cần di chuyển là cầu thủ chạy (không cần giữ Dash/Pressure). Nguyên nhân cũ: mỗi lần mod giữ con trỏ cầu thủ thì bộ đếm chuyển người của game bị reset về 0, game coi như vừa đổi người nên bỏ qua lệnh di chuyển. Giờ con trỏ được giữ nguyên mà bộ đếm không bị reset.
- Toney / Quiñones ghi bàn, kiến tạo lại bình thường; chỉnh bàn thắng / kiến tạo ở launcher áp dụng cho cầu thủ My League (kể cả cầu thủ chuyển đội bằng Transfer). Sửa lỗi mức "ngôi sao CLB" bị lưu sai.
- "Chỉnh lối chơi" thêm tab **Tất cả thông số**: 10 bảng của game (đội/AI, hành động AI, sút, chuyền sệt, chuyền bổng, chọc khe, tạt, nhận bóng, khống chế, đánh giá), mỗi dòng hiện giá trị gốc đọc từ game, thông số thủ môn tô xanh, sửa từng số, có nút về gốc.
- Quỹ đạo (chỉ bản TRAJECTORY): sửa thẳng trong dữ liệu game, không vá bộ nhớ nữa.
  - Bảng `ball.o` trong `constant_match.bin` đã giải mã chính xác từng trường (kiểm tra khớp giá trị gốc: knuckle 105/45/1, magnus 0.035, top spin 0.175/10/1).
  - Dipping (top spin), mọi khoảng cách, mọi lực: `topSpinRiseDecRate` 1 → 0.25 (bóng bay lên lâu hơn, đỉnh cao hơn xà), `topSpinDownDecRate` 10 → 40 (cắm xuống gắt). Knuckle, độ cong và mọi thứ khác giữ nguyên của game.
  - **Không thay `dt270` trong APK** (lần trước gây màn hình đen). File đã vá được thêm vào `livedata/dt870` của mod; game tải dt870 về thư mục Download và file trong đó được ưu tiên hơn file cùng đường dẫn trong APK (dt870 vốn đã ghi đè dữ liệu của dt200 theo cách này).
  - Kiểm tra trong Diagnostics: mục `rc30_ball` → `state` = `FILE_VALUES_LIVE` là game đang dùng quỹ đạo mới; `GAME_VALUES_ONLY` là game vẫn dùng giá trị gốc. Phần này chỉ đọc, không ghi gì vào bộ nhớ game.

## RC30.57 - link-up chuẩn dữ liệu game + icon Single Player mới
- **Link-up (Coaches):** vị trí Center Piece / Key Man giờ đọc thẳng từ dữ liệu CoachLink của game, không còn mẫu suy đoán hay tên lấy từ efhub.
  - Cách giải mã: trong `libUE4.so` có 2 hàm dựng danh sách vị trí của link-up, mỗi hàm kiểm tra 13 cờ vị trí GK…CF (mỗi vị trí 1 bit riêng). Trong mỗi dòng CoachLink (8 byte), 26 cờ này nằm thấp hơn đúng 1 bit so với các hàm đó.
  - Kiểm tra: cả 32 link-up đều ra vị trí khớp lối chơi; 5 link-up đã đối chiếu với màn hình game thật đều đúng (#3 LWF → RB, #4 AMF → LMF/RMF, #5 và #16 LMF/RMF → CF, #8 CMF → CF).
  - Thẻ link-up theo kiểu efhub, tiếng Anh: "Link-Up N", lối chơi và ô vị trí của từng vai, kèm danh sách HLV khác dùng chung link-up đó.
  - Edit: đổi lối chơi và bật/tắt từng vị trí (13 vị trí) cho Center Piece và Key Man. Vị trí gốc của game được gạch chân. "Default" trả về đúng dữ liệu gốc. Các bit khác của dòng giữ nguyên.
  - Thay đổi áp cho mọi HLV có link-up đó. Bản lưu kiểu "mẫu vị trí" của RC30.55 vẫn đọc được.
- **Icon Single Player:** bỏ viền trắng và ký tự ◉. Giờ là một vòng tròn trong suốt với chấm ở giữa; trạng thái chỉ thể hiện bằng màu chấm: xanh lá = bật, cam = đang chờ, trắng = tắt. Vị trí, kích thước và thao tác (chạm để bật/tắt, giữ để chọn cầu thủ) không đổi.

## RC30.58
- Icon Single Player: nền vòng tròn trong suốt hoàn toàn (không còn thấy), chỉ còn chấm màu: xanh lá = bật, cam = đang chờ, trắng = tắt. Vùng chạm giữ nguyên kích thước.

## RC30.59
- Single Player không còn tự bật: mỗi lần mở game là tắt, cầu thủ đã chọn vẫn được nhớ. Chỉ bật khi bạn chạm nút trong trận.
- Icon Single Player: bánh răng nhỏ 14dp (chấm cũ 11dp), màu cho biết trạng thái: xanh lá = bật, cam = đang chờ, xám trắng = tắt.
- Chỉnh lối chơi → "Tất cả thông số": mỗi thông số có 1 dòng giải thích tiếng Việt, giá trị gốc, kiểu dữ liệu và khoảng chỉnh.
  File game không lưu giới hạn cho từng thông số, nên khoảng chỉnh là khoảng an toàn: 0 → 3 lần giá trị gốc; thông số bật/tắt chỉ 0 hoặc 1.
  Nhập ngoài khoảng sẽ bị kéo về trong khoảng. Có thể tìm theo nghĩa (vd: "thủ môn", "pressing").
- Edit player / Catalogue: vẫn tải ảnh thẻ lớn ngay (song song), nhưng không còn tự đổi sang ảnh nhỏ bỏ nền nữa. Launcher chỉ hỏi game xem thẻ có ảnh riêng bạn tự nhập hay không (rất nhanh, không đọc ảnh game, không xóa nền). Chỉ khi ảnh mạng lỗi mới lấy ảnh trong máy.

## RC30.60
- Bỏ bản quỹ đạo. Còn 2 bản:
  - **FULL8-RC30** (bản thường): giao diện mới (icon bánh răng, Single Player không tự bật…), nhưng lối chơi Single Player giữ như cũ (không có bản sửa kéo cầu thủ về vị trí).
  - **FULL8-RC30-SINGLEFIX**: như bản thường + bản sửa Single Player (cầu thủ bạn điều khiển không bị kéo về vị trí khi phòng ngự).
- Saudi Pro League: Ivan Toney ghi bàn lại. Lỗi do RC30.54: chỉ nhận đúng 1 ID của Toney, trong khi đội Al Ahli trong game dùng ID khác của anh ấy nên tỉ lệ ghi bàn bị hạ gần 0. Giờ Toney/Quiñones được nhận theo tên và theo ID gốc, thẻ nào của họ cũng được tính.

## RC30.61 - giải mã thêm bảng gameplay
Chỉnh lối chơi → "Tất cả thông số" giờ có 19 bảng (trước 10). Bảng nào cũng hiện giá trị gốc đọc từ file game, nên không cần đá 1 trận trước mới thấy.
- **Vật lý bóng** (186): độ nảy, ma sát lăn, xoáy, Magnus (bóng cong), lực cản không khí, bóng không xoáy (knuckle), tốc độ bóng chung. Nhiều mục có 6 mức theo điều kiện mặt sân.
- **Di chuyển cầu thủ** (220): gia tốc, phanh, tốc độ xoay người, gia tốc khi đổi hướng 60/120/180° cho 14 kiểu di chuyển + trọng số chọn hoạt ảnh.
- **Động tác kỹ thuật** (3): bật bảng động tác, tần suất, vùng kích hoạt.
- **Đá phạt / phạt góc / phát bóng** (6 + 118): khoảng cách gần/trung/xa, lực, xoáy lên/ngược/ngang theo từng loại.
- Tab đơn giản thêm nhóm: Di chuyển cầu thủ (gia tốc / phanh / xoay), Bóng (nảy / cong / cản gió / lăn), lực và xoáy cho từng loại đá phạt, phạt góc và phát bóng, và Rê bóng (thử nghiệm: bảng 1440 động tác xoay người).
- Nhóm "Rê bóng (thử nghiệm)" sửa dữ liệu hoạt ảnh, nên chỉnh nhẹ (0.9–1.1) rồi thử.
- Phần chưa sửa được bằng dữ liệu: logic ra quyết định của AI (chọn chuyền hay sút), độ khó, thể lực, trọng tài/phạm lỗi. Các phần này nằm trong code của engine, không nằm trong bảng thông số.

## RC30.62 - bớt lag
- **Chỉnh lối chơi** trước đây quét toàn bộ bộ nhớ game để tìm 19 bảng, lặp lại mỗi 45 giây tới 30 lần, kể cả khi bạn không chỉnh gì. Mỗi lượt quét tốn vài giây CPU, nên trong trận thỉnh thoảng bị khựng.
  - Giờ chỉ quét những bảng thật sự cần áp. Mặc định chỉ còn 1 bảng (phòng ngự của đội).
  - Mỗi lượt quét chỉ đi qua bộ nhớ 1 lần, thay vì 19 lần.
  - Khi tìm thấy bảng thì ngừng quét. Sau khi một trận kết thúc, trận sau chỉ quét lại 1 lần.
- **Single Player fix** dùng chung kết quả quét đó, không tự quét riêng nữa.
- Panel đơn giản luôn hiện giá trị gốc lấy từ file game, không cần đá 1 trận trước.

## RC30.63 - game nhẹ hơn khoảng 5,5GB
13,92GB của app 73efootball gồm:

| Phần | Trước | Sau RC30.63 |
|---|---|---|
| File APK đã cài | 3,74GB | ~2,9GB |
| Bản chép của gateway (livedata, legends, ...) | 1,93GB | ~1,03GB |
| Livedata game tự tải về (`Download`) | 1,43GB | ~0,53GB |
| Thư viện resource (bản tạm khi cài lần đầu) | 3,0GB | 0 |
| Resource đang dùng (áo, mặt, thẻ, sân) | 3,0GB | 3,0GB |
| Python, cache | ~0,8GB | ~0,8GB |
| **Tổng** | **13,9GB** | **~7,9GB** (RC30.64) |

- **Mặt tự làm:** chỉ giữ Ronaldo 2017, Ronaldo 2027, Wukong và Yan Diomande. Mỗi bản bớt 903MB (414 file). Trên máy có 3 bản (APK, bản chép gateway, bản game tải), nên tổng bớt khoảng 2,7GB.
  - Ronaldo 2017 vẫn còn (thẻ Honda và thẻ R2017), cùng Ronaldo 2027 với đủ 6 màu da.
  - Bỏ các mặt cũ không thẻ nào dùng nữa: R9B, R9C, RG27, RG28, RV08, RV8B–F. Riêng phần này là khoảng 570MB.
  - Bỏ các mặt tự làm Ronaldo 2007, Ronaldo Juve 2020, Ronaldo 05/06/20/21 (GLB), Hulk, Naruto, Orc, Messi Joker, ... Mặt gốc của game không bị xóa: các thẻ đó (vd. thẻ Ronaldo) quay về mặt Ronaldo có sẵn trong game.
  - **RC30.64:** giữ lại Spider-Man (gói pc9305 và pc9317).
  - Một số mặt khác nằm chung gói với 4 mặt được giữ (gói pc9298, pc9310, pc9314, pc9315), nên vẫn còn. Tách các gói này ra rất dễ hỏng mặt nên tôi không động vào.
- **Tự dọn trên máy:** khoảng 40 giây sau khi mở app, `rc30_slim` chạy nền.
  - Xóa bản chép cũ của các mặt đã bỏ trong thư mục gateway.
  - Xóa bản game đã tải của các mặt đó, nhưng chỉ sau khi game đã đăng nhập với danh sách mới. Nên dung lượng giảm hẳn từ lần mở game thứ 2.
  - Xóa thư viện resource (~3GB). Đây chỉ là bản tạm từ lần cài đầu; game đọc bản đang dùng, không đọc thư viện. Nếu sau này cần cài lại resource, app tự chép lại từ bản đang dùng.
  - **RC30.64:** livedata có 2 bản giống hệt nhau (bản gateway và bản game tải về). Khi 2 bản trùng từng byte (so sha256), bản gateway được thay bằng liên kết tới bản của game. Tiết kiệm thêm khoảng 0,5GB. Các file mà công cụ trong app ghi lại (dt870, áo, ảnh, face GLB) không bị đụng tới.
  - Không chạy khi đang cài resource. Không đụng file nào game đang dùng.
  - Kết quả ghi trong `embedded-gateway/work/rc30_slim.json`.
- Vẫn giữ bản bớt lag của RC30.62.
- **Cho mượt hơn:** trong game vào **Cài đặt đồ họa** và chọn **60 FPS**. 90/120 FPS làm máy nóng và tụt khung hình khi máy đã nóng.
- App resource V9 là app riêng, không tính vào 13,92GB. Có thể gỡ sau khi đã vào game thành công 1 lần.

## RC30.65
- Dọn thêm file thừa của các bản RC cũ: các gói không còn trong bản hiện tại, cả bản chép gateway lẫn bản game đã tải. Chỉ xóa file mà game không còn liệt kê và gateway không còn phục vụ.
- Ghi bảng dung lượng từng thư mục của app vào `embedded-gateway/work/rc30_slim.json` (mục `usage_mb`), để biết chính xác trên máy bạn phần nào đang nặng.

## RC30.66
- Lần đầu mở app, các thẻ trong đội Al Nassr bạn liệt kê (cùng Ronaldo 2017/2027, Wukong, Spider-Man) tự đổi nền sang Epic (nền Italy 2000), chỉ làm 1 lần.
- RC30.67: lần đầu mở app, các thẻ đó (trừ Ronaldo 2017 R2017 và Ronaldo 2027 bản 2) được thêm sẵn vào My Team (kho thẻ), giống bấm Add trong Player Catalogue. Nền Epic là nền Maldini (Italy 2000).

## RC30.61 + thẻ sẵn (theo yêu cầu)
- Bản này là RC30.61 nguyên gốc (đủ mặt như cũ, không có phần dọn dung lượng RC30.63–65), chỉ thêm: lần đầu mở app tự thêm các thẻ đã chọn vào My Team và đổi nền sang Epic Maldini.

## RC30.68 (bản nhẹ)
- Sửa lỗi không đăng nhập được (CMD_LOGIN lỗi, "Live resource path is a link"): bỏ bước gộp file bằng liên kết của RC30.64–67; lúc mở app, các file đã bị đổi thành liên kết được tự chép lại thành file thật trước khi đăng nhập.

## RC30.69 (chỉ còn bản SINGLEFIX)
- 2 bản: SINGLEFIX-LITE (đã giảm dung lượng) và SINGLEFIX-FULL (RC30.61 đủ mặt).
- Thêm thẻ Ronaldo 2027 106734785925546 vào My Team, nền Epic Maldini.
- Thẻ base (Simakan, Angelo, Safonov) bị nền đen và thẻ mất viền (Ramos, Navas, Koman) được trả về nền gốc của chính thẻ đó.

## RC30.70 (chỉ bản SINGLEFIX-LITE)
- FPS 90/120 trở lại: module fps120 được khởi động lại đúng cách và chờ engine tối đa 12 giờ; nếu lần đầu hết giờ thì tự chạy lại.
- Ô "Đội bóng" ở trang chủ gộp Team Tactic, HLV và Transfer, có 4 tab:
  - Chiến thuật: lối chơi, độ gắn kết, phong độ, sức mạnh.
  - HLV: đổi HLV của đội và sửa chỉ số HLV.
  - Cầu thủ: playstyle chính/phụ (thủ môn: kiểu thủ môn) và phong độ cho từng người hoặc hàng loạt.
  - Bàn thắng: tỉ lệ ghi bàn/kiến tạo.
- Transfer gốc (đội hình, chuyển nhượng, áo) giữ nguyên, mở bằng nút trong "Đội bóng".
- Playstyle cầu thủ lưu trong Transfer (vị trí 61/62 của bảng chỉ số) nên áp được cho cả đội My League.
- Chỉnh lối chơi:
  - Mô tả mỗi mục theo dạng "Tăng → … · Giảm → …".
  - Ma sát lăn sửa lỗi cũ: trước đây nhân thẳng hệ số ~0.99, có thể vượt 1 và làm bóng tự tăng tốc. Nay nhân phần mất tốc và luôn giữ < 1. Tăng = bóng dừng sớm.
  - Độ nảy tối đa ×1.35.
  - Thêm Dipping (topSpin*DecRate), Knuckle (nonSpinRate, tốc độ bắt đầu lắc nonSpinMin), bóng xoáy ngược nổi, tần suất động tác kỹ thuật khi rê (Feint.rate) và đẩy bóng khi bứt tốc.
  - Bỏ 2 mục TurnData thử nghiệm (không rõ tác dụng).
  - "Tất cả thông số" dùng thanh trượt (bật/tắt dùng nút), phân trang 40 mục, ẩn trường debug.
  - Vật lý bóng nằm trong bảng ball của constant_match.bin (dt270_mobile_all.cpk). libUE4.so chép bảng này vào đối tượng bóng khi vào trận, và launcher ghi trực tiếp vào bộ nhớ đó.
- Sao lưu toàn bộ:
  - Saves → Export giờ tạo file .efsave chứa cả save gốc lẫn mọi chỉnh sửa launcher: chiến thuật, lối chơi, Transfer/My League, ảnh, kit, mặt GLB, thẻ và CSDL My League.
  - Sau khi cài lại game: Saves → Import file đó là khôi phục hết. File .efsave cũ vẫn nhập được như trước.
- GLB face:
  - Tìm cầu thủ theo tên, gồm cả cầu thủ My League.
  - Hiển thị số ô còn trống: tối đa 5 cầu thủ, vì 3 ô dành cho mặt có sẵn.

## RC30.71 – soát lại toàn bộ "Chỉnh lối chơi"
- Nguồn dữ liệu đã kiểm trong libUE4.so. Game chỉ nạp các bảng lối chơi từ 3 file trong dt270:
  - `constant_team.bin`: basePosition, tức chiến thuật AI và vị trí, kể cả thủ môn.
  - `constant_player.bin`: sút, chuyền sệt/bổng, chọc khe, tạt, nhận bóng, khống chế, di chuyển, feint/xoay người.
  - `constant_match.bin`: bóng, chấm điểm, đá phạt và phạt góc.
  - Launcher đã có đủ các bảng này. Không có bảng riêng cho độ chính xác sút hay phản xạ thủ môn; những thứ đó do chỉ số cầu thủ quyết định.
- Bỏ nhóm "Tần suất AI". Bảng này thực chất là `userPlayTendencyTest.json`: trọng số game dùng để thống kê thói quen của người chơi cho phần phân tích MyClub, không phải tần suất hành động của AI. Chỉnh nó gần như không đổi gì trong trận. Bảng vẫn xem được trong "Tất cả thông số", đã ghi đúng nghĩa.
- Sửa các nhóm trước đây nhân nhầm trường:
  - Tốc độ tạt: trước nhân phần cộng thêm, có giá trị âm và giá trị 0. Nay dùng tốc độ tối đa của quả tạt (`centeringMaxSpeedHigh/Low`).
  - Độ bổng chuyền dài: trước nhân cả khoảng cách áp dụng. Nay chỉ nhân độ cao.
  - Vẩy qua thủ môn: chỉ nhân độ cao.
  - Sút lốp: chỉ góc và tốc độ.
  - Độ bốc cú sút: bỏ hệ số nội suy.
  - Chọc khe: thêm tốc độ khi chuyền chỉnh tay.
- Thêm mục:
  - Độ dài đội hình (khoảng cách hàng thủ ↔ hàng công).
  - Bọc lót khoảng trống.
  - Thủ môn đứng cao (quét).
  - Giữ tốc khi đổi hướng (gia tốc khi ngoặt 60°/120°/180°, ảnh hưởng rê bóng).
  - Điểm rơi chọc khe.
- Các trường số nguyên dương (mức hàng thủ, co cụm, mức tấn công) không còn bị nhân xuống 0.
- "Áp sát" và "Bám người" ghi rõ: mặc định của bản mod là ×1.6 và ×1.5 (game gốc ×1.0).
- Bảng TurnData (thống kê hoạt ảnh xoay người) và animeAging* (bảng thử nghiệm của nhà phát triển) không đưa vào vì không phải thông số lối chơi.
- **Dipping / knuckle (đã kiểm lại offset):**
  - Thứ tự đúng trong `ball.o` là stopSpeed 0.175, topSpinChangeSpeed 10, topSpinDownDecRate 1, topSpinRiseDecRate 1.
  - Bản "quỹ đạo dipping" cũ (`rc30_ball`, đã tắt từ lâu) ghi lệch 1 ô, nên trước đây dipping không ra đúng ý.
  - Nay tách 7 thanh riêng:
    - Dipping: bốc lên cao, cắm xuống gắt.
    - Knuckle: độ lắc, bốc lên cao, cắm xuống gắt, tốc độ bắt đầu lắc, tốc độ ngừng lắc.
  - Thanh "cắm xuống gắt": kéo lên là cắm gắt hơn (launcher tự nghịch đảo hệ số).
- **Skill:**
  - Thêm "Skill Chuyền bổng thấp (Low Lofted Pass)": độ cao bóng của cầu thủ có skill này.
  - Ép mọi quả tạt bay thấp / cho phép skill tạt thấp: bật tắt trong "Tất cả thông số" → Tạt bóng.
  - Sút lốp (Chip Shot Control) và vẩy qua thủ môn là 2 mục riêng.
  - Sửa chú thích: "loop" là sút lốp, không phải sút vòng cung.
  - Các skill rê (Double Touch, Marseille, Sole Control…) là hoạt ảnh và chỉ số cầu thủ, không có thông số trong file. Chỉnh được gần nhất: tần suất động tác kỹ thuật, giữ tốc khi đổi hướng, khoảng nghỉ giữa các lần chạm, đẩy bóng khi bứt tốc.

## RC30.72a – sửa lỗi không vào được game
- Nguyên nhân: playstyle cầu thủ (ô 61/62, thêm ở RC30.70) bị thư viện native của My League từ chối. Lần cài móc đầu tiên vì vậy dừng giữa chừng, và lần thử lại báo "V19 appearance hook ownership changed", làm đăng nhập bị chặn.
- Cách sửa:
  - Playstyle giờ chỉ áp qua dữ liệu cầu thủ mà gateway gửi cho game, không đi qua bộ chỉnh native nữa.
  - Lần thử cài lại nhận ra móc do chính mod đã cài, không báo nhầm là móc lạ.
- Playstyle bạn đã chỉnh trước đó vẫn được giữ.

## RC30.72 – Teams hub, chỉnh lối chơi mới, giải đấu mới (chỉ bản SINGLEFIX-LITE)
**Giao diện launcher (toàn bộ tiếng Anh, chỉ phần giải thích thông số là tiếng Việt)**
- Teams: thêm tab Lineup (sơ đồ, đổi chỗ, thêm cầu thủ, đội trưởng, áo đấu, GLB); hồ sơ cầu thủ đầy đủ; bấm từng chỉ số rồi Apply để max các chỉ số đã chọn.
- Gameplay tuning làm lại: chia mục, tab nhỏ, tên rõ ràng, ô nhập số.
- Players: thêm nút **↻ Refresh** ở danh sách; nút Refresh trong hồ sơ cầu thủ không còn hỏi "Discard", đọc lại save ngay nên hiện đúng chỉnh sửa vừa làm ở bất kỳ đâu (Teams, sửa hàng loạt, ảnh thẻ, GLB).
- Sửa lỗi launcher trắng màn hình sau khi bấm Match Settings / Single Player / Kit Studio / GLB Face / UCL Event / World Cup Event rồi quay lại.

**Giải đấu (cần tạo save My League mới để danh sách đội mới có hiệu lực)**
- UCL (ô 122) mở rộng lên 30 CLB: thêm Como 1907, Brighton, Aston Villa, Benfica, Sporting CP, Real Betis, Bayer Leverkusen, FC Porto, Lyon, Marseille, Lille, Villarreal. Giữ ô 122 chứ không chuyển sang ô MLS vì đổi ô sẽ làm hỏng save cũ và các bảng native gắn với ô này; kết quả vẫn đúng yêu cầu. Bộ nhớ đệm đội của thư viện game được nới rộng (đã thử giả lập: không còn ghi đè giải bên cạnh).
- Ajax không thêm được: game không có dữ liệu đội Ajax (ID 116 là Al Ettifaq).
- Y17 Champions League: 16 CLB, 3 lượt (45 trận/đội), lịch bốc ngẫu nhiên mỗi mùa. Thêm Arsenal 2014–18 (Özil số 11 – thẻ 106737990510858), Inter 2012–18, AC Milan 2012–19, Borussia Dortmund 2013–20; mỗi cầu thủ chỉ ở một đội.
- Y08 Champions League ngừng dùng (4 suất đội của nó dành cho 4 CLB trên).
- AFC Nation League: đã có đủ Nhật, Hàn, Trung Quốc, Iran, Iraq, Ả Rập Xê Út, Uzbekistan, Qatar, Úc, Triều Tiên; giữ thang sức mạnh đã cân chỉnh (Nhật mạnh nhất). Việt Nam đá sân Signal Iduna (Dortmund).
- Sân nhà cố định cho các CLB mới. CLB mới dùng logo/áo chung nếu game không có sẵn.
- Kim tự tháp sức mạnh: kéo đội AFC lên Tier 1 ngang Nhật không còn gây lỗi mô phỏng.
- Đã mô phỏng 1–2 mùa cho UCL 30 đội, Y17 16 đội, AFC: lịch đủ trận, bảng xếp hạng và vua phá lưới hợp lý.

## RC30.73 – sửa face Ronaldo, booster gọn, khoảng bàn thắng, lối chơi tấn công/phòng ngự (chỉ bản SINGLEFIX-LITE)
**Face**
- Ronaldo 2017 (106781745353130), Ronaldo 2027 (106734785925546, 89138556572074) mất đầu / mặt lạ: bảng face GLB cố định chỉ được ghi nếu vào trận trong vòng 10 phút sau khi mở launcher. Mở launcher lâu hơn (dùng Teams hub, chỉnh đội…) thì bảng không bao giờ được ghi. Nay không còn giới hạn thời gian và cứ 15 giây kiểm tra lại, mất thì ghi lại.
- Các file face của Ronaldo Juve / 2017 / 2027 và mọi face khác của bản lite giữ nguyên từng byte như bản trước.

**Launcher**
- Boosters: danh sách chỉ hiện tên ngắn ("Defending +5"); chọn xong mới hiện các chỉ số được cộng ngay dưới ô.
- Goals: bảng giải thích mỗi mức cho bao nhiêu bàn/mùa (Rare 0–3, Normal 3–8, Good 8–15, High 12–17, Star 15–22, Club #1 star 17–22, Superstar 18–25 – tiền đạo đá chính, 34 trận); mỗi cầu thủ có ô "Goals / season" min–max ngay dưới tên. Ô chọn mức hiện cả khoảng bàn ("Star · 15–22").
- Playstyle: 2 nhóm như trong game – Attacking playstyle (19 kiểu) và Defensive playstyle (11 kiểu: The Destroyer, Drop-Back Presser, Front-Line Presser, Front-Line Ball Winner, Attack Support, All-Round Defender, Passing-Lane Interceptor, Cover Defender, High-Line Organiser, Man Marker, Deep-Lying Defender). Thủ môn: Build-Up Goalkeeper + Offensive / Defensive Goalkeeper / Sweeper Keeper. Chọn kiểu nào hiện giải thích kiểu đó.
- Sửa số chỉ số bị xuống dòng ("80" thành 8 trên 0) khi sửa cầu thủ My League / Transfer.
- Nút "Xong" còn sót đổi thành "Done".

**My League – ẩn giải không dùng**
- Danh sách giải trong menu My League do game (thư viện native) tạo, gateway chỉ nhận ID giải đã chọn. Ẩn được thì phải sửa thư viện game, có nguy cơ hỏng Transfer, nên chưa làm. Launcher (Teams, Kits) chỉ hiện 6 giải của bản này.

**Đã kiểm tra lại**: Teams hub (mọi giải, mọi tab), Players + Refresh, trang chủ, Gameplay tuning, Coach, Kits – không lỗi JS, không mất ảnh. Lưu Goals / season qua gateway thật rồi đọc lại đúng.

## RC30.74 – bàn thắng theo mức, Dortmund Y17, lineup khoá, đặc điểm đội, ẩn giải châu Âu không dùng, giảm lag (chỉ bản SINGLEFIX-LITE)
**Kỹ năng / tên**
- Kỹ năng bẩm sinh hiện đúng tên kỹ năng eFootball (không còn "native 75").
- Đội 45 ở World Nation League là Brazil.

**Bàn thắng / kiến tạo**
- Goals: thêm mức **Custom** (sau Superstar) để gõ khoảng bàn/mùa.
- Mức bạn chọn (Rare … Superstar) giờ có tác dụng thật ở mọi giải: tỉ lệ bàn (kiến tạo) của cầu thủ trong tổng bàn của đội được giữ trong khoảng của mức đó. Chỉ áp khi bạn chọn mức khác mặc định; cầu thủ chưa chỉnh giữ nguyên.
  - UCL, Haaland (Man City), bàn/mùa: Rare 2–8, Normal 12–21, Star 40–45, Superstar 56–62, Custom 30–33 → 30–31, Custom 3–5 → 3–5.
  - Y17, Haaland (Dortmund), 3 mùa thử: mặc định 18–21 (trước gần như không ghi bàn), Rare 6–7, Normal 13–18, Star 18–30, Superstar 23–51 (trung bình 6 / 15 / 25 / 40), Custom 30–33 → 30–31.
- Y17 Dortmund: tỉ lệ bàn thật 2016/17–2017/18 (Haaland 26 %, Aubameyang 25 %, Reus 12 % …).

**Logo Dortmund (Y17)**: hết hiện logo Bayern (sửa 2 byte trong thư viện game; áo đấu cũng đúng Dortmund).

**Teams › Lineup**
- Mặc định **khoá vị trí**: vuốt lên xuống trên sân để cuộn trang, chạm nhầm không làm xáo đội hình.
- Chạm 1 cầu thủ → thanh chọn: Edit, ⇄ Swap (chạm cầu thủ thứ 2), Captain.
- Muốn kéo thả: bấm **✥ Move players**, xong bấm **✓ Done moving**.

**Teams › Identity (đặc điểm đội – ảnh hưởng tỉ số các trận CPU vs CPU)**
- 15 kiểu theo đội thật: Possession (Barcelona, Man City), Efficient (Arsenal), Star power (PSG), Champions DNA (Real Madrid), Heavy-metal (Liverpool), Park the bus (Atlético), Italian control (Inter, Juve), Steamroller (Bayern), Counter-attack, Entertainers (Tottenham), Bully, Fortress (Galatasaray, Dortmund), Rollercoaster (Man United, Chelsea), Scrappers, Balanced.
- 7 thanh chỉnh tay (Attack, Defence, Winning margin, Draws, Home, Big games, Consistency), mỗi thanh −2 … +2.
- Nút "★ Real-life identities" gán kiểu thật cho cả giải (chỉ đội chưa có); "Clear identities" xoá hết.
- Đo thật (UCL, cùng 1 đội, 4 mùa mỗi kiểu): Possession 2.65 bàn/trận, 47 % trận thắng cách 3+ bàn; Efficient 0.88 bàn/trận, 75 % trận thắng chỉ cách 1 bàn; Park the bus hoà 34 %, thủng 0.59 bàn/trận; Entertainers ghi 1.75 thủng 1.66; Steamroller 2.45 bàn, chỉ thua 21 %.

**My League – giải châu Âu không dùng**
- Các giải gốc của game trong mục Europe mà bạn không chơi (English League, Italian League, Spanish League, Ligue 2, Swiss League – ô Y08 cũ, Turkish League) giờ **tên rỗng, logo vòng tròn xám**. 6 giải bạn chơi (UCL, Y17, World, Saudi, Asia-Pacific, AFC) giữ nguyên tên và logo.
- Đã chạy giả lập thư viện game: 6 giải trên đổi, mọi giải khác cho kết quả y như bản cũ.

**Lag trong trận**
- Mod không còn quét bộ nhớ game khi đang đá (trước đây khi chưa tìm thấy bảng chiến thuật thì cứ 30 s quét lại một lần, kể cả giữa trận). Các luồng nền của mod chạy ở mức ưu tiên thấp, đọc bộ nhớ từng khúc nhỏ, giới hạn số lần quét.
- Gợi ý: để FPS 60 hoặc 90 thay vì 120 (máy nóng là tụt khung hình); thông số bóng/tuning chỉnh mạnh cũng có thể làm nặng.

**Đã kiểm tra lại**: build + verify; mô phỏng mùa giải (UCL, Y17); giả lập tên/logo giải trong thư viện game; launcher (Teams, Lineup, Identity, Goals) không lỗi JS.

## RC30.75 – mức bàn theo % số trận, Blitz Curler cho mọi cầu thủ, thêm cầu thủ mới bằng ID, catalogue gọn (chỉ bản SINGLEFIX-LITE)
**Goals – mức tính theo % số trận của giải**
- Bảng mức giữ như cũ, chỉ thêm %: Rare 0–10 %, Normal 10–25 %, Good 25–40 %, High 40–55 %, Star 55–70 %, Club #1 star 65–80 %, Superstar 75–95 % số trận của giải. Ô chọn hiện luôn số bàn tương ứng của giải đó (UCL 58 trận: Superstar 44–55; Y17 45 trận: 34–43; AFC 34 trận: 26–32). Kiến tạo cũng theo %.
- **✏️ Custom range** vẫn ở cuối danh sách: gõ khoảng chính xác. Trận ghi nhiều bàn không còn vượt khoảng (đạt chỉ tiêu thì bàn tiếp theo chuyển cho đồng đội).
- Đo thật: UCL Star 34–37, Superstar 44–54, Custom 30–32; Y17 Normal 7–10, Superstar 37–42.

**Blitz Curler cho mọi cầu thủ**
- Teams (danh sách đội) → nút **Blitz Curler: ON/OFF**. Bật: cú cứa lòng thường của mọi cầu thủ (trừ thủ môn) thành Blitz Curler, kỹ năng khác giữ nguyên. Tắt là trả lại như cũ. Đổi xong khởi động lại game.

**Player Catalogue – gọn lại**
- Chỉ còn **Top rated** (mặc định), **Favorites** và **＋ Add new player**.
- Thẻ đã có trong club không hiện trong catalogue. Thêm xong là thẻ biến mất ngay.
- **Select multiple**: thanh "N selected · Clear · Add selected to storage" nằm **trên đầu**, thẻ được chọn có dấu ✓ thứ tự; chạm lại để bỏ chọn.

**＋ Add new player – thêm thẻ bằng ID (cả thẻ eFootball ra sau này)**
- Dán / gõ ID thẻ → tự kiểm tra ngay khi gõ, nút chính đổi theo kết quả:
  - Thẻ có trong dữ liệu V32 (Pedri 105874702075941, Saka 106802415006264 … 172 thẻ đợt 05/11 và 12/11): thêm với **chỉ số thật**.
  - Thẻ mới của cầu thủ game đã có (ví dụ Yamal POTW 52905944185154, hoặc ID eFootball ra sau này): chọn thẻ để chép chỉ số (Ratings of …), rồi sửa trong player editor. Mặt, dáng, mô hình là của chính cầu thủ đó.
  - Thẻ đã có trong game: **Show card**. Muốn mặt mới eFootball cập nhật: **New face (.glb) →** mở GLB Face với ID điền sẵn.
  - Cầu thủ hoàn toàn mới (game chưa có mặt / mô hình): báo không thêm được, để tránh lỗi game.
- Không thêm sẵn thẻ nào – bạn tự thêm. Danh sách "Added by you" trong bảng: ✕ để xoá (thẻ đang ở club thì không xoá được). Thẻ bạn thêm tự được đưa lại nếu khôi phục save.
- Cách V32 thêm cầu thủ mới: mỗi thẻ chỉ là 1 dòng dữ liệu thẻ (147 chỉ số, kỹ năng, phong cách) trong hộp "New player"; mặt / mô hình lấy theo cầu thủ gốc. Mod này làm y như vậy. Diomande (106815299956712) không có trong V32.

**Vật lý cầu thủ (nghiên cứu)**
- Mọi bảng dữ liệu vật lý của game (tăng/giảm tốc, xoay người, rê bóng, chạm bóng, sút, chuyền, bóng bay) đã giải mã và chỉnh được ở Gameplay tuning.
- Va chạm vai, tì đè (JOSTLE), ngã / ragdoll (PhysX) là code cứng trong thư viện game, không có bảng số để chỉnh an toàn.

**Scissors Feint ở Smart assist (nghiên cứu, chưa có công tắc)**
- Đã tìm ra hàm chọn động tác feint của game và nhánh chặn một loại lệnh feint theo chế độ điều khiển, nhưng chưa chứng minh được sửa byte nào cho kết quả đúng mà không ảnh hưởng chỗ khác, và không thể thử trên máy thật ở đây. Vì yêu cầu "không lỗi game", bản này **không** thêm công tắc đoán mò vào Match Settings.

**Đã kiểm tra lại**: build + verify; mô phỏng mùa (UCL, Y17) cho mức %; Add new player (thư viện V32, chép chỉ số, thẻ đã có, thẻ đã sở hữu, cầu thủ không có, xoá); chọn nhiều + thêm vào storage → thẻ biến mất; Goals, Blitz, Kits, Teams không lỗi JS; gateway khởi động sạch.

## RC30.76

**Gameplay tuning → Player physics** (mục thứ 7 trong Gameplay tuning)
- 4 tab: **Quick**, **Acceleration** (gia tốc, độ "giật" khi khởi động), **Braking** (lực phanh, xoay khi phanh, phanh từ tốc độ cao, phanh ở tốc độ thấp), **Turning** (tốc độ xoay người, giữ tốc khi cắt 60° / quay 120° / quay đầu 180°). Mỗi mục có 14 kiểu di chuyển, chỉnh cả nhóm hoặc từng kiểu.
- Thêm mới: **Dribbling → Under pressure** (khống chế vội khi bị ép, tự che bóng: vùng nguy hiểm và thời gian đoán trước); **Attacking → Receiving** (chỉnh vị trí đón bóng, né cho bóng chạy, lùi về nhận); **Ball physics → Spin** (khoảng tốc độ sinh xoáy khi nảy, ma sát lúc chạm đất, độ lăn sau nảy).
- Đã rà toàn bộ 19 bảng dữ liệu trận đấu của game. Phần còn lại không đưa ra là thông số debug/test, trọng số chọn animation (sửa dễ làm cầu thủ chuyển động lỗi) hoặc bảng của chế độ khác.

**Phạm lỗi / trọng tài (nghiên cứu)**
- Game không có bảng dữ liệu nào cho trọng tài (độ khắt khe, thẻ vàng/đỏ, phạt). Việc thổi phạt và rút thẻ nằm trong code của game; các bảng "foul" chỉ chọn đoạn phim cắt cảnh.
- Phần có dữ liệu thì đã chỉnh được: AI áp sát, kèm người, đội hình phòng ngự (Gameplay tuning → Defending).
- Chưa sửa code trọng tài vì chưa xác định chắc chắn được chỗ sửa, và sửa sai có thể làm hỏng trận đấu.

**Blitz Curler**: đã áp dụng cho mọi cầu thủ, gồm cả thẻ của bạn (từ RC30.75). Bật/tắt ở nút **Blitz Curler** trong Teams, đổi xong khởi động lại game.

**Scissors Feint ở Smart assist**: vẫn chưa có công tắc.
- Hàm chọn feint có nhánh chặn một loại lệnh theo "chế độ". Dò tiếp thì "chế độ" này là trạng thái trận đấu (dùng ở nhiều chỗ khác), không phải kiểu điều khiển Smart.
- Khả năng cao là Smart assist không hề tạo lệnh Scissors từ phím, nên sửa nhánh này cũng không có tác dụng mà còn có thể gây lỗi. Vì vậy không thêm vào Match Settings.

**Đã kiểm tra lại**: build + verify; trang Gameplay tuning đủ 10 mục, mở từng tab Player physics / Under pressure, sửa số + Save, không lỗi JS.

## RC30.77

**Player Editor**: mặc định sắp **Newest added first**, thẻ vừa thêm lên đầu. Vẫn chọn được Sort by name / Overall / Level.

**Match Settings** (Home → Match Settings) có thêm 2 mục, bấm **Lưu và áp dụng**:
- **Blitz Curler (all players)**: ON/OFF, mặc định ON. Đã chuyển từ Teams sang đây, nút ở Teams đã bỏ. Đổi xong khởi động lại game.
- **Player contact**: chỉnh độ "lì" khi tì đè, va vai. **(Đã bỏ từ RC30.79: cách cộng/trừ chỉ số không phải chỉnh va chạm thật. Xem mục RC30.79 → Contact & duels.)**
  - Mức: Game (stock) / Softer (-8) / Stronger (+6) / Very strong (+12).
  - Cộng / trừ vào **Physical Contact** và **Balance** của mọi cầu thủ không phải thủ môn, trong giới hạn 40–99. Cầu thủ khỏe hơn vẫn khỏe hơn.
  - Game tự tính kết quả va chạm (thắng tì đè, đứng vững hay ngã) từ 2 chỉ số này, nên chỉnh vậy là an toàn.
  - Chỉ áp vào bản thẻ đưa vào trận. Chỉ số trong Player Editor và save không đổi; chọn Game (stock) là về như cũ. Có hiệu lực từ trận sau.
  - Áp cho các đội game lấy qua mod: đội của bạn và các đội My League.

**Va chạm (nghiên cứu thêm)**: cách game xử lý va chạm (tì đè, vấp ngã, va thủ môn, chấn thương) đều nằm trong code, không có bảng số. Hai chỉ số Physical Contact và Balance là chỗ chỉnh đúng và an toàn nhất.

**Scissors Feint**:
- Đã tìm ra chỗ game cho đảo chân liên tục: khi đang làm động tác Scissors mà có lệnh feint mới, game nối thêm một lần đảo ("scissors loop again").
- Advanced assist đảo được nhiều lần vì phím gửi lệnh lặp lại. Smart assist chỉ gửi 1 lệnh cho 1 lần đảo.
- Chưa tìm được chỗ đổi an toàn sang kiểu Advanced. Ép vòng lặp đoán mò có thể làm cầu thủ đảo chân mãi không dừng, nên bản này chưa có công tắc.

**Đã kiểm tra**: build + verify; Match Settings đọc/lưu 2 mục mới (giá trị sai bị từ chối); Player contact đổi đúng 2 chỉ số trên bản đưa vào trận, thủ môn và bản trong Player Editor không đổi; Player Editor sắp mới nhất trước; Teams không còn nút Blitz; không lỗi JS.

## RC30.78

**Scissors đảo nhiều lần ở Smart assist (thử nghiệm)**: Home → Match Settings → **Scissors repeat (experimental)**, mặc định **OFF**.

Các mức:
- **OFF (game)**: như game gốc.
- **ON · up to 3 scissors**: đảo chân liên tục, tối đa 3 lần. Đây là giới hạn sẵn có của game cho kiểu đảo lặp.
- **ON · 2 scissors**: đảo 2 lần rồi thoát.

Cách hoạt động (đọc trực tiếp code game):
- Game có bảng "lệnh feint → động tác". Lệnh Scissors của Smart assist (lệnh 9) ra động tác SCISSORS_OUT_L/R, chỉ đảo 1 lần. Lệnh 10 ra SCISSORS_OUT_LOOP_L/R, kiểu đảo liên tục như Advanced.
- Bật ON thì lệnh 9 dùng động tác LOOP. Động tác, hướng trái/phải, điều kiện được làm Scissors và hoạt ảnh đều là của game.
- Số lần đảo do bộ đếm của chính game giới hạn, nên không thể đảo mãi.
- Mức "2 scissors" chỉ hạ giới hạn bộ đếm đó xuống 1 bậc.

Lưu ý:
- Áp cho mọi cầu thủ làm Scissors kiểu này, kể cả máy.
- Trong lúc đang đảo mà bấm Scissors tiếp thì vẫn đảo thêm như game gốc.
- Đổi trong Match Settings, bấm "Lưu và áp dụng", có hiệu lực ngay, không cần khởi động lại.
- Mỗi lần ghi, game kiểm tra byte gốc và đọc lại; sai là tự trả về cũ. Chọn OFF là game về đúng 100% byte gốc (đã kiểm tra trên bản sao file game).
- **Chưa thử trên máy thật.** Nếu thấy lạ (đảo sai số lần, khựng), chọn OFF rồi báo lại.

**Đã kiểm tra**: build + verify; byte gốc ở cả 3 chỗ khớp; ghi ON/2/OFF rồi đọc lại đều đúng, OFF trả file về giống hệt gốc; Match Settings nhận mục mới.

## RC30.79

**1. Player contact: bỏ khỏi Match Settings, thay bằng thông số thật của game**
- Đã bỏ mục Player contact (cộng/trừ chỉ số). Không còn đổi chỉ số cầu thủ nào.
- Đã đọc hết 35 bảng thông số của game. Không bảng nào có "độ va chạm": tì đè, vấp ngã nằm trong code, không có số để chỉnh.
- Những thông số thật có liên quan được gom vào mục mới **Gameplay tuning → Contact & duels** 💪:
  - **Shielding & pressure**: tự che bóng, khống chế bóng khi bị áp sát, khoảng cách/thời gian đối thủ áp sát lúc nhận bóng.
  - **Collisions & balance**: bóng bật khi va người, bóng chạm chân/đùi sau va chạm, xoáy bóng sau va chạm, cản phá bóng của hậu vệ.

**2. Blitz Curler (Match Settings)**
- Khi **ON**: sút cứa (Controlled Shot) dùng hẳn quỹ đạo Blitz. Lực, độ xoáy và độ cong lấy mức cao nhất giữa sút cứa và sút thường, độ cong tối đa 14.
- Kỹ năng Blitz Curler vẫn gắn cho mọi cầu thủ như trước.
- Nếu bạn đã tự chỉnh số trong Gameplay tuning, số của bạn được ưu tiên.
- Theo cách game làm: Blitz chỉ ra khi sút cứa, giữ lực khoảng nửa thanh trở lên và hướng sút lệch khỏi giữa khung. Sút thẳng giữa khung thì không cong.
- Đổi xong khởi động lại game.

**3. Scissors repeat (Smart assist giống Advanced)**
- Khi ON, cầu thủ (trừ thủ môn) được thêm kỹ năng Scissors (kỹ năng số 70 của game). Kết hợp bản vá đảo chân lặp của RC30.78 nên Smart assist đảo nhiều lần như Advanced.
- OFF thì như cũ. Có hiệu lực từ trận sau.

**4. Match time (My League)** — Home → Match Settings
- **Game default** = **10 phút** (đọc trong code game: My League để thời gian = 0, game hiểu 0 là 10 phút).
- Chọn được 5 / 6 / 8 / 10 / 12 / 15 / 20 / 25 / 30 phút. Chỉ áp cho trận My League, chế độ khác không đổi. Có hiệu lực từ trận sau.

**5. Real Madrid 2017**
- Áo sân khách: đã sửa đường viền trắng.
- Thêm **áo thứ 3 (xanh teal)** và **áo thứ 4 (đen)**. Chọn trong Teams → Kits.

**6. Gameplay tuning: quỹ đạo sút và rà soát toàn bộ**
- Thêm thông số bóng: giới hạn xoáy, bóng nảy/lăn trên cỏ, tốc độ lăn, bóng nảy đổi xoáy.
- Tổng: **11 mục, 242 thông số, 873 trường**. Bảng sút đã có đủ 100%.
- Mọi trường của 19 bảng gameplay đều chỉnh được ở **All parameters**.

**7. Nhẹ máy, đỡ nóng**
- Giảm số lần quét bộ nhớ khi vào trận (4 → 2).
- Các tiến trình nền kiểm tra thưa hơn (theo dõi FPS dừng hẳn sau khi đã áp; lưu trạng thái 30 giây/lần thay vì 3 giây).
- Lời khuyên: để **60 FPS** và đồ họa tiêu chuẩn. 120 FPS là nguyên nhân nóng máy lớn nhất.

**8. Dung lượng (Storage)** — Gameplay tuning → ô **Storage**
- **Measure**: xem từng thư mục chiếm bao nhiêu và các file lớn nhất.
- **Clean up safely**: chỉ xóa file tạm, file sửa lỗi cũ quá 24 giờ, và thư mục xuất áo cũ. Không đụng dữ liệu game, mặt cầu thủ hay save.
- Phần lớn ~8GB là dữ liệu game do mod cung cấp (~1.7GB) cộng bản sao game tự chép vào thư mục Download. Riêng gói pc3700 (~300MB) có 3 bản giống nhau.
- **Không** dùng liên kết file (symlink/hardlink) để gộp bản trùng: game đã từng chặn đăng nhập vì symlink (RC30.64–67), và hardlink có thể làm hỏng mặt cầu thủ khi game ghi đè file. An toàn trước, nên chưa gộp.

**9. Nghiên cứu: sửa giao diện gốc (My League, bảng tỉ số, bảng xếp hạng)**
- **Đổi hình** (nền My League, bảng tỉ số, logo) là **làm được**: game đã tự dùng cách này để đổi bảng tỉ số riêng cho UCL. Mod sẽ đi đúng đường đó, giống cách thay áo.
- **Đổi bố cục** (di chuyển, thêm ô, đổi cấu trúc) là **không an toàn**, dễ lỗi game, nên không làm.
- Chưa làm trong bản này, cần thêm dữ liệu từ máy để làm mẫu.

**Đã kiểm tra**: build + verify; Match time 15 phút ghi đúng vào trận My League, về 0 khi chọn Game default, chế độ khác không đổi; Player contact cũ bị từ chối; Scissors ON thêm kỹ năng 70 cho cầu thủ, thủ môn không; Blitz tạo 37 giá trị, độ cong 14; Storage đo và dọn chạy đúng; dt870 ở cả 3 chỗ khớp mã kiểm tra (mặt Legends an toàn); không lỗi JS.

**Chưa thử trên máy thật**: Blitz, Scissors. Nếu lạ thì tắt trong Match Settings rồi báo lại.

## RC30.80

**1. Bỏ hẳn Scissors repeat**
- Đã xóa tính năng "Scissors repeat (experimental)" của mod khỏi Match Settings và khỏi code. Động tác scissors gốc của game vẫn giữ nguyên.

**2. Add player: cầu thủ mới vào thẳng My Team**
- Nguyên nhân: thẻ mới chỉ vào hộp ẩn "New player" mà game không bao giờ hiện, nên chỉ thấy trong launcher.
- Giờ bấm Add là thẻ vào thẳng câu lạc bộ (My Team). Thẻ đã thêm trước đây có nút **＋ My Team** trong mục "Added by you".
- Sau khi thêm: **đóng hẳn game rồi mở lại** để game tải danh sách mới.
- Cầu thủ eFootball mới sau này thêm được bình thường, miễn có ID thẻ. Mặt cầu thủ lấy theo cầu thủ gốc đã có trong game.

**3. Gameplay tuning**
- Đã rà toàn bộ: 242 mục / 873 trường, không trường nào trùng giữa các tab.
- Mỗi tab có nút **Reset "<tab>" to the game's values**: trả đúng giá trị gốc của game ngay trong trận, không phải đợi trận sau.
- Đặt giá trị Min lớn hơn Max (124 cặp) bị từ chối, kèm thông báo rõ.

**4. Save data (thay Save manager) và Storage**
- Ô **Save data**: chỉ còn **Back up my edits** và **Restore from backup**.
- Một file backup chứa save CLB cùng mọi chỉnh sửa launcher: cầu thủ, cầu thủ đã thêm, đội hình, chiến thuật, HLV, tuning, Match Settings, mặt GLB, áo Kit Studio, ảnh thẻ, My League.
- **Sửa lỗi lớn**: bản cũ (từ RC30.70) chưa bao giờ đóng gói được các chỉnh sửa launcher (game xuất file dạng zip, code cũ chỉ nhận dạng SQLite). Giờ đã đóng gói và khôi phục đủ, đã chạy thử.
- Cách dùng:
  - Lưu backup vào **Download** (đừng lưu trong Android/data), để xóa game vẫn còn.
  - Cài lại → mở app → **Restore from backup** → chọn file → Enter Game.
- **Storage**: ô Storage gốc và tab Storage dưới cùng giờ mở Storage của mod.
  - Số đo dung lượng giờ là số thật. Trước đây tính 2 lần các file cài đặt dùng chung (≈3 GB).
  - Tự xóa file backup tự động cũ (giữ 5 bản mới nhất, xóa bản cũ quá 3 ngày); trước đây chúng tích tới ~300 MB.
  - Không dùng liên kết file để gộp bản trùng, vì có thể làm mất mặt cầu thủ.

**5. Skill, knuckle, dipping, độ cao**
- Engine không có thông số "tốc độ thực hiện skill": tốc độ do animation và chỉ số cầu thủ (Dribbling, Balance, Agility…) quyết định. Muốn skill nhanh hơn thì tăng các chỉ số đó trong Player editor.
- Mọi bảng liên quan skill, xoáy, knuckle, dipping đã có đủ trong Gameplay tuning.
- Đã ghi chú rõ: độ cao ban đầu của knuckle/dipping chỉnh ở "Normal shot height" / "Finesse shot height". Các mục Knuckle/Dip chỉ đổi đường bay sau khi sút.

**6. Performance mode (Match Settings)**
- **Default**: như bản trước. Chọn 90/120 FPS thì mod giữ cứng mức đó.
- **Cool**: mod không giữ cứng 90/120 nữa, để game tự hạ FPS khi máy nóng. Các kiểm tra nền của mod chạy thưa gấp đôi.
- **Battery saver**: như Cool, cộng thêm màn hình chạy 60 Hz, nên game không vẽ quá 60 hình/giây.
- Có hiệu lực sau khi khởi động lại game. Không ghi file hay mã gốc nào.

**7. Áo thứ 3/4 Real Madrid 2017**
- Lỗi: áo chọn trong Teams → Kits cho Real 2017 bị bỏ qua khi vào trận (luôn dùng home/away mặc định).
- Giờ lựa chọn của bạn (kể cả áo teal/đen) đi vào trận ở mọi chế độ.

**8. Kit Studio**: đã chạy thử đủ bước (xem trước, kích thước số, tạo áo, export zip). Hoạt động bình thường.

**Đã kiểm tra**: build + verify; add player vào My Team (2 kiểu thẻ); reset tab và chặn Min>Max; backup/restore (34 file, 2 DB, 0 lỗi); đo Storage; Performance mode lưu/đọc đúng 3 mức; định tuyến áo Real 2017; Kit Studio export; dt870 khớp mã kiểm tra (mặt Legends an toàn); không lỗi JS.

**Chưa thử trên máy thật**: Performance mode (Cool/Battery saver), áo 3/4 Real 2017 trong trận, Add player vào My Team. Nếu lạ thì báo lại.

## RC30.81

**1. Storage: vì sao "Clean up" toàn 0 MB, và cách giải phóng thật**
- "Clean up" chỉ xóa file thừa của mod (backup tự động cũ, file tạm). Máy bạn không có file thừa nên báo 0 MB: đó là đúng, không phải lỗi.
- Phần nặng nhất **không phải file thừa**:
  - **Resource v9** (~3 GB) là một app riêng (companion). Lần đầu mở game, dữ liệu của nó được chép vào bên trong game.
  - **V19.1 livedata** (~1,4 GB) có trong APK, thư mục gateway và thư mục Download của game. Cả 3 bản đều đang được game dùng, xóa bản nào cũng hỏng đăng nhập hoặc mất mặt cầu thủ, nên mod không xóa.
- **Cách giải phóng thật ~3 GB**: mở Storage. Nếu thấy thẻ xanh **"Biggest saving: the resource pack app…"** thì dữ liệu resource v9 đã nằm đủ trong game.
  - Khi đó gỡ app resource v9: Cài đặt Android > Ứng dụng.
  - **Giữ lại file APK của nó.** Chỉ cần cài lại khi xóa dữ liệu game, cài lại game, hoặc bấm "Repair resources".
  - Nếu chưa có thẻ xanh, đừng gỡ: dữ liệu chưa chép đủ.

**2. Real Madrid 2017: bỏ áo 3/4, áo away màu thật**
- Đã gỡ hẳn áo thứ 3 (xanh teal) và thứ 4 (đen). Real 2017 còn đúng 2 áo: sân nhà và sân khách.
  - Đội nào trước đây đã chọn áo 3/4 sẽ tự về áo mặc định, không lỗi và không chặn Edit team.
- Áo away chỉnh sang **tím đậm** như áo away 2016/17 thật. Logo, viền trắng và chi tiết vàng giữ nguyên, ảnh thu nhỏ trong menu cũng đổi theo.
  - Màu tham khảo: thescore.com/liga/news/1059195, footballkitarchive.com/real-madrid-2016-17-away-kit, soccerbible.com (Real Madrid 2016/17 kits).

**3. Bỏ hẳn Add player**
- Đã xóa mục "＋ Add new player" khỏi Player Catalogue, cùng toàn bộ thao tác thêm thẻ ở gateway.
- Thẻ đã thêm trước đây vẫn được giữ nguyên trong save, nên cầu thủ đang dùng không bị lỗi.
- Thêm cầu thủ vào đội My League (Lineup > Add player to the bench) vẫn giữ: đó là đội hình, không phải tạo thẻ mới.

**4. Panel cầu thủ My League: thêm nhóm "Card"**
- Bấm cầu thủ > nhóm **Card**:
  - **Card art**:
    - Chọn ảnh: mở Card studio, ID cầu thủ điền sẵn. Căn ảnh trong khung thẻ và khung miniface rồi bấm Save to card.
    - Copy ảnh (thẻ + miniface) từ một thẻ eFootball bất kỳ, có thể chép cả nền của thẻ đó.
    - Về lại ảnh gốc của game.
  - **Card background**: Original, Epic, Big Time, 6 nền có sẵn, hoặc nền của bất kỳ thẻ nào (nhập ID).
- Dùng được cho cả thẻ lẫn cầu thủ gốc trong My League. Nếu game không nhận nền cho một cầu thủ thì giữ nền cũ, không bao giờ chặn khởi động game.
- **GLB face** cho cầu thủ My League đã có từ trước, theo ID cầu thủ. Launcher không có trình chọn file, nên nút Import giờ mở Card studio với ID điền sẵn; trước đây bấm chọn file trong launcher không mở được.
- Sau khi chỉnh: đóng hẳn app rồi mở lại.

**5. Đã kiểm tra My League chạy thật (mô phỏng trên dữ liệu game)**
- **Tam giác sức mạnh**: kéo một đội từ tier 5 lên tier 1 thì tỉ lệ đội mạnh thắng nó giảm từ 95% còn 37%. Reset trả về đúng mặc định.
- **Identity**:
  - Attack +2: đội yếu ghi trung bình 0,37 → 0,68 bàn/trận.
  - Big-game +2: tỉ lệ thắng đội mạnh 1,5% → 16%.
- **Bàn thắng/kiến tạo của cầu thủ mới chuyển đến** (cầu thủ đội khác cho vào đội):
  - Mặc định: ~1% số bàn của đội.
  - Superstar: ~67%.
  - Đặt 40–50%: ~41%.
- **Sửa lỗi**: tab Goals trước đây chưa hiện cầu thủ vừa chuyển vào đội cho tới lần mở app sau. Giờ hiện ngay để chỉnh.
- Mọi chỉnh sửa có hiệu lực khi vào My League. Mod áp dụng lại mỗi 20 giây, không cần làm gì thêm.

## RC30.82

**1. Nút Reset trong Gameplay tuning bấm không được: đã sửa**
- Nguyên nhân: launcher chạy trong WebView của app. WebView này chặn hộp thoại xác nhận mặc định, nên câu hỏi "Reset?" luôn bị coi là bấm Cancel. Vì vậy Reset không bao giờ chạy.
- Đã thay bằng hộp thoại riêng của launcher, có 2 nút Reset và Cancel. Bấm ra ngoài hộp thoại thì tính là Cancel.
- Sửa luôn mọi chỗ khác dùng hộp thoại kiểu cũ:
  - Reset từng tab và Reset ALL trong tuning.
  - Xóa identity hàng loạt (Tactics).
  - Đưa cầu thủ không phải thủ môn vào khung thành (Lineup).
  - Các thông báo lỗi (Coach, Lineup) trước đây không hiện, giờ đã hiện.

**2. Giật lúc sút / thỉnh thoảng giật: giảm tải nền trong trận**
- Mod không chạy gì nặng ở luồng chính của game; game không bao giờ phải chờ Python.
- Việc nền duy nhất còn nặng trong trận là lần dò bộ nhớ của tuning (tối đa 2 lần mỗi trận). Đã sửa:
  - Đọc từng khối nhỏ (1 MB thay vì 4 MB) và nghỉ giữa các khối, không chiếm CPU liên tục.
  - Chạy ở độ ưu tiên thấp nhất và chỉ trên các nhân CPU tiết kiệm (little cores). Các nhân mạnh để dành cho game.
- Tactics không ghi lại file đội hình nếu không có gì thay đổi.
- Nói thẳng: tôi không có máy để đo. Nếu vẫn còn giật nhẹ ở cú sút đầu tiên của trận, đó có thể là game tải hiệu ứng lần đầu (không phải do mod). Khi đó vào Match Settings > Performance chọn **Cool** hoặc khóa **60 FPS**, máy đỡ nóng và đỡ hụt khung hình.

**3. Ronaldo 2017: "xương" lòi ra sau gáy khi cúi đầu: đã sửa**
- Nguyên nhân: trong đầu có một mảnh lưới ẩn (387 điểm, nằm phía trong gáy). Nửa dưới của mảnh này bị gán theo xương cổ, không theo xương đầu.
  - Khi cúi đầu, da gáy đi theo đầu còn mảnh ẩn đứng lại, nên đâm xuyên ra ngoài da thành một mũi nhọn.
- Cách sửa: 130 điểm của mảnh ẩn được gán lại trọng số theo vùng da gáy ngay cạnh nó. Không đổi hình dạng, màu da, mắt hay tóc.
- Áp cho cả 4 phiên bản mặt NR17 (thường, ep00, ep01, lg00), ở cả 2 mức chi tiết (LOD).
- Đã mô phỏng lại:
  - Cúi 50°: trước sửa lòi ra 2,5 đơn vị, sau sửa 0.
  - Cúi 70°: trước sửa lòi ra 5,8 đơn vị, sau sửa 0.
  - Ngửa 25°/40° và tư thế thẳng không đổi.
- Các mặt khác trong cùng gói (NRA6, NJK3) giữ nguyên từng byte.

**Kiểm tra**
- Build + verify: 161 file, hash khớp.
- Gói pc9315 mới nằm trong RC30-DELTA-2.zip; mọi file khác trong gói được kiểm tra giống hệt bản cũ.
