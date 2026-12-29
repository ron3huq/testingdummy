# Bàn giao 73eFootball Android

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
