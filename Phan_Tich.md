Phân tích và thiết kế: gợi ý combo GrabFood

1. Input / Output
- Chức năng 1 : Xem thực đơn
Dữ liệu nhập (kiểu) : Không có
Kết quả in ra khi hợp lệ : Mã món, tên món và giá
Thông báo trong các bẫy : Thực đơn trống

- Chức năng 2: Gợi ý combo sát ngân sách
Dữ liệu nhập (kiểu): Ngân sách (int)
Kết quả in ra khi hợp lệ: Tổng giá, số món và tên các món trong combo tốt nhất
Thông báo trong các bẫy: Không có món nào vừa ngân sách hoặc ngân sách không hợp lệ

- Chức năng 3: Đếm số combo
Dữ liệu nhập (kiểu): Giải pháp (str), ngân sách (int)
Kết quả in ra khi hợp lệ: Số combo không vượt ngân sách
Thông báo trong các bẫy: Lựa chọn không hợp lệ, ngân sách không hợp lệ hoặc có 0 combo

- Chức năng 4: Đo so sánh hai giải pháp
Dữ liệu nhập (kiểu): Số món 16, 18, 20 và ngân sách 150000 có sẵn
Kết quả in ra khi hợp lệ: Thời gian chạy của hai giải pháp (ms)
Thông báo trong các bẫy: Không có dữ liệu nhập

- Chức năng 5: Thoát
Dữ liệu nhập (kiểu): Lựa chọn 5 (str)
Kết quả in ra khi hợp lệ: Chúc ngon miệng!
Thông báo trong các bẫy: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5

2. Luồng chương trình
- Khởi tạo thực đơn
- Hiển thị menu chính
- Nhập và kiểm tra lựa chọn
- Kiểm tra dữ liệu đầu vào
- Gọi hàm xử lý tương ứng
- In kết quả hoặc thông báo lỗi
- Quay lại menu cho đến khi chọn 5

3. Hai giải pháp đếm combo
- Giải pháp 1 (cây lời gọi với 3 món) : 
Đệ quy chọn hoặc không chọn từng món
Xét 8 tập: rỗng, A, B, C, AB, AC, BC, ABC
Chỉ đếm tập không rỗng và không vượt ngân sách
Với n món xét 2^n tập
Big-O: O(2^n)

-  Giải pháp 2 (nhánh được bỏ qua, vì sao vẫn đúng) : 
Đệ quy kết hợp ghi nhớ kết quả
Bỏ nhánh chọn món vượt ngân sách
Không tính lại trạng thái đã lưu
Vẫn đúng vì giá các món đều dương và trạng thái giống nhau cho cùng kết quả

4. So sánh
- Tiêu chí : Tốc độ (số đo)
Giải pháp 1	: Chậm, thời gian tăng nhanh
Giải pháp 2 : Nhanh, thời gian tăng ít

- Tiêu chí : Bộ nhớ phụ
Giải pháp 1	: O(n)
Giải pháp 2 : O(n x B) với B là ngân sách

- Tiêu chí : Độ sâu đệ quy
Giải pháp 1	: O(n)
Giải pháp 2 : O(n)

- Tiêu chí : Độ dễ đọc
Giải pháp 1	: Đơn giản
Giải pháp 2 : Phức tạp hơn

- Tiêu chí : Phù hợp thực đơn 40 món
Giải pháp 1	: Không phù hợp
Giải pháp 2 : Phù hợp, chạy dưới 1 giây
	
- Phiên bản Python, máy đo: Python 3.13.14, Windows 11

- Số món : 16
Giải pháp 1 (ms) : 10.936
Giải pháp 2 (ms) : 0.146

- Số món : 18
Giải pháp 1 (ms) : 40.070
Giải pháp 2 (ms) : 0.167

- Số món : 20
Giải pháp 1 (ms) : 145.031
Giải pháp 2 (ms) : 0.185
		
- Lựa chọn và lý do: Chọn giải pháp 2 vì chính xác, nhanh hơn khoảng 784 lần với 20 món và phù hợp thực đơn lớn