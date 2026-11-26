# Lab W10 - Smart Home Mini

- Họ và tên: Đào Quý Sang
- MSSV: 202418977
- Chủ đề: Design Pattern - Factory, Singleton, Facade

Ứng dụng Console mô phỏng ngôi nhà thông minh với ba thiết bị: đèn (`SmartLight`), quạt (`SmartFan`) và cửa (`SmartDoor`).

## Cách chạy

```
python main_full.py
```

- `main.py`: mã khung (các hàm để trống).
- `main_full.py`: mã hoàn thiện, kèm kiểm thử T1-T5 và phần mở rộng.

## Vị trí sử dụng từng pattern

| Pattern | Thành phần | Dùng để |
|---|---|---|
| Factory | `DeviceFactory.create(type_name, name)` | Tạo `SmartLight`, `SmartFan`, `SmartDoor` theo chuỗi loại (không phân biệt hoa thường); loại lạ báo `ValueError`. |
| Singleton | `HomeConfiguration.instance()` | Giữ cấu hình ngôi nhà dùng chung (`home_name`, `night_light_level`). |
| Facade | `SmartHomeFacade` | Cung cấp `go_to_work()` và `go_to_sleep()` cho nhóm thiết bị. |

`IDevice` (bật/tắt) và `ILockable` (khóa/mở khóa) được tách riêng: chỉ `SmartDoor` thực thi cả hai.

## Lợi ích đạt được

- **Factory:** client chỉ biết `IDevice`, không gọi constructor từng thiết bị; thêm loại mới chỉ cần một lớp và một dòng trong bảng `_types`.
- **Singleton:** mọi nơi dùng cùng một cấu hình, đổi một chỗ thì nơi khác thấy ngay; an toàn khi nhiều luồng cùng gọi lần đầu.
- **Facade:** client gọi một hàm cho một chế độ, không phải gọi từng thiết bị đúng thứ tự; vẫn có thể điều khiển riêng từng thiết bị khi cần.

## Một hạn chế của thiết kế

`SmartHomeFacade.go_to_sleep()` gọi thẳng `HomeConfiguration.instance()` nên phụ thuộc cứng vào Singleton: khó thay cấu hình giả khi kiểm thử và dễ bị ảnh hưởng giữa các test. Truyền cấu hình qua constructor (kiểu Dependency Injection) sẽ tốt hơn.

## Kiểm thử

| Mã | Tình huống | Kết quả mong đợi |
|---|---|---|
| T1 | Tạo light, fan, door | Factory trả đúng kiểu đối tượng |
| T2 | Tạo loại camera chưa hỗ trợ | `ValueError` |
| T3 | Lấy `HomeConfiguration.instance()` hai lần | Hai biến cùng một đối tượng |
| T4 | Gọi `go_to_work()` | Đèn tắt, quạt tắt, cửa khóa |
| T5 | Gọi `go_to_sleep()` | Quạt tắt, cửa khóa, đèn bật, hiện mức sáng |

## Trả lời câu hỏi (Phần G)

1. **Factory đang che giấu quyết định thiết kế nào?** Quyết định dùng lớp cụ thể nào và khởi tạo ra sao; client chỉ biết `IDevice`.
2. **Singleton bảo đảm điều gì, nhưng tạo ra rủi ro nào?** Bảo đảm chỉ có một thể hiện và có điểm truy cập chung. Rủi ro là trạng thái toàn cục, phụ thuộc ngầm, khó kiểm thử.
3. **Facade khác Factory ở mục đích chính như thế nào?** Factory quyết định tạo đối tượng nào (nhóm khởi tạo). Facade làm đơn giản cách dùng một nhóm đối tượng đã có (nhóm cấu trúc).
4. **Nếu bỏ `SmartHomeFacade`, client phải biết thêm những chi tiết nào?** Thiết bị nào cần tắt, bật hoặc khóa trong từng chế độ và đúng thứ tự, thiết bị nào khóa được (`ILockable`), và tự đọc mức sáng từ `HomeConfiguration` rồi thông báo.
