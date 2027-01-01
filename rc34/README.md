# RC34 · Android · 73eFootball

## Cài bằng MT Manager

1. Sao lưu APK và save riêng. Giữ nguyên chữ ký đã dùng để cập nhật. Không gỡ ứng dụng, xóa dữ liệu hay tự xóa CPK. Giải nén artifact GitHub Actions trước.
2. Nếu đang dùng RC33 Preview bị lỗi hoặc RC32.7 Gameplay sạch, chép đè toàn bộ `assets/` của **RC34-over-RC33-or-RC32.7.zip** vào gốc APK. Nếu dùng V19.1 và Resource v9, dùng riêng **FULL8-RC34.zip**, chép đè `assets/` và `classes5.dex`. Nếu từng trộn bản mod hoặc tự đổi kit, dựng từ V19.1 sạch với gói đầy đủ. Không áp cả hai gói.
3. Ký và cập nhật theo quy trình cũ. Đợi launcher chuẩn bị tài nguyên, mở **Gameplay tuning** để kiểm tra, đóng mục đó rồi thử **Enter Game**. Mở lại sau lần nhận dữ liệu đầu tiên. Nếu vẫn gặp lỗi, giữ nguyên save và lưu lại thông báo lỗi mới cùng mục chẩn đoán tài nguyên.

RC33 có ba bản dt870 không đồng nhất. RC34 đồng bộ bản nguồn Legends với cả hai tệp phục vụ kit, cập nhật manifest và kiểm tra lại sau xuất. Không thay chữ ký hoặc vô hiệu hóa kiểm tra. Đã thử gateway trên Linux với V19.1 và dữ liệu mẫu. Chưa xác minh khởi động Android, vào trận, giữ save thật hoặc bản đồ kit trên thiết bị.

## Xem trước và chỉnh cầu thủ

- **Players → chọn thẻ → Appearance → Preview** mở Body, Motion và Celebration cho thẻ trong My Team. **Teams → Players → chọn cầu thủ → Look** mở các mục tương ứng trong đội. Chỉnh trước khi vào game. Lưu thay đổi rồi mở lại để kiểm tra.
- **Celebration preview** có 447 đoạn thuộc 422 mã cảnh từ V19.1. Kéo ngang để xoay, dùng **Front**, **Pause**, thanh thời gian, **1×** để chuyển tốc độ hoặc **Zoom**. Các nút **‹ Scene** và **Scene ›** chỉ đổi cảnh đang xem. Các hậu tố A, B, C hoặc số cuối là biến thể. Những cảnh có đồng đội, vật thể, kỹ xảo hay chuyển động trên cao chỉ hiển thị phần cử động của nhân vật chính trong khung xem.
- **Goal** có 286 lựa chọn và **Special** có 32, tính cả mã 0. Tìm theo tên, ID thẻ hoặc nhập `#212` để lọc đúng mã. Chọn ID trong danh sách hoặc bằng **‹ ID**, **ID ›**. Dấu * báo giá trị đã thay đổi. **Save celebrations** mới ghi ID và đọc lại. My Team và đội My League dùng hai trình lưu khác nhau. Không nhập số cảnh ngoài danh sách vào thẻ.
- Launcher đọc bảng tra của V19.1. **Goal #212** mở cảnh **0460**, **Goal #109** mở **0279**. Có 284 mã Goal và 31 mã Special mở được chuyển động, tính cả 2 Special dùng cảnh chung. Mã 0 là mặc định. Goal #128 trỏ tới 9500 nhưng chưa có đường chuyển động nhân vật chính được xác minh. Khi có nhiều biến thể, có thể bấm từng mã cảnh dưới khung xem. Xem cảnh khác không đổi ID. **Link preview** ghi liên kết cá nhân trên thiết bị sau khi bạn đối chiếu trong trận. **Unlink** bỏ liên kết. Video tự thêm cần WebView có bộ chọn tệp và IndexedDB.
- **Body preview** chỉnh 11 tỷ lệ. **Motion preview** dùng mô phỏng chạy, dẫn bóng và tư thế đứng. Mô hình trung tính, tỉ lệ và bước chạy gần đúng. Chưa có đoạn xem trước riêng cho đá phạt, phạt góc hay penalty. Cài đặt hình thể và chuyển động dùng chung theo mã thẻ. Phải sở hữu đúng thẻ mới lưu các mục này.

## My League

