"""Nghiệp vụ soạn tin nhắn có hoàn tác, làm lại trên ứng dụng Zalo.

Tin nhắn nháp là list các từ. Mỗi thao tác ("gõ", từ) hoặc ("xóa", từ) được đẩy vào ngăn xếp hoàn tác;
hoàn tác chuyển thao tác sang ngăn xếp làm lại. Ngăn xếp cài bằng list (ArrayStack), thêm, lấy ở cuối list.
"""


class ArrayStack:
    """Ngăn xếp cài bằng list _items: đỉnh là phần tử cuối list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        """Đặt value lên đỉnh."""
        # Thêm phần tử vào cuối list (đỉnh ngăn xếp) với độ phức tạp O(1) trung bình
        self._items.append(value)

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        # Lấy và xóa phần tử ở cuối list với độ phức tạp O(1)
        return self._items.pop()

    def peek(self):
        """Trả về phần tử ở đỉnh, không lấy ra; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        # Truy cập phần tử cuối mà không làm thay đổi list
        return self._items[-1]

    def is_empty(self):
        """True nếu ngăn xếp không có phần tử."""
        return len(self._items) == 0

    def size(self):
        """Số phần tử."""
        return len(self._items)


class Draft:
    """Có sẵn. Tin nhắn nháp: words, ngăn xếp hoàn tác undo_stack, ngăn xếp làm lại redo_stack."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        """Có sẵn. Nội dung tin nhắn, "(trống)" nếu chưa có từ nào."""
        return " ".join(self.words) if self.words else "(trống)"


def _clear_stack(stack):
    """Xóa sạch toàn bộ phần tử trong một ngăn xếp."""
    while not stack.is_empty():
        stack.pop()


def type_word(draft, text):
    """Gõ thêm một từ vào cuối: bỏ khoảng trắng hai đầu, 1 đến 20 ký tự, không chứa khoảng trắng; sai báo
    ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự"). Ghi ("gõ", từ) vào ngăn xếp hoàn tác, xóa sạch ngăn xếp làm lại. Trả về từ."""
    # Loại bỏ khoảng trắng ở hai đầu chuỗi nhập vào
    cleaned_word = text.strip()
    # Kiểm tra độ dài hợp lệ (1-20 ký tự) và không chứa ký tự khoảng trắng bên trong
    if len(cleaned_word) < 1 or len(cleaned_word) > 20 or any(ch.isspace() for ch in cleaned_word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    # Thêm từ vào cuối tin nhắn và lưu thao tác vào ngăn xếp hoàn tác
    draft.words.append(cleaned_word)
    draft.undo_stack.push(("gõ", cleaned_word))
    # Mọi thao tác gõ mới đều làm mất lịch sử chờ làm lại
    _clear_stack(draft.redo_stack)
    return cleaned_word


def delete_word(draft):
    """Xóa từ cuối; tin nhắn trống báo ValueError("Tin nhắn đang trống"). Ghi ("xóa", từ), xóa sạch ngăn xếp làm lại. Trả về từ."""
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    # Xóa từ cuối cùng của tin nhắn và lưu thao tác vào ngăn xếp hoàn tác
    deleted_word = draft.words.pop()
    draft.undo_stack.push(("xóa", deleted_word))
    # Mọi thao tác xóa mới đều làm mất lịch sử chờ làm lại
    _clear_stack(draft.redo_stack)
    return deleted_word


def undo(draft):
    """Hoàn tác thao tác gần nhất (gõ thì bỏ từ cuối, xóa thì thêm lại từ), chuyển thao tác sang ngăn xếp làm lại.
    Không còn báo ValueError("Không có thao tác để hoàn tác"). Trả về thao tác."""
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")

    # Lấy thao tác gần nhất từ đỉnh ngăn xếp hoàn tác
    action = draft.undo_stack.pop()
    action_type, word = action

    # Đảo ngược hiệu ứng của thao tác vừa lấy ra
    if action_type == "gõ":
        draft.words.pop()
    elif action_type == "xóa":
        draft.words.append(word)

    # Chuyển thao tác vừa hoàn tác sang ngăn xếp làm lại
    draft.redo_stack.push(action)
    return action


def redo(draft):
    """Làm lại thao tác vừa hoàn tác, chuyển nó về ngăn xếp hoàn tác. Không còn báo ValueError("Không có thao tác để làm lại").
    Trả về thao tác."""
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")

    # Lấy thao tác vừa hoàn tác từ đỉnh ngăn xếp làm lại
    action = draft.redo_stack.pop()
    action_type, word = action

    # Áp dụng lại hiệu ứng của thao tác
    if action_type == "gõ":
        draft.words.append(word)
    elif action_type == "xóa":
        draft.words.pop()

    # Chuyển thao tác trở lại ngăn xếp hoàn tác
    draft.undo_stack.push(action)
    return action
