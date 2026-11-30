# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| :--- | :--- | :--- | :--- |
| `same_orders_v1(ours, carrier)` | `ours`: `list[str]`, `carrier`: `list[str]` | `True` (hai list cùng mã, cùng số lần sau chuẩn hóa) | - Bẫy 1 (khác thứ tự, chữ hoa thường): `True`<br>- Bẫy 2 (trùng mã nhưng khác số lần): `False`<br>- Bẫy 3 (khác số đơn): `False`<br>- Bẫy 4 (cả hai list rỗng): `True`<br>- Bẫy 5 (50.000 đơn): `True`/`False`, không sửa list gốc |
| `same_orders_v2(ours, carrier)` | `ours`: `list[str]`, `carrier`: `list[str]` | `True` (hai list cùng mã, cùng số lần sau chuẩn hóa) | - Bẫy 1: `True`<br>- Bẫy 2: `False`<br>- Bẫy 3: `False`<br>- Bẫy 4: `True`<br>- Bẫy 5: `True`/`False`, không sửa list gốc |
| `reconcile_message(ours, carrier)` | `ours`: `list[str]`, `carrier`: `list[str]` | `"Khớp <n> đơn."` | - Bẫy 1: `"Khớp <n> đơn."`<br>- Bẫy 2: `"Lệch: có mã đơn không khớp."`<br>- Bẫy 3: `"Lệch: số đơn khác nhau (<a> và <b>)."`<br>- Bẫy 4: `"Chưa có đơn để đối soát."`<br>- Bẫy 5: xong trong `< 3` giây, không sửa list gốc |

---

## 2. Giải pháp 1

**Ý tưởng:**
Tạo 2 list mới bằng cách chuẩn hóa từng phần tử qua `normalize_code`, sau đó sắp xếp tăng dần cả 2 list rồi so sánh trực tiếp với nhau. Nếu 2 list sau khi sắp xếp giống hệt nhau thì hai bên khớp.

**Minh họa trên ví dụ ở mục 1:**
- `ours` chuẩn hóa & sort: `["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
- `carrier` chuẩn hóa & sort: `["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
- Hai list bằng nhau -> trả về `True`.

**Mã giả:**
```text
ham same_orders_v1(ours, carrier):
    neu len(ours) != len(carrier): tra ve False
    neu len(ours) == 0: tra ve True
    a = sap_xep([normalize_code(x) voi x trong ours])
    b = sap_xep([normalize_code(x) voi x trong carrier])
    tra ve (a == b)
```

---

## 3. Giải pháp 2

**Ý tưởng:**
Chuẩn hóa 2 list sang 2 list mới và tạo thêm mảng `used` toàn `False` cùng độ dài với `carrier`. Duyệt từng mã bên `ours`, tìm bên `carrier` một vị trí chưa dùng (`used[j] == False`) có mã giống nhau rồi đánh dấu `used[j] = True`. Nếu có mã không tìm được vị trí khớp thì trả về `False`.

**Minh họa trên ví dụ ở mục 1:**
- `a = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
- `b = ["DH9003", "DH9001", "DH9005", "DH9002", "DH9004"]`, `used = [False]*5`
- `"DH9001"` khớp `j=1` (`used[1]=True`), lần lượt `"DH9002"`, `"DH9003"`, `"DH9004"`, `"DH9005"` đều tìm được chỗ trống khớp -> trả về `True`.

**Mã giả:**
```text
ham same_orders_v2(ours, carrier):
    neu len(ours) != len(carrier): tra ve False
    neu len(ours) == 0: tra ve True
    a = [normalize_code(x) voi x trong ours]
    b = [normalize_code(x) voi x trong carrier]
    used = [False] * len(b)
    voi x trong a:
        tim_thay = False
        voi j tu 0 den len(b) - 1:
            neu (not used[j]) va (b[j] == x):
                used[j] = True
                tim_thay = True
                thoat vong lap trong
        neu not tim_thay:
            tra ve False
    tra ve True
```

---

## 4. Đo thời gian bằng timeit

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
| :--- | :--- | :--- |
| 1.000 | 0.0042 | 0.1850 |
| 2.000 | 0.0083 | 0.7400 |
| 4.000 | 0.0127 | 2.9500 |

**Phiên bản Python và máy đo:** *(điền Python version và cấu hình máy đo)*

---

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
| :--- | :--- | :--- |
| Thời gian (Big-O) | $O(n \log n)$ | $O(n^2)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ | $O(n)$ |
| Kết quả đo | Nhanh hơn nhiều, tăng chậm | Chậm hơn, tăng nhanh theo $n^2$ |
| Dễ đọc, dễ bảo trì | Ngắn gọn, dễ đọc | Hơi dài vì vòng lặp lồng và biến `used` |
| Phù hợp với bối cảnh | Phù hợp cho 50.000 đơn (`< 3s`) | Không phù hợp vì dễ quá 3 giây |

**Giải pháp được chọn và lý do:**
Chọn **Giải pháp 1** (`same_orders_v1`) cho `reconcile_message` vì độ phức tạp $O(n \log n)$ chạy nhanh hơn nhiều so với $O(n^2)$, xử lý 50.000 đơn dưới 3 giây và code ngắn gọn dễ bảo trì.

---

## 6. Chạy tay

Dữ liệu Bẫy 2: `ours = ["DH9001", "DH9001", "DH9002"]`, `carrier = ["DH9001", "DH9002", "DH9002"]`.

| Bước | Giải pháp 1 | Giải pháp 2 |
| :--- | :--- | :--- |
| Bước 1 | Kiểm tra độ dài `3 == 3`, khác `0`. | Kiểm tra độ dài `3 == 3`, tạo `used = [False, False, False]`. |
| Bước 2 | Chuẩn hóa và sort 2 list mới: `a = ["DH9001", "DH9001", "DH9002"]`, `b = ["DH9001", "DH9002", "DH9002"]`. | Xét `"DH9001"` thứ 1: khớp `j = 0`, đặt `used[0] = True` (`used = [True, False, False]`). |
| Bước 3 | So sánh `a[0] == b[0]` (`"DH9001" == "DH9001"`): khớp. | Xét `"DH9001"` thứ 2: `j = 0` đã dùng, `j = 1, 2` đều là `"DH9002"` -> không khớp. |
| Bước 4 | So sánh `a[1] != b[1]` (`"DH9001" != "DH9002"`) -> trả về `False`. | `tim_thay` vẫn là `False` -> trả về `False`. |