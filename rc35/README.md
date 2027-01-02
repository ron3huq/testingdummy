# FULL8 RC35.5 · bản xem trước Android

Sao lưu APK đang dùng và dữ liệu lưu trước khi thử. Dùng lại khóa ký cũ trong MT Manager. Chọn một trong hai cách.

- Với V19.1 và Resource v9, giải nén **FULL8-RC35.5.zip** và áp assets/ cùng classes5.dex theo quy trình FULL8.
- Với RC35.4, RC35.3, RC35.2, RC35.1, RC35, RC34, RC33 Preview hoặc RC32.7 Gameplay sạch, áp **RC35.5-over-RC35.4-RC35.3-RC35.2-RC35.1-RC35-RC34-RC33-or-RC32.7.zip** một lần. Chép đủ các tệp trong assets/launcher. Nếu đã thay kit hoặc dữ liệu khác, dùng bản đầy đủ trên bản sao sạch.

## My League
Trong Teams → My League · New season, chọn World Cup 2018 hoặc Y17 Champion League, chọn đội và nhấn Use for next season. Khi bắt đầu mùa mới, lựa chọn này thay lựa chọn trong game một lần. Dùng Clear selection để hủy trước khi bắt đầu. Không xóa mùa cũ. Danh sách gốc trong game có thể vẫn hiện tên English League. Y17 có thêm Lyon, Benfica, Porto và Napoli.

## Chỉnh cầu thủ
Trong Player Model, kéo thanh ở từng dòng bên trái. Chạm tên dòng để phóng gần, kéo ngang model để xoay và chọn Full body để về toàn thân. Mặc định dáng đứng tạm dừng để dễ so sánh. Animation có các nút chọn trực tiếp. Đá phạt và penalty ưu tiên đoạn chuẩn bị đứng thẳng. Kick tập trung vào đoạn vung chân của hoạt ảnh giới thiệu thẻ. Animation library giữ toàn bộ đoạn nguồn.

## Quỹ đạo thử nghiệm
Mở Gameplay tuning → Full-power shots → Cross & finesse · All players. Chọn Stage curved crosses hoặc Stage fast finesse, kiểm tra các giá trị rồi Save. Có thể bật cả hai. Restore crosses và Restore finesse đưa từng nhóm về mặc định sau khi lưu. Sao lưu trước nếu đã chỉnh các trường này.

Hai thiết lập dùng chung cho cả hai đội. Không thêm skill. Cấu hình tạt thay hệ số cong và tốc độ. Cấu hình cứa lòng dùng các mẫu tốc độ sút thường và giảm độ bổng đầy lực xuống 14. Chưa đo quỹ đạo trong trận. Giữ nguyên trọng tài và replay.

## Xem 3D

Trong **Players**, chọn thẻ, mở **Celebrations**, tìm #212, chọn **Goal #212**. Mã này liên kết cảnh 0460 trong bảng V19.1. Mã 0 để game quyết định. Goal #128 trỏ tới cảnh 9500 chưa có chuyển động chính để xem. Không dùng số cảnh làm mã ăn mừng. **Link preview** lưu tham chiếu cục bộ khi đang xem chi tiết. Đóng Scene details để quay lại đoạn gốc. **Save celebrations** mới ghi và đọc lại ID. Dùng **Local reference video** nếu muốn đối chiếu video từ máy.

Camera Follow xoay theo vai khi ăn mừng. Kéo ngang để xoay, nhấn **Front**, **Back view**, **Rotate**, **Zoom** hoặc **Face**. Nhấn **Pause** rồi dùng **−1f** và **+1f** hoặc thanh thời gian để xem từng khung. Nút **1×** chuyển tốc độ xem. Đầu của thẻ Ronaldo 4522 dùng SK_4522_Face từ Resource v9. Thẻ khác dùng đầu chung nếu không thuộc nhóm Ronaldo được nhận diện. Trang phục minh họa lấy từ bộ chọn đội tuyển. WebView cần WebGL. Khi không có 3D, nhãn báo mô hình khớp giản lược.

