# RC31.1 Preview cho 73eFootball V19.1 + Resource v9

Nền RC30 c855d53. Chưa thử trên thiết bị Android. Giữ bản RC30 và sao lưu dữ liệu trước khi thử. Không gỡ game hoặc xóa dữ liệu. Dùng đúng một cách sau.

- FULL8 thay cho bước áp RC30. Trong MT Manager, chép đè assets/ và classes5.dex vào APK V19.1 như trước, giữ phương thức nén của bản cũ, ký bằng khóa cũ, cập nhật đè. Giữ Resource v9.
- Bản nhỏ over-RC30 chỉ dùng trên bản đã áp RC30 c855d53. Chép đè assets/ rồi ký và cập nhật như trên. Không chép thư mục ZIP bọc ngoài.
- Nếu gặp lỗi, quay lại APK RC30 đã giữ, cùng chữ ký. Chưa xác nhận khả năng hạ phiên bản trên máy của bạn.

## Kiểm tra trên máy

1. Mở launcher, vào game, mở lại My League và kiểm tra lịch cũ. Trong Teams chọn giải và CLB rồi mở Lịch đấu. Chọn thời tiết vòng chưa chuẩn bị, mở lại tab, vào trận và so sánh. Tự động xóa lựa chọn riêng. Lịch Y17 mới giữ các cặp đấu, thử 64 thứ tự vòng để giảm chuỗi sân nhà hoặc sân khách dài. Mùa đã lưu giữ nguyên.
2. Trong Lineup, bật Swap một lần để đổi nhiều cặp. Chạm lại cùng người để bỏ chọn. Bấm nút Swap lần nữa để kết thúc. Đã bỏ đường tắt Transfer cũ. Vẫn chuyển nhượng được từ ghế dự bị.
3. Trong Players, mở Foot & positions, kiểm tra vị trí chính và độ thành thạo từng hàng. Lưu rồi mở lại. Vị trí chính luôn Full. Bản cũ ghi sai ô nên cần kiểm tra lại cầu thủ từng sửa. Không tự đoán và đảo lịch sử chỉnh sửa cũ.
4. Chọn Undershirt hoặc High neck. Bật Custom undershirt colour để chọn màu hoặc bỏ chọn để dùng màu mặc định. Bấm Save accessories. Kiểm tra cả sân nhà và sân khách.
5. Chỉ số cá nhân và hàng loạt cho phép 127. Không nhập 128. Thử cùng cầu thủ, thể lực, HLV, đối thủ, độ khó và góc camera ở 80, 99, 127. Đo thời gian rê qua cùng một đoạn sân và số lần mất bóng. Chỉ số lưu được chưa chứng minh hiệu quả trên sân. HLV đã chỉnh trực tiếp được ưu tiên hơn chemistry của CLB cho cùng chiến thuật.
6. Card art tách phần sao chép và khôi phục. Trong công cụ GLB chọn NR17 hoặc R9D2 cho ba thẻ cố định 89138556572074, 106781745353130, 106734785925546. Đây là lựa chọn khuôn mặt. Giới hạn tệp từ 32 lên 64 MiB, vẫn 5 ô tự nhập. Tệp lớn có thể gây thiếu RAM.
7. Bật Blitz Curler (all players) để thử thêm Edged Crossing và Dipping Shot cho cầu thủ ngoài sân trong luồng My League. Chỉ cấp điều kiện kỹ năng. Chưa ép mọi cú tạt và sút thường đổi quỹ đạo. Kiểm tra cả kỹ năng có sẵn lẫn bổ sung sau khi khởi động lại.
8. Chế độ Cool và Battery saver kiểm tra lại tuning mỗi 12 và 20 giây. Có thể mất lâu hơn để áp lại thay đổi. Chưa đo nhiệt, FPS hoặc bộ nhớ trên thiết bị.

Đóng hẳn và mở lại game sau khi lưu chỉnh sửa. Báo lỗi kèm ID thẻ, giải, vòng, bước tái hiện và ảnh màn hình. Không gửi khóa ký.

## RC31.1 · Thay đổi so với RC31 Preview

- Bản nhỏ RC31.1-preview-over-RC30.zip chứa trọn thay đổi từ RC30 c855d53. Nếu đã dùng RC31 Preview trên cùng nền, cũng chép đè toàn bộ assets/ của bản nhỏ. Không cần áp cả hai ZIP. V32-r2 chỉ dùng đối chiếu.
- Teams → Players → CPU style cho phép thử 7 cờ riêng theo giải. Chỉ lưu cờ vừa sửa. Kiểm tra lại sau khi mở ứng dụng. Đây là xu hướng thử nghiệm, chưa xác minh tỷ lệ AI dùng từng động tác.
- Gameplay tuning có bốn gợi ý thử nghiệm ở cuối màn hình. Chọn một hoặc nhiều nhóm, bấm Save. Sút có độ chúi điều chỉnh độ bốc và hệ số xoáy. Không ép mọi cú sút thành Dipping. Tạt căng, xoáy không ép mọi lần tạt thành Edged.
- Giá trị riêng ưu tiên hơn Quick. Auto gỡ giá trị riêng. Reset toàn bộ xóa các giá trị riêng, đặt 56 hệ số Quick về ×1. Blitz và các công tắc Match Settings vẫn hoạt động độc lập. Muốn so với quỹ đạo gốc hãy tắt Blitz. Reset không xóa chỉnh sửa cầu thủ.
- Nâng cao cho tra cứu 592 trường ngoài các nhóm cũ. Các trường thử nghiệm và khớp hoạt ảnh chỉ đọc. Có thể tìm bằng tên kỹ thuật, ví dụ normal_dy.gageMax.
- Kiểm tra trạng thái cho xem số lần đối chiếu trong chu kỳ gần nhất khi bộ điều chỉnh đang chạy. APPLIED không chứng minh hiệu quả trên sân. IDLE là chưa có tác vụ, SEARCHING đang tìm bảng, PARTIAL chưa áp đủ. Nếu báo lỗi hãy ghi lại nội dung, phiên bản, thiết bị và thời điểm xảy ra.
- Đã bỏ bộ lọc xóa kỹ năng bổ sung khác kỹ năng gốc trong dữ liệu My League. Chưa xác nhận màn hình trong trận sẽ hiển thị đủ 20 mục. Bản này không khôi phục dữ liệu đã bị mất trong save cũ.
