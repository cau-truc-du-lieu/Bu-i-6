# Phân tích lỗi `FareTable` (bang_gia.py)

## 1. `last()` gọi `get` với chỉ số nào?

- Với bảng 4 mức `[12000, 10000, 9000, 8000]`, `size() = 4`, mã cũ gọi `get(self.size())`, tức là **`get(4)`**.
- Theo đặc tả, chỉ số hợp lệ là 0 đến `size() - 1` = 0..3. **Chỉ số 4 không hợp lệ**: đây là lỗi lệch một (off-by-one) khi dùng độ dài làm chỉ số phần tử cuối.
- **Sửa:** `return self.get(self.size() - 1)`. Với bảng 4 mức, lời gọi thành `get(3)` và trả về 8000.

## 2. Điều kiện trong `_check`

- Mã cũ: `if i < 0 or i > self.size(): raise ...`. Nó cho qua các chỉ số **0 ≤ i ≤ size()**, tức 0, 1, 2, 3, **4** với bảng 4 mức.
- Đặc tả chỉ cho 0 ≤ i ≤ size() − 1. **Chỉ số `i = size()` bị cho qua sai.**
- Vì sao nhận `list index out of range`: `_check(4)` không báo lỗi nên `get` chạy tiếp tới `self._data[4]`. Lúc này chính list của Python báo `IndexError: list index out of range`, chứ không phải thông báo của đặc tả. Lớp đã để lộ lỗi của cấu trúc dữ liệu bên trong ra ngoài, trái với ADT.
- **Sửa:** `if i < 0 or i >= self.size():` (tương đương `not (0 <= i < self.size())`).
- Ghi chú: với `set`, lỗi này còn nguy hiểm hơn. `set(4, x)` vượt qua `_check` rồi gọi `insert(4, x)`, nên bảng âm thầm có thêm một mức mà không có lỗi nào được báo.

## 3. `set(1, 11000)` của mã cũ

| | Trước | Sau `set(1, 11000)` (mã cũ) |
|---|---|---|
| `_data` | `[12000, 10000, 9000, 8000]` | `[12000, 11000, 10000, 9000, 8000]` |
| `size()` | 4 | **5** |

- **Thao tác gây ra:** `self._data.insert(i, value)`. Nó **chèn thêm** phần tử chứ không thay, nên 10000, 9000, 8000 bị đẩy lùi một vị trí. Vì vậy khách đi 4 km bị tính giá km thứ 4 là 9000 thay vì 8000.
- **Số tham chiếu bị dịch:** n − i = 4 − 1 = **3** (các tham chiếu tới 10000, 9000, 8000). Chi phí **O(n)**.
- **Sửa:** `self._data[i] = value`. Phép gán này thay tại chỗ, chi phí O(1), không đổi số mức.

## 4. Big-O sau khi sửa

| Thao tác | Big-O | Lý do |
|---|---|---|
| `get(i)` | O(1) | `_check` O(1) + truy cập list theo chỉ số O(1) |
| `set(i, v)` | O(1) | `_check` O(1) + gán `a[i] = v` O(1) |
| `size()` | O(1) | `len(list)` đọc độ dài đã lưu sẵn |
| `last()` | O(1) | gọi `size()` rồi `get` |

## 5. Vì sao không đọc thẳng `table._data[-1]`?

- `_data` là **chi tiết triển khai**, không thuộc đặc tả. Các nhóm khác chỉ được dựa vào các thao tác `get`, `set`, `size`, `last`.
- Nếu nhóm định giá đổi cách lưu (ví dụ đổi sang dict, mảng numpy, lưu ngược thứ tự, nạp lười từ DB, đổi tên thuộc tính), mã đọc `_data[-1]` sẽ sập hoặc **sai âm thầm**, và phải sửa ở mọi màn hình.
- `_data[-1]` đi vòng qua kiểm tra của lớp. Với bảng rỗng, nó báo `list index out of range` thay vì thông báo của đặc tả. Chỉ số âm của Python cũng là quy ước của list, không phải của ADT (đặc tả coi −1 là không hợp lệ).
- Gọi `last()` thì mọi sửa lỗi hay thay đổi được dồn về **một chỗ**, đúng tinh thần "lớp đúng đặc tả thì mọi nơi đều đúng".

## 6. Bộ dữ liệu thử

| # | Trường hợp | Thao tác | Kết quả mong đợi |
|---|---|---|---|
| 1 | Bảng 1 mức | `t = FareTable([15000])`; `t.size()`, `t.get(0)`, `t.last()` | `1`, `15000`, `15000` |
| 2 | Chỉ số bằng `size()` | bảng 4 mức; `t.get(4)`, `t.set(4, 7000)` | Cả hai báo `IndexError: Chỉ số ngoài phạm vi bảng giá`; `size()` vẫn là 4 |
| 3 | Chỉ số âm | bảng 4 mức; `t.get(-1)`, `t.set(-1, 7000)` | Cả hai báo `IndexError: Chỉ số ngoài phạm vi bảng giá`; bảng không đổi |
| 4 | Sửa giá mức cuối | bảng 4 mức; `t.set(3, 7500)` | Bảng `[12000, 10000, 9000, 7500]`, `size() = 4`, `last() = 7500` |

Bốn trường hợp này nằm trong `test_bang_gia.py`.