**Player Model** đọc 11 tỷ lệ của thẻ. **Animation** có 27 nhóm với 151 đoạn chọn nhanh. Chọn **Kit poses** để kiểm tra chữ và số lưng ở nhiều góc, hoặc **Kick**, **Free kick**, **Throw-in**, **Wall**, **Penalty**, **Keeper**, **Turn** để xem dáng. Cảnh 0077 phát trọn đoạn mặc định. Highlight xem riêng 97 khung đầu. Bấm **Playback options → Back view** để nhìn từ phía sau theo hướng ban đầu. Chọn một mục trên thanh trên cùng để đổi cả ô chỉnh và nhóm chuyển động. Trong Playback options, dùng Clip để duyệt các đoạn tham khảo. Các đoạn tham khảo lấy từ V19.1, chưa xác minh ánh xạ ID dáng trong trận. Chọn cảnh và điều chỉnh ID thẻ là hai thao tác độc lập. Thẻ đã sở hữu mới lưu được tỷ lệ và dáng. Dùng − / + để chuyển giữa các giá trị thẻ hợp lệ. Hai mục tay 53 và 55 chỉ có 0. Kick là đoạn tham khảo, chưa xác định trường lưu dáng sút riêng.

Khung xem chiếu chữ và số lên lưng trước khi áp chuyển động, tránh chữ giãn theo vùng vai của ảnh trải vải. Trong bộ cài, các lớp chữ của Bồ Đào Nha và Pháp được nâng trong giới hạn ô chữ gốc. Vị trí thực khi game dựng hình chưa xác minh.

Trình xem giữ nhân vật chính ở giữa. Dữ liệu cảnh có 67 khớp. Hệ số hình thể, khớp phụ, ánh sáng, trang phục, giày và camera chỉ gần đúng. Chưa có bạn diễn, vật thể, bóng, hiệu ứng hoặc chuyển động vải trong khung xem. Chưa xác minh Android, trận thật hoặc đối chiếu video trên thiết bị.

## Kiểm tra sau khi cài

Mở **Gameplay tuning**, sau đó thử **Enter Game** trên bản sao. Đóng và mở lại ứng dụng. Nếu gặp lỗi chuẩn bị tài nguyên, giữ nguyên save và ghi lại chẩn đoán. Kiểm tra một trận My League cả sân nhà và sân khách, đối chiếu bàn và kiến tạo của hai đội trước và sau khi mở lại. Không ghi đè mùa chính khi chưa kiểm tra.

## Kit và số áo

Trong **Playback options**, chọn đội và **Home** hoặc **Away** để xem thử. Đây là lựa chọn cục bộ cho khung xem. Thẻ đội tuyển có trong danh sách World Cup dùng số áo tương ứng. Thẻ ngoài danh sách có thể không hiện tên hoặc số. Khi không biết đội, trình xem dùng Bồ Đào Nha cho Ronaldo hoặc Pháp cho đầu chung.

Giải nén **RC35.5-Kit-Templates.zip** rồi mở **index.html**. Chọn một trong 20 đội tuyển để xem mặt trước và sau trên model. Mở **UV atlas** để xem từng phần của bộ đấu. Ảnh mẫu dùng số đội trưởng trong danh sách, kể cả khi đội trưởng là thủ môn. Cả hai bộ trong ảnh đều là trang phục cầu thủ sân.

Bồ Đào Nha dùng bộ đỏ, quần đỏ và tất xanh do chủ dự án gửi. Bộ trắng sân khách giữ bản dựng trước vì gói gửi lên chỉ có một bộ Bồ Đào Nha. Pháp dùng cả hai bộ được gửi, gồm áo xanh đậm với quần trắng, tất đỏ và áo trắng với quần xanh đậm, tất trắng. Tên, số ngực, số lưng và số quần dùng lớp in riêng. Số 7 đã chỉnh dáng. Chưa xác minh phông chữ và tỷ lệ trên Android.

