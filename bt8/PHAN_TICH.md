# Phân tích lỗi công cụ ước lượng chi phí hàng đơn (`chi_phi.py`)

## 1. Vẽ tham chiếu phải dịch trên `["A", "B", "C", "D", "E", "F"]` (n = 6)

```
chỉ số:        0   1   2   3   4   5
ban đầu:      [A] [B] [C] [D] [E] [F]
```

**`pop(0)`**: lấy A ra, 5 phần tử phía sau dồn trái một ô.

```
trước:        [A] [B] [C] [D] [E] [F]
                   ←   ←   ←   ←   ←      B,C,D,E,F dịch trái
sau:          [B] [C] [D] [E] [F]
```
→ dịch **5** = n − i − 1 = 6 − 0 − 1. Mã cũ trả `n - i` = **6** (thừa 1).

**`pop(5)`**: lấy F ra, phía sau không còn phần tử nào.

```
trước:        [A] [B] [C] [D] [E] [F]
sau:          [A] [B] [C] [D] [E]           không ai dịch
```
→ dịch **0** = 6 − 5 − 1. Mã cũ trả `n - i` = **1**.

**`insert(0, x)`**: cả 6 phần tử dồn phải để lấy chỗ cho x ở đầu.

```
trước:        [A] [B] [C] [D] [E] [F]
                →   →   →   →   →   →      A..F dịch phải
sau:      [x] [A] [B] [C] [D] [E] [F]
```
→ dịch **6** = n − i = 6 − 0. Mã cũ trả `n - i - 1` = **5** (thiếu 1).

**`insert(6, x)`**: chèn vào cuối, giống `append`.

```
sau:          [A] [B] [C] [D] [E] [F] [x]   không ai dịch
```
→ dịch **0** = 6 − 6. Mã cũ trả `n - i - 1` = **−1**.

**Kết luận:** mã cũ **đảo ngược hai công thức**: `pop` dùng `n − i` (đúng phải là `n − i − 1`),
`insert` dùng `n − i − 1` (đúng phải là `n − i`). Vì vậy kết quả lệch đúng 1 ở mọi trường hợp chỉ số dương.

## 2. `pop(-1)` bị tính thế nào?

Mã cũ không đổi chỉ số âm mà thế thẳng vào công thức: `n - i = 6 - (-1) = 7`. Con số 7 còn lớn hơn
số phần tử của list, nên vô lý.

Trước khi áp công thức, phải đổi `-1` thành `-1 + n = 5` (phần tử cuối). Khi đó
`pop(5)` dịch `6 − 5 − 1 = 0`, đúng với việc `pop(-1)` tương đương `pop()`.

Tương tự, `insert(-2, x)` trên 6 phần tử phải đổi thành `insert(4, x)`, dịch `6 − 4 = 2`
(mã cũ ra `6 − (−2) − 1 = 7`).

## 3. Vì sao `insert(99, x)` ra số âm?

Mã cũ có kẹp `i = n = 6` nhưng sau đó dùng công thức sai `n − i − 1 = 6 − 6 − 1 = −1`.
Mã cũ cũng **không kẹp chiều âm**: `insert(-100, x)` sẽ ra `6 + 100 − 1 = 105`.

Cách đúng là đổi chỉ số âm (`i += n`), kẹp vào `[0, n]` rồi mới áp `n − i`:
`insert(99, x)` → i = 6 → dịch **0** (giống `append`).

## 4. Vì sao `queue_cost` lớn gần gấp đôi?

Mã cũ tính `k * shift_cost("pop", n, 0)`, tức coi **mọi lần** `pop(0)` đều diễn ra trên hàng dài n
(lại còn dùng công thức sai `n` thay vì `n − 1`). Thực tế hàng ngắn đi một người sau mỗi lần phục vụ:

| lần t | độ dài hàng | số tham chiếu dịch |
|------:|------------:|-------------------:|
| 0 | n | n − 1 |
| 1 | n − 1 | n − 2 |
| … | … | … |
| n − 1 | 1 | 0 |

Tổng đúng là một **cấp số cộng giảm dần** (diện tích một tam giác), còn mã cũ tính diện tích cả
**hình chữ nhật** k × n, nên lớn gần gấp đôi.

Công thức tổng quát (với k đã kẹp về `min(k, n)`):

```
S(n, k) = Σ_{t=0}^{k-1} (n − t − 1) = k(n − 1) − k(k − 1)/2
```

Khi **k = n**:

```
S(n, n) = 0 + 1 + … + (n − 1) = n(n − 1) / 2
```

Kiểm tra: n = 5, k = 3 → 3·4 − 3 = **9** (mã cũ 15). n = 200 000 → 200000·199999/2 = **19 999 900 000**
(mã cũ 40 000 000 000, gấp ≈ 2 lần).

## 5. So sánh hai cách phục vụ hàng 200 000 người

| Cách | Số tham chiếu phải dịch | Big-O |
|---|---|---|
| Phục vụ bằng `pop(0)` liên tục | n(n − 1)/2 = **19 999 900 000** | **O(n²)** |
| Đảo hàng một lần (`reverse()`), rồi phục vụ bằng `pop()` | `reverse()` đụng tới mỗi tham chiếu một lần (n/2 = 100 000 lần hoán đổi, tức 200 000 tham chiếu được ghi lại); n lần `pop()` dịch **0** → tổng cỡ **200 000** | **O(n)** |

Cách thứ hai ít hơn khoảng **100 000 lần**. Vì vậy nhóm **không cần mua thêm máy chủ**: chỉ cần đổi
cách lấy đơn (đảo một lần rồi `pop()`, hoặc dùng `collections.deque` với `popleft()` O(1)).

## 6. Bộ dữ liệu thử biên

| # | Trường hợp | Lời gọi | Kết quả mong đợi |
|---|---|---|---|
| 1 | List rỗng | `shift_cost("pop", 0, 0)` | `ValueError("chỉ số không hợp lệ")` |
|   |  | `shift_cost("insert", 0, 0)` | `0` |
|   |  | `queue_cost(0, 3)` | `0` |
| 2 | Chỉ số −n | `shift_cost("pop", 6, -6)` (tức `pop(0)`) | `5` |
|   |  | `shift_cost("insert", 6, -6)` (tức `insert(0, x)`) | `6` |
|   |  | `shift_cost("pop", 6, -7)` (vượt −n) | `ValueError("chỉ số không hợp lệ")` |
| 3 | `insert` với chỉ số rất âm | `shift_cost("insert", 6, -100)` → kẹp về 0 | `6` |
| 4 | k lớn hơn n | `queue_cost(5, 99)` → chỉ phục vụ 5 người | `10` (= 5·4/2) |

Tất cả các trường hợp trên đã được đưa vào `test_chi_phi.py` (4 test, `pytest -q` → `4 passed`).
