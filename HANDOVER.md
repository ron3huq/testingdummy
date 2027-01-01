# Bàn giao 73eFootball Android

## RC34 · 01/01/2027, 12:44 UTC theo đồng hồ môi trường

Nhánh codex/rc34, mã đóng gói 54c06fa. [Xem Goal 212 hai góc](docs/rc34/goal212.gif). Đây là hình nhân, cùng 11 tỷ lệ cơ thể của ba thẻ Ronaldo có Goal 212, dùng khớp trong APK V19.1. Hai cảnh 0279 và 0508 ở commit 43abfea là hình so sánh. 0279 ứng với Goal 109. Lần chạy trước 53139248766 thiếu bảng tra, không phải bản cuối.

[GitHub Actions 53139847177](https://github.com/ron3huq/testingdummy/actions/runs/53139847177) đã thành công · [Tải RC34](https://github.com/ron3huq/testingdummy/actions/runs/53139847177/artifacts/18401497852). Hướng dẫn cài trong rc34/README.md.

### Kết quả và bằng chứng

- Dựng sạch trên Linux, cả ba ZIP qua SHA256SUMS. So SHA-256 nội dung từng tệp khi ghép 26 tệp của gói nhỏ lên hai nền RC32.7 và RC33. Khớp 1.063 tệp cài đặt bản đầy đủ ở cả hai nền, không tính README và mục thư mục ZIP. Kích thước đo tại máy dựng là 474.686.140 byte cho FULL8 và 39.988.889 byte cho gói nhỏ. ZIP trên Actions có thể khác do môi trường dựng.
- Thử riêng với gateway trên V19.1, cầu thủ số 7 Bồ Đào Nha giải 113, team 6, player_id 4522 mặc định Goal 212, Special 0. ui712_transfer_player_apply đổi 212 sang 109 rồi khôi phục 212. ui712_transfer_player_get đọc lại đúng cả hai lần. player_model.baseline khớp cả 11 trường của bản xem trước.

- Tái hiện lỗi trong hai ảnh ở embedded_gateway.initialize trên máy dựng với V19.1 ghép RC33. FULL8 riêng lẻ thiếu bản tin đăng nhập. Khi cung cấp phần còn lại của APK, gateway trả source_version_mismatch cho dt870_mobile_and.cpk. Bản custom-resources/legends-v10 vẫn là 7.868.416 byte, cùng SHA-256 với cache trong chẩn đoán. Hai bản livedata mới là 7.970.816 byte. Các dòng manifest riêng lẻ của RC33 đều đúng nên bộ thử cũ bỏ sót bất nhất này.
- RC34 đồng bộ ba tệp cả khi dựng và khi xuất kit. rc34/runtime_check.py dùng app.imy và gateway của gói cài, giả lập lớp Java trên Python 3.12. Lần đầu với cache cũ, lần mở lại và lần thiếu cache đều nhận ready, sửa được cache và đọc được 56 nhóm, 19 bảng. Không truy cập save của người chơi. Nhật ký cũ còn có lỗi riêng No shared hook page in branch range ở select-team, chưa xác minh lại trên Android.
- rc34/motion.py đọc common/demo/fixdemo/table_seamlessGoal.bin và goal/table_goal.bin từ dt220. Goal 212 đi tới hàng 212, tham chiếu 0x300E1 và GOAL_CELEBRATE_0460_FIX. A_dml_goal_celebrate_0460.uasset thuộc pc0010. Không thể dùng tên tệp trùng ID hoặc số thứ tự chuỗi thay cho bảng tra. Goal 220 được chuyển sang hàng 266. Có khoảng trống giữa ID 255 và 306.
- 447 đoạn của 422 cảnh. Khung xem là 20 điểm trên hình nhân trung tính, dữ liệu lấy mẫu, camera theo hông. 284 Goal và 31 Special khác 0 có đoạn xem. Special 22 và 24 trỏ tới bản tham khảo cùng khóa cảnh cố định. Goal 128 trỏ tới 9500 nhưng LS_goal_celebrate_9500_pl.uasset không có liên kết chuyển động chính đã xác minh. Danh sách pc0010 V32-r2 cũng không có thêm tệp ăn mừng. Bản 0 là mặc định. Chưa tái tạo đồng đội, mặt, sân, hiệu ứng hoặc các biến thể do bối cảnh trong trận.
- rc34/ui_check.py qua kiểm tra Chromium 360 px, chuỗi 109 → 128 → 212, đọc lại sau save và đổi Special độc lập. Thử riêng với gateway thật trên bản sao tạm, My Team trả 11 trường body và 8 motion, lưu Goal 212 cùng Special 14 rồi đọc lại trực tiếp ở gameplayers và phục hồi giá trị gốc. Chạy và dẫn bóng dùng mô phỏng gần đúng. Hiệu ứng trong trận chưa xác minh.

### Ba bước tiếp theo

1. Kiểm chứng trên Android với bản sao save, thử Gameplay tuning rồi Enter Game, mở lại và đối chiếu tình trạng tài nguyên. Chưa có máy Android nối với môi trường này.
2. Đối chiếu một pha ghi bàn Goal 212 với GIF ở trên. Kiểm tra thêm 109, Special 22 và 24, thu thập đường dẫn gói chuyển động bổ sung của 9500 nếu có.
3. Thử hai sân của giải 113 và 518 theo danh sách kiểm tra RC33 bên dưới, nhất là ghi nhận bàn và kiến tạo của đối thủ. Chưa đối chiếu bảng gốc trong trận.

Hiện không có câu hỏi chờ quyết định. Lịch sử RC33 và RC32 được giữ bên dưới.

## RC33 Preview · 01/01/2027, 07:23 UTC theo đồng hồ môi trường

Nhánh codex/rc33-preview. Mã gói thử mới tại 62ddc2f. Hai mốc 7855265 và c18a52c dùng bản đồ áo cũ. Không gộp vào main và không thay Release nền. Các ghi chép RC32 bên dưới là lịch sử. Quy trình RC33 ở AGENTS.md, hướng dẫn người chơi ở rc33/README.md.

[GitHub Actions 53106306627](https://github.com/ron3huq/testingdummy/actions/runs/53106306627) thành công. [Tải RC33-preview](https://github.com/ron3huq/testingdummy/actions/runs/53106306627/artifacts/18388760764) gồm bản đầy đủ, delta từ RC32.7, bộ UV, dữ liệu đội và hướng dẫn. [Xem thử Bồ Đào Nha](docs/rc33-portugal.png). Tệp ảnh là hình minh họa từ Kit room trên trình duyệt, chưa chụp trong trận.

### Đã kiểm chứng trên Linux

- Dựng trên FULL8-RC32.7-Gameplay.zip từ Release releasee, mã SHA-256 2ef8255d649985062827728d8e85980a282e2e841dd0a1b2bef77ba2028847d7. Mã Python và JS lấy từ chính gói này. Không tìm thấy RC32.7-Source.zip tại thời điểm kiểm tra.
- rc33/package.py dựng 3 ZIP, đối chiếu 329 dòng ui6-runtime-manifest.json và các dòng release-manifest.json có trên máy. So nội dung riêng từng tệp sau khi ghép 22 tệp delta lên nền sạch, khớp 1.062 tệp cài đặt bản đầy đủ. Mã băm ZIP có thể khác giữa hai lần dựng do thời gian tệp.
- rc33/check.py đã qua kiểm tra đối thủ cả hai sân, bản tin lồng nhau, danh sách chung, hai bàn cùng người, nhận lại bản tin, trường hợp mơ hồ, giới hạn theo tỷ số, sửa tay, SQLite đọc lại và hoàn tác. Thử mô phỏng riêng bằng myleague_realism.fixture_matches đến hết 38 vòng giải 113 và 57 vòng giải 518. Giải 113 có 325 thẻ và Y17 có 318 thẻ. Mỗi giải 20 đội. Đã thử đăng ký cấu hình đội và kit với libselect_team.so trong giả lập ARM64, chưa xác minh kết xuất Android.
- rc33/tune_check.py thử 19 bảng, 1.464 giá trị danh mục, gồm cả giá trị gốc, kiểm tra 12 mẫu Power +5% và đọc lại 941 trường được phép chỉnh cả khi thay đổi lẫn khi khôi phục trong bộ nhớ giả lập. rc33/ui_check.py gọi trình xử lý thật từ Chromium với dữ liệu mùa thử. Kiểm tra riêng nhóm 99 của Normal, Finesse, Power, lưu rồi phục hồi 6 mẫu mỗi kiểu. Thử lưu SQLite riêng cho sáu trường motion có lựa chọn. Trường 53 và 55 trong motion_choices.json chỉ có 0.
- Lần chạy Actions 53104983416 trả exit 1 ở bước dựng, máy không đọc được log chi tiết. Trình đọc rc30_iostore.py nhập cryptography, thiếu trong requirements ban đầu. Đã bổ sung thư viện này và thông báo chẩn đoán, dùng Python 3.12.

### Dữ liệu World Cup và quần áo

- Chọn bộ sân nhà và sân khách chính thức làm mẫu theo yêu cầu người chơi. Không đổi phối màu theo một trận cụ thể. Các vùng áo, tất, quần của kit 1024×1024 đã đối chiếu texture u0351p1, u5064p1 và u5065p1 trong gói nền. Bản 62ddc2f có mã texture, ảnh thu nhỏ và UID cùng nhóm 5151–5174. rc33/uniforms.py đọc lại 48 bộ và kiểm tra các vùng sau nén. Chưa xác minh từng họa tiết, màu chính xác hoặc cách dựng hình trên máy.
- rc33/squads.json có trận tham chiếu cho cả 20 đội. Dữ liệu đối chiếu từ jfjelstul/worldcup (squads, player_appearances, goals) và statsbomb/open-data (data/lineups và data/events theo reference.statsbomb). Khớp 11 số áo ở 7 đội, gồm Bồ Đào Nha đấu Morocco 20/06/2018. Vai trò có điều chỉnh theo sơ đồ hỗ trợ. Chưa xác minh định danh lịch sử của từng thẻ trùng tên.
- Đã mở index.html từ gói RC33-Kit-Templates.zip thử cả 24 đội và 48 đường dẫn trên Chromium 360 px. Bản gallery ghép các vùng texture thành hình minh họa. Lưu ý dự phòng cho các thẻ thiếu ghi ở missing và stand_in. Trường reference.set_pieces ghi số áo quan sát được trong trận tham chiếu, trường row.kickers là lựa chọn dùng cho game. Một quả phất dài từ phần sân nhà chưa đủ để giao đá phạt xa.

### Ba bước tiếp theo

1. Thử Android với save dự phòng. Đối chiếu một trận sân nhà và một trận sân khách từng giải với launcher và bảng Goals/Assists gốc. Nếu vẫn mất tên, xem rc24_cups.py tại CMD_GET_VSCOM_GAME_RESULT và myleague_73.py tại _sources, _events và _round_events. Cần bản tin đã bỏ dữ liệu cá nhân. Bảng trong launcher dùng rc30_tactics._matchday và _results, chưa sửa màn Result gốc. Bàn thiếu sự kiện từ mùa cũ chỉ sửa tay khi có chứng cứ.
2. Xác nhận màn chọn đội của 113, mùa Y17 cũ, lượt về, áo số và đội hình sau khi đổi qua lại giữa các giải. Xem myleague_73.install, myleague_worlds._extend, transfer_editor.configure và myleague_editor_runtime.install_native. Nếu tổng cấu hình đội vượt 128, phần thêm mặc định có thể không được nạp. Bộ áo phục dựng dùng huy hiệu có sẵn, chưa đối chiếu đầy đủ ảnh thật. Mỗi đội tuyển có 12–22 thẻ, Thụy Sĩ dùng một hậu vệ thay thế. Xem missing và stand_in trong squads.json.
3. Đo A/B trên Android theo rc33/README.md với cùng thẻ, vị trí, hướng và lực. rc30-tune.js tại strike chưa có góc bổng riêng của Power và chưa xác định cách ép Knuckle. rc30-squad.js tại poseStudio chỉ minh họa hình thể và chuyển động. clipPreview phụ thuộc quyền chọn tệp WebView. Chưa ánh xạ ID với hoạt ảnh ăn mừng gốc và chưa có thư viện clip.

Không có câu hỏi cần quyết định để tiếp tục. Chưa có thiết bị Android để xác minh ba mục trên.

## Lưu trữ RC32

Cập nhật 28/12/2026 00:45 UTC theo đồng hồ môi trường. RC32 Preview, mã nguồn ca0d983a656aadae0d2d1b6c0ec1d2a18841a0ff.
Nhánh làm việc cục bộ rc30-local, nhánh đã phát hành codex/rc32-preview của ron3huq/testingdummy. Bản trên main chưa xác minh. Quy trình ở AGENTS.md.

## Điểm bắt đầu khi đổi máy

Nếu bản sao thiếu rc31/changes.patch, kiểm tra đúng phiên bản bằng các lệnh sau từ kho đã có remote origin. Lệnh cuối tạo thư mục riêng chứa mã tại mốc phát hành, chưa gồm tài liệu viết sau đó.

```bash
git fetch origin codex/rc32-preview
git show -s --oneline ca0d983
git worktree add --detach ../rc32-source ca0d983
```

## Kết quả đã kiểm tra ở phiên RC32

- [Lần dựng 52196219097](https://github.com/ron3huq/testingdummy/actions/runs/52196219097) thành công. [Gói tải](https://github.com/ron3huq/testingdummy/actions/runs/52196219097/artifacts/18010486679) có FULL8-RC32-preview.zip, RC32-preview-over-RC30.zip và SHA256SUMS. Sau khi giải nén lớp ngoài, chạy `sha256sum -c SHA256SUMS` trong thư mục đó. Khả năng tải về sau khi artifact hết hạn chưa xác minh.
- rc31/check.py đã kiểm tra 46.623 hồ sơ vị trí, chân, kỹ năng 10+10, HLV, mặt cầu thủ, lịch, khóa thời tiết, đối thủ sân nhà/khách, danh sách Bayern 22 người và đọc lại tốc độ mô phỏng.
- rc31/tune_check.py đã kiểm tra 19 bảng, 1.464 giá trị danh mục, 112 điểm biên API hệ số cũ, từ chối thay đổi không hợp lệ và khôi phục trong bộ nhớ mô phỏng.
- rc31/ui_check.py chạy Chromium 360 × 740 với cầu nối mô phỏng. Đã thử đổi liên tiếp hai cặp, tay áo, vị trí, Schedule, lưu thời tiết, tìm kiếm, lưu và reset tuning. Giao diện có 11 nhóm, 279 mục chỉnh và 555 mục chỉ đọc. Match Settings có 8 lựa chọn cấu hình, Game Speed có 11 mốc. Thử riêng với SQLite trong bộ nhớ đã lưu và đọc lại +1.25, +1.5, +1.75.
- Phiên bàn giao chỉ rà tài liệu và mã, chưa chạy lại toàn bộ build. Không có sửa đổi tính năng đang dang dở trong cây làm việc lúc bắt đầu viết.

## Ba bước kế tiếp theo thứ tự ưu tiên

1. **Kiểm tra Android và tốc độ.** Điểm dừng ở rc30-tune.js hàm matchSettings(), rc25_settings.py hàm apply_feature() và rc30_tune.py hàm _commit(), _check_pairs(). Đã đối chiếu giá trị và thử đọc lại trên mô phỏng. APPLIED chưa chứng minh tốc độ trận. Đo thời gian thực của cùng đoạn trận ở +1, +1.25, +1.5, +1.75, +2 với cùng thiết bị, FPS và thời lượng trận. Ghi cả khởi động lại và reset. Chưa xác minh crash, nhiệt, pin hoặc toàn bộ ngôn ngữ launcher.
2. **Tái hiện My League và Bayern UCL.** Trong myleague_73.py, recover_opponent() chỉ bổ sung khi opp_goal_player_list hoặc opp_assist_player_list có ID khớp đội hình. Nếu thiếu sự kiện, tỷ số không đủ để phục hồi tên. Chưa có mẫu thực tế hoặc sửa lịch sử cũ. So sánh kết quả hai lượt với Goals. Trong transfer_editor.py, source(127,122) có danh sách dự phòng khi thiếu dữ liệu đúng đội. Đội đã lưu có thể che nhánh này. Đối chiếu save cũ và mùa mới. Sơ đồ 4-2-3-1, số áo theo thứ tự và XI chính thức chưa xác minh. Kiểm tra thêm myleague_editor_runtime.py hàm project() khi màn hình thiếu kỹ năng gốc dù dữ liệu còn đủ.
3. **Đo gameplay trước khi mở thêm chỉnh sửa.** Đọc phần cuối rc31/ANALYSIS-VI.md. So sánh cùng cầu thủ ở 80, 99, 127, đếm lần chạm bóng, dùng chân yếu, mất bóng, tạt và sút. Coman và Messi cùng bật cờ 63–66 nên các cờ đó chưa giải thích chênh lệch. Đo riêng độ cao và điểm rơi. Cấp Dipping Shot hay Edged Crossing chưa chứng minh đổi được mọi cú sút hoặc tạt thường.

## Các hướng còn vướng

- Đã tìm tên StrongKnuckleShoot, StrongBlitzCurve, StrongLowShoot, ShootSpeedUp, ParameterAll120, PowerTackle và cặp Aura/Armor. Đối chiếu tên không cho ánh xạ một-một giữa kỹ năng và hiệu ứng. Điều kiện kích hoạt, hồi chiêu và liên hệ tia sét của Bale chưa xác minh.
- dt220 có ba thư mục FoxAnim và 13 bảng fixdemo. table_foul.bin thuộc nhóm cảnh. Cách chỉnh phán quyết chưa xác minh. dt270 có replay mẫu, chưa biết cách chọn replay trực tiếp. AddedTimeVariousData chưa cho công thức bù giờ.
- dt230 có dribbleMatching0–4. Cách chọn animation riêng, dáng đá phạt, penalty, xu hướng sút, tính cách và mức căng thẳng trận chưa xác minh. Lựa chọn mặt NR17 chưa chứng minh đổi toàn bộ model Ronaldo 2017.
- Bản dựng yêu cầu tải RC26. APK V19.1, Resource v9, V32 và thư mục phân tích cục bộ không được bảo đảm có trên máy mới. V32 từng dùng để đối chiếu, khả năng cài RC32 trên V32 chưa xác minh.

## Câu hỏi chờ quyết định

Không có quyết định đang chặn ba bước trên. Dữ liệu còn thiếu là kết quả trên thiết bị và mẫu sự kiện trận đã loại thông tin cá nhân.
