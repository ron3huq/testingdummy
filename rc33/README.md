# RC33 Preview · Android · 73eFootball

Nền được ghim là [FULL8 RC32.7 Gameplay](https://github.com/ron3huq/testingdummy/releases/download/releasee/FULL8-RC32.7-Gameplay.zip). Gói chỉ dùng để thử trên bản sao. Chưa xác minh launcher, vào trận, hiển thị kit, save cũ và vật lý bóng trên Android.

## Cài bằng MT Manager

1. Sao lưu APK, save, đội hình và thiết lập. Giữ khóa ký cũ. Giải nén lớp artifact GitHub Actions, kiểm tra bằng `sha256sum -c SHA256SUMS` nếu dùng Linux.
2. Chọn đúng **một** ZIP. Với V19.1 và Resource v9, dùng FULL8-RC33-Preview.zip, chép đè assets/ và classes5.dex vào gốc APK như RC30. Nếu APK đã áp chính xác FULL8-RC32.7-Gameplay.zip sạch, có thể dùng RC33-over-RC32.7.zip, chép đè assets/ từ gốc. Không áp ZIP nhỏ lên RC30, RC32 hay bản đã thay các tệp kit.
3. Ký lại theo quy trình cũ. Giữ bản sao save riêng, không xóa dữ liệu. Mở launcher, để game nhận đủ tài nguyên rồi đóng và mở lại để kiểm tra kit. RC33-Kit-Templates.zip chỉ chứa các mẫu UV và màu dùng khi dựng, không chép ZIP này vào APK.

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
- **Teams → Players → Body preview / Motion preview** dùng hình nhân minh họa có thể xoay và dừng. Lưu khi sở hữu thẻ, trước khi vào game, rồi mở lại. Thiết lập này dùng chung cho các bản sao cùng thẻ. Mô hình không tái hiện chính xác chuyển động gốc. Trong **Celebrations** có thể gắn video cá nhân theo ID nếu WebView hỗ trợ chọn tệp và IndexedDB. Chưa kèm thư viện video hoặc ánh xạ dáng ăn mừng.
- Khi thử trên máy, ghi lại giải, vòng, hai đội, sân nhà/khách, người ghi và kiến tạo, so ngay sau trận và sau khi mở lại. Kiểm tra lượt về, mùa cũ, màu số áo và tình huống hai đội dùng màu gần nhau. Dừng thử và quay lại bản sao nếu thiếu đội, lỗi vào trận hay mất dữ liệu.

## Kit room và danh sách đối chiếu

Giải nén **RC33-Kit-Templates.zip** rồi mở **index.html** trong thư mục vừa giải nén. Chọn đội để xem hai bộ đồ, mẫu áo, quần, tất và người đá chính. Bấm **UV atlas** để xem PNG. Đây là ảnh ghép từ các vùng texture dùng trong game. Kích thước chữ, số, đường may, sắc độ, nhãn hiệu và hình dạng khi mặc có thể khác trong trận.

Đối chiếu **325 thẻ của 20 đội tuyển** với [World Cup Database](https://github.com/jfjelstul/worldcup) và [StatsBomb Open Data](https://github.com/statsbomb/open-data). Trường reference ghi trận, ngày, số áo, vai trò và mã trận StatsBomb. Bảy đội gồm Pháp, Bỉ, Anh, Uruguay, Tây Ban Nha, Bồ Đào Nha và Nhật Bản khớp 11 số áo đá chính ở trận được chọn. 13 đội còn lại có số áo chưa khớp. Các cầu thủ đá thay có nhãn Stand-in. Thụy Sĩ có nhãn riêng cho trường hợp trùng số nhưng khác người. Không suy ra thẻ có chỉ số, gương mặt hoặc độ tuổi năm 2018 từ số áo.

Bồ Đào Nha dùng 4-4-2 theo [trận Morocco ngày 20/6/2018](https://github.com/statsbomb/open-data/blob/master/data/lineups/7542.json), Cristiano Ronaldo đeo băng đội trưởng, đá phạt và penalty. Moutinho và Bernardo Silva phụ trách hai bên phạt góc. Các vị trí đá phạt lấy theo sự kiện trận khi có người phù hợp, ưu tiên người đá chính. Nếu thiếu thì để game chọn. Thiếu Manuel Fernandes, Ricardo Quaresma, Beto và Adrien Silva. Hai bộ đồ dùng màu sân nhà và sân khách dự kiến của giải, không thay theo màu đối thủ ở trận tham khảo.