18 đội tuyển còn lại dùng hai mã áo quốc gia sẵn có trong trận World Cup của My League. Nếu đã tự chọn áo trong **Teams → Kits**, lựa chọn đã lưu được ưu tiên. Trong **Kit room**, ảnh menu gốc của Resource v9 có số mẫu, độc lập với số của cầu thủ trong đội hình.

- Croatia, Bỉ, Anh, Brazil, Uruguay, Argentina, Tây Ban Nha, Đức, Nhật Bản có ảnh trải vải riêng trong pc0101. Khung 3D dùng ảnh giải mã từ các bộ đó.
- Colombia, Mexico, Hàn Quốc, Thụy Sĩ, Đan Mạch, Úc, Morocco, Iran, Peru có ảnh menu dạng _f. Chữ **Approx.** ở khung 3D báo rằng hình xem thử dùng màu và hoa văn từ ảnh menu, chữ và số thay thế. Trong trận, từng đội vẫn chọn hai mã gốc của mình.
- Đội hình dùng thẻ sẵn có. Bảy đội khớp đủ số áo của 11 cầu thủ xuất phát theo trận mẫu. Với các đội khác, xem **Missing cards and stand-ins** để nhận biết cầu thủ thiếu và thẻ thay thế.

## Chuyển động và gameplay

**Animation → Animation library** có 2.782 đoạn, bao gồm diễn viên phụ. Trong ô tìm kiếm, thử `goal celebrate 0460`, `jostling`, `offside`, `foul`, `injury` hoặc `coach`. Mỗi đoạn hiển thị một người. Số cảnh không phải ID để gán cho các trường chạy hay sút phạt. Trong **Celebrations**, chọn ID ngay phía trên model để tự phát. **Scene details** chứa các cảnh phụ và liên kết cá nhân.

**Gameplay tuning → Full-power shots → Edit speed samples** có hai mốc 40 và 99, mỗi mốc 6 mẫu, mỗi mẫu 3 giá trị theo mức lực. Trong Normal và Finesse, mục Launch height điều khiển hai mốc bổng và hệ số trung gian. Các ngưỡng bóng lắc và các pha bóng chúi nằm trong Shared ball physics. Tác dụng khi chơi cần được đo lại trong trận. Đổi hệ số không đảm bảo mọi cú sút mạnh đều kích hoạt kỹ năng.


**Animation** dùng các đoạn tham chiếu cho khâu chuẩn bị sút phạt và phạt đền. Một số ID dùng chung đoạn xem. **Kick** là đoạn trích từ cảnh thẻ, chỉ xem. **Player Model** cho chỉnh từng thanh và tự phóng vùng tương ứng.

**Full-power shots → Cross & finesse** áp giá trị chờ lưu cho toàn bộ cầu thủ. Kiểm tra rồi lưu trong Gameplay tuning. Chưa đo đường bóng trên điện thoại.

### Cảnh chạy ra góc sân

Mở **Players → Celebrations** trên thẻ CR7 đã nhận diện. **CR7 · Shirt off** phát một lượt từ bước chạy lấy đà tới lúc dừng ở góc cờ. Kéo dòng thời gian, xoay ngang hoặc dùng các nút từng khung. Dùng **Goal** hoặc **Special** để quay về thẻ. Trong lúc xem không có nút lưu ID. Cảnh này được dựng riêng bằng WebGL trong editor, không thay thế dữ liệu động tác của trận đấu và không cấp ID mới.

Mốc ở 30 khung/giây theo đoạn đầu video 55444: 21 chạm bóng, 47 nắm cổ áo, 57 áo che mặt, 96 thoát đầu, 119–143 rút tay, 150 vung áo, 154–198 dang tay. Đoạn tụ lại ở góc sân tham khảo 55443. Tư thế bị khuất, chuyển cảnh sau khung 198, khán đài và đồng đội được dựng lại. Chưa xác nhận trên Android.
