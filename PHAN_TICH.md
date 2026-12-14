# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

### Bảng Input / Output theo từng chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem tin nhắn** | Chọn `"1"` (`str`), không nhập thêm | `Tin nhắn: <nội dung>` (nếu chưa có từ nào: `Tin nhắn: (trống)`) | Không có lỗi; nếu tin nhắn trống hiển thị `Tin nhắn: (trống)` (Bẫy 3). |
| **2. Gõ một từ** | Chọn `"2"` (`str`), sau đó nhập `text` (`str`: sau khi `strip()` dài 1–20 ký tự, không chứa khoảng trắng) | `Tin nhắn: <nội dung>` (đồng thời xóa sạch `redo_stack` — Bẫy 2) | Từ trống (`""`), chỉ có khoảng trắng (`"   "`), có khoảng trắng ở giữa (`"hai từ"`), hoặc dài > 20 ký tự (Bẫy 5): `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| **3. Xóa từ cuối** | Chọn `"3"` (`str`), không nhập thêm | `Đã xóa "<từ>". Tin nhắn: <nội dung>` (đồng thời xóa sạch `redo_stack` — Bẫy 2) | Tin nhắn đang trống (Bẫy 5): `Lỗi: Tin nhắn đang trống` |
| **4. Hoàn tác** | Chọn `"4"` (`str`), không nhập thêm | `Đã hoàn tác (<loại> "<từ>"). Tin nhắn: <nội dung>` (Bẫy 1: nếu `<loại>` là `xóa`, từ bị xóa quay lại cuối tin nhắn; Bẫy 3: nếu hoàn tác hết, nội dung là `(trống)`) | Ngăn xếp hoàn tác rỗng (Bẫy 3): `Lỗi: Không có thao tác để hoàn tác` |
| **5. Làm lại** | Chọn `"5"` (`str`), không nhập thêm | `Đã làm lại (<loại> "<từ>"). Tin nhắn: <nội dung>` | Ngăn xếp làm lại rỗng hoặc đã bị xóa sạch sau thao tác gõ/xóa mới (Bẫy 2): `Lỗi: Không có thao tác để làm lại` |
| **6. Thoát** | Chọn `"6"` (`str`), không nhập thêm | `Đã lưu bản nháp. Tạm biệt!` và kết thúc chương trình | Không có lỗi. |
| **Chọn menu sai** | Chuỗi bất kỳ khác `"1"`–`"6"` (`str`, ví dụ `"x"`, `"0"`, `""`) | *(không thực hiện nghiệp vụ)* | Bẫy 5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` (chương trình không dừng, quay lại menu). |

### Xử lý các bẫy dữ liệu (Edge Cases)

- **Bẫy 1 — Hoàn tác một lần xóa:** Mỗi thao tác xóa lưu cặp `("xóa", từ)` vào `undo_stack`. Khi hoàn tác, chương trình đọc `("xóa", từ)` và gọi `draft.words.append(từ)` để khôi phục đúng từ đã xóa về cuối tin nhắn, rồi đẩy `("xóa", từ)` sang `redo_stack`.
- **Bẫy 2 — Thao tác mới sau khi hoàn tác:** Cả `type_word` và `delete_word` sau khi thực hiện thành công đều xóa sạch `redo_stack`. Do đó nếu người dùng chọn Làm lại ngay sau đó, `redo_stack` rỗng và báo `Lỗi: Không có thao tác để làm lại`.
- **Bẫy 3 — Hoàn tác hết:** Khi hoàn tác hết mọi từ, `draft.words` rỗng nên `draft.text()` trả về `"(trống)"`. Gọi `undo` thêm một lần nữa khi `undo_stack.is_empty()` sẽ báo `Lỗi: Không có thao tác để hoàn tác`.
- **Bẫy 4 — `peek` không lấy ra:** Trong `ArrayStack`, `peek()` chỉ trả về `self._items[-1]` mà không gọi `pop()`, nên gọi `peek()` hai lần liên tiếp trả về cùng phần tử và `size()` không đổi. Cả `pop()` và `peek()` khi rỗng đều ném `IndexError("ngăn xếp rỗng")`.
- **Bẫy 5 — Nhập sai:** Từ trống, có khoảng trắng, dài > 20 ký tự; xóa khi trống; hoặc chọn menu sai đều được kiểm tra và xử lý bằng ngoại lệ `ValueError` / nhánh `else`, in thông báo lỗi rõ ràng mà không làm dừng chương trình.

## 2. Luồng chương trình

### Mã giả luồng chính (`main.py`)

```text
BẮT ĐẦU main():
    Tạo draft = Draft()
    Với mỗi từ trong ["Chào", "anh", "Hùng"]:
        Gọi type_word(draft, từ)

    LẶP VÔ HẠN:
        Gọi show_menu()
        Đọc choice = input("Chọn chức năng (1-6): ").strip()

        THỬ:
            NẾU choice == "1":
                In "Tin nhắn: " + draft.text()
            NGƯỢC LẠI NẾU choice == "2":
                Đọc raw_word = input("Từ: ")
                Gọi type_word(draft, raw_word)
                In "Tin nhắn: " + draft.text()
            NGƯỢC LẠI NẾU choice == "3":
                deleted_word = delete_word(draft)
                In 'Đã xóa "' + deleted_word + '". Tin nhắn: ' + draft.text()
            NGƯỢC LẠI NẾU choice == "4":
                (action_type, word) = undo(draft)
                In 'Đã hoàn tác (' + action_type + ' "' + word + '"). Tin nhắn: ' + draft.text()
            NGƯỢC LẠI NẾU choice == "5":
                (action_type, word) = redo(draft)
                In 'Đã làm lại (' + action_type + ' "' + word + '"). Tin nhắn: ' + draft.text()
            NGƯỢC LẠI NẾU choice == "6":
                In "Đã lưu bản nháp. Tạm biệt!"
                THOÁT VÒNG LẶP
            NGƯỢC LẠI:
                In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
        BẮT LỖI ValueError as error:
            In "Lỗi: " + str(error)
        BẮT LỖI EOFError hoặc KeyboardInterrupt:
            THOÁT VÒNG LẶP
KẾT THÚC
```

### Tóm tắt luồng các hàm nghiệp vụ (`soan_tin.py`)

1. **`type_word(draft, text)`**: Cắt khoảng trắng hai đầu (`strip()`). Nếu độ dài `< 1`, `> 20` hoặc có ký tự khoảng trắng bên trong thì ném `ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")`. Ngược lại: thêm từ vào `draft.words`, đẩy `("gõ", từ)` vào `undo_stack`, xóa sạch `redo_stack`, trả về từ.
2. **`delete_word(draft)`**: Nếu `draft.words` rỗng thì ném `ValueError("Tin nhắn đang trống")`. Ngược lại: lấy từ cuối bằng `draft.words.pop()`, đẩy `("xóa", từ)` vào `undo_stack`, xóa sạch `redo_stack`, trả về từ.
3. **`undo(draft)`**: Nếu `undo_stack` rỗng thì ném `ValueError("Không có thao tác để hoàn tác")`. Ngược lại: `pop()` thao tác `(loại, từ)` từ `undo_stack`; nếu `loại == "gõ"` thì `draft.words.pop()`, nếu `loại == "xóa"` thì `draft.words.append(từ)`; đẩy `(loại, từ)` vào `redo_stack`; trả về thao tác.
4. **`redo(draft)`**: Nếu `redo_stack` rỗng thì ném `ValueError("Không có thao tác để làm lại")`. Ngược lại: `pop()` thao tác `(loại, từ)` từ `redo_stack`; nếu `loại == "gõ"` thì `draft.words.append(từ)`, nếu `loại == "xóa"` thì `draft.words.pop()`; đẩy `(loại, từ)` vào `undo_stack`; trả về thao tác.

## 3. Hai ngăn xếp sau từng thao tác

### Diễn biến theo màn hình mẫu của đề bài

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| **Khởi tạo** (gõ `"Chào"`, `"anh"`, `"Hùng"`) | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| **Chọn 1** — Xem tin nhắn | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| **Chọn 3** — Xóa từ cuối (`"Hùng"`) | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[]` |
| **Chọn 2** — Gõ từ `"Lan"` | `Chào anh Lan` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "Lan")]` | `[]` |
| **Chọn 4** — Hoàn tác (`gõ "Lan"`) | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |

### Minh họa tiếp nối cho Bẫy 1 và Bẫy 2

| Thao tác tiếp theo | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| **Chọn 4** — Hoàn tác (`xóa "Hùng"`, Bẫy 1) | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[("gõ", "Lan"), ("xóa", "Hùng")]` |
| **Chọn 5** — Làm lại (`xóa "Hùng"`) | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| **Chọn 2** — Gõ từ `"ơi"` (Bẫy 2: xóa sạch làm lại) | `Chào anh ơi` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "ơi")]` | `[]` |
| **Chọn 5** — Làm lại (Bẫy 2: báo lỗi) | `Chào anh ơi` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "ơi")]` | `[]` |

## 4. Đỉnh ở cuối hay ở đầu list

Trong Python, kiểu `list` được cài đặt bên dưới bằng **mảng động (dynamic array)** lưu các tham chiếu phần tử liên tiếp trong bộ nhớ. Vị trí chọn làm đỉnh ngăn xếp quyết định trực tiếp độ phức tạp thời gian của `push` và `pop`:

| Thao tác | Đỉnh ở **cuối** list (`append` / `pop()`) | Đỉnh ở **đầu** list (`insert(0, x)` / `pop(0)`) |
|---|---|---|
| `push(value)` | **$O(1)$ trung bình** (amortized) | **$O(n)$** |
| `pop()` | **$O(1)$** | **$O(n)$** |
| `peek()` | $O(1)$ (`_items[-1]`) | $O(1)$ (`_items[0]`) |

### Lý do đỉnh ngăn xếp nên đặt ở cuối list

1. **Khi đỉnh ở cuối list:**
   - `append(value)` chỉ ghi phần tử vào ô trống tiếp theo ở cuối mảng, không cần dịch chuyển bất kỳ phần tử nào nên đạt $O(1)$ trung bình (chỉ khi mảng đầy mới cần cấp phát vùng nhớ mới lớn hơn và sao chép, phân bổ đều qua nhiều lần thêm vẫn là $O(1)$).
   - `pop()` chỉ giảm độ dài danh sách ở cuối đi 1 và trả về phần tử cuối cùng, luôn đạt $O(1)$.
2. **Khi đỉnh ở đầu list:**
   - `insert(0, value)` phải dịch chuyển toàn bộ $n$ phần tử hiện có sang phải 1 vị trí để chừa ô chỉ số `0`, mất $O(n)$.
   - `pop(0)` sau khi lấy phần tử đầu phải kéo toàn bộ $n - 1$ phần tử còn lại sang trái 1 vị trí để lấp chỗ trống, cũng mất $O(n)$.
3. **Hệ quả thực tế:** Nếu người dùng thực hiện $m$ thao tác gõ/xóa/hoàn tác liên tiếp, đặt đỉnh ở cuối chỉ tốn tổng thời gian $O(m)$, trong khi đặt đỉnh ở đầu sẽ tốn tới $O(m^2)$. Vì vậy, **đặt đỉnh ngăn xếp ở cuối list là lựa chọn đúng và tối ưu**.