- Trong **Teams → Match results · Current season**, chuyển Matchday bằng mũi tên hoặc danh sách. Trận của bạn được tô nền, các trận khác là mô phỏng. Mở **Season · Goals** hoặc **Season · Assists** để xem tổng các sự kiện có tên trong mùa đang lưu. Màn Result và bảng xếp hạng gốc trong game chưa được kiểm chứng. Không có kho lưu mùa đã bị game xóa.
- Bộ xử lý so danh sách sự kiện đối thủ, báo cáo từng người và danh sách chung có định danh phân biệt hai bên. Chỉ ghi phần thiếu khớp đội hình và không vượt tỷ số. Nếu dữ liệu không đủ, nhãn *unattributed* giữ số bàn chưa rõ người. Các pha phản lưới không được tính cho chân sút. Không mặc định mỗi bàn có kiến tạo.
- Với đội đối thủ trong trận bạn đá, mở **Correct missing credits**, chọn người, bấm **+ Goal** hoặc **+ Assist**, xác nhận. Chỉ dùng khi rõ sự kiện. Danh sách chọn theo đội hình hiện tại, có thể khác thời điểm đá. **Undo last entry** chỉ gỡ lần nhập tay gần nhất của vòng đó. Không đổi tỷ số.
- Dùng mùa mới để thử **World Cup 2018** ở vị trí English League (113). Đây là giải tùy biến với 20 đội, 38 vòng sân nhà và khách, 380 trận. Y17 (518) thêm Lyon, Benfica, Porto 2018–19 và Napoli 2017–18, giữ ba lượt, 57 vòng cho 20 đội. Không thử chuyển giải trên bản save duy nhất.
- Danh sách tuyển dựa trên [World Cup Database](https://github.com/jfjelstul/worldcup) bảng squads và player_appearances năm 2018, đối chiếu thẻ có sẵn. Ưu tiên 11 người chơi được. Chưa đủ danh sách 23 người từng đội, vai trò và số áo có thể khác từng trận. Xem trường missing trong squads.json. Thụy Sĩ dùng Silvan Widmer thay cho vị trí hậu vệ phải thiếu thẻ, anh không dự VCK 2018. Đội hình CLB được chọn theo giai đoạn và loại người đã có trong Y17. Tùy chỉnh đội có sẵn có thể được ưu tiên.
- Có 48 bộ sân nhà và khách phục dựng, dùng huy hiệu từ gói nền. Màu và họa tiết là bản gần đúng. Chưa chứng thực từng logo thương mại, cổ, tay áo hay đồ thủ môn. Số thư mục 5151–5174 trùng trường kit trong squads.json.

## Chỉnh và tự kiểm tra

**Gameplay tuning → Full-power shots** cho phép chỉnh Power, Normal, Finesse. Mỗi kiểu có 6 mẫu cho mỗi mốc chỉ số 40 và 99. Chọn Both để đổi 12 mẫu khi đầy lực. Kéo mức tăng, bấm **Stage full-bar speeds**, xem bản nháp rồi **Save**. Ví dụ +5% đổi 120 thành 126 tính từ gốc. Chỉnh lần nữa ở +5% vẫn là 126. Giữ nguyên các mẫu lực nhẹ và nửa lực. Dùng **Restore selected full-bar speeds** rồi Save để trả các mẫu đã chọn về gốc.

- Thử A với gốc, B với +5%. Cố định người sút, chân, khoảng cách, góc và lực. So thời gian bóng đi và độ cao qua vạch. Sau đó trả tốc độ về gốc, thử riêng từng trường trong Flight. Các hệ số lắc, chúi và ngưỡng tốc độ dùng chung, có thể ảnh hưởng cả hai bên. Các nhãn là gợi ý thử nghiệm, chưa xác định được cơ chế kích hoạt cú đặc biệt ở mọi lần sút. Không có nút ép animation.
- Khi thử trên máy, ghi lại giải, vòng, hai đội, sân nhà/khách, người ghi và kiến tạo, so ngay sau trận và sau khi mở lại. Kiểm tra lượt về, mùa cũ, màu số áo và tình huống hai đội dùng màu gần nhau. Dừng thử và quay lại bản sao nếu thiếu đội, lỗi vào trận hay mất dữ liệu.

## Kit room và danh sách đối chiếu

Giải nén **RC34-Kit-Templates.zip** rồi mở **index.html** trong thư mục vừa giải nén. Chọn đội để xem hai bộ đồ, mẫu áo, quần, tất và người đá chính. Bấm **UV atlas** để xem PNG. Đây là ảnh ghép từ các vùng texture dùng trong game. Kích thước chữ, số, đường may, sắc độ, nhãn hiệu và hình dạng khi mặc có thể khác trong trận.

Đối chiếu **325 thẻ của 20 đội tuyển** với [World Cup Database](https://github.com/jfjelstul/worldcup) và [StatsBomb Open Data](https://github.com/statsbomb/open-data). Trường reference ghi trận, ngày, số áo, vai trò và mã trận StatsBomb. Bảy đội gồm Pháp, Bỉ, Anh, Uruguay, Tây Ban Nha, Bồ Đào Nha và Nhật Bản khớp 11 số áo đá chính ở trận được chọn. 13 đội còn lại có số áo chưa khớp. Các cầu thủ đá thay có nhãn Stand-in. Thụy Sĩ có nhãn riêng cho trường hợp trùng số nhưng khác người. Không suy ra thẻ có chỉ số, gương mặt hoặc độ tuổi năm 2018 từ số áo.

Bồ Đào Nha dùng 4-4-2 theo [trận Morocco ngày 20/6/2018](https://github.com/statsbomb/open-data/blob/master/data/lineups/7542.json), Cristiano Ronaldo đeo băng đội trưởng, đá phạt và penalty. Moutinho và Bernardo Silva phụ trách hai bên phạt góc. Các vị trí đá phạt lấy theo sự kiện trận khi có người phù hợp, ưu tiên người đá chính. Nếu thiếu thì để game chọn. Thiếu Manuel Fernandes, Ricardo Quaresma, Beto và Adrien Silva. Hai bộ đồ dùng màu sân nhà và sân khách dự kiến của giải, không thay theo màu đối thủ ở trận tham khảo.
