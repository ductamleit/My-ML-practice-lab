import numpy as np

# ==========================================
# BÀI 1: NUMPY ARRAY - BASIC OPERATIONS
# ==========================================

# Tạo một NumPy array 2 chiều (2D array).
# Mỗi hàng (row) đại diện cho một sinh viên.
# Mỗi cột (column) đại diện cho một môn học.
scores = np.array([
    [8.5, 7.0, 9.0],
    [6.0, 8.0, 7.5],
    [9.0, 9.5, 8.5],
    [5.5, 6.0, 7.0],
    [7.5, 8.5, 8.0]
])
# print(scores)

def bai1():
    # Kiểm tra các thuộc tính cơ bản của NumPy array.
    # shape: Trả về kích thước của array theo từng chiều (rows, columns).
    # ndim: Số chiều của array (1D, 2D, 3D...).
    # size: Tổng số phần tử trong array.
    # dtype: Kiểu dữ liệu của các phần tử trong array.
    print(f"Size of the table is: {scores.shape}")
    print(f"Number of dimensions: {scores.ndim}")
    print(f"Number of elements in the table is: {scores.size}")
    print(f"Element in the array are: {scores.dtype}")

    # ----- STATISTICAL OPERATIONS -----

    # 1. Tính điểm trung bình của toàn bộ dữ liệu.
    # 2. Tính điểm trung bình của từng sinh viên.
    # 3. Tính điểm trung bình của từng môn học.
    # 4. Tìm điểm cao nhất và thấp nhất trong toàn bộ dữ liệu.

    # np.mean(): Tính giá trị trung bình.
    # axis=None (mặc định): Tính trung bình trên toàn bộ phần tử.
    # axis=1: Gộp theo chiều cột, trả về kết quả trung bình của từng hàng (sinh viên).
    # axis=0: Gộp theo chiều hàng, trả về kết quả trung bình của từng cột (môn học).
    print(f"Average of all elements: {np.mean(scores)}")
    print(f"Average of each Student: {np.mean(scores, axis = 1)}")
    print(f"Average of each Subject: {np.mean(scores, axis = 0)}")

    # np.min(): Tìm giá trị nhỏ nhất.
    # np.max(): Tìm giá trị lớn nhất.
    min_score = np.min(scores)
    max_score = np.max(scores)

    print(f"Min of all: {min_score}")
    print(f"Max of all: {max_score}")

    # ----- BOOLEAN INDEXING -----

    # Tạo một Boolean mask dựa trên điều kiện scores >= 8.
    # Mỗi phần tử trong mask tương ứng với một phần tử trong scores.
    # Phần tử thỏa điều kiện nhận giá trị True, ngược lại là False.
    mask = scores >= 8

    # Boolean indexing: Chỉ lấy những phần tử tại vị trí có giá trị True.
    # np.sum(mask): Vì True được xem là 1 và False là 0,
    # nên có thể dùng np.sum() để đếm số phần tử thỏa điều kiện.
    print(f"Scores higher than 8: {scores[mask]}")
    print(f"Number of element higher than 8: {np.sum(mask)}")

    # ----- MIN-MAX NORMALIZATION -----

    # Chuẩn hóa dữ liệu về khoảng [0, 1] bằng Min-Max Normalization.
    # Công thức: (X - X_min) / (X_max - X_min).
    # NumPy thực hiện phép toán trên toàn bộ array mà không cần dùng vòng lặp.
    # Đây là một ví dụ về vectorization.
    temp = scores - min_score
    norm = temp / (max_score - min_score)
    print(norm)


# ==========================================
# BÀI 2: INDEXING, SLICING & BROADCASTING
# ==========================================

def bai2():
    # ----- INDEXING AND SLICING -----

    # Truy cập phần tử theo cú pháp array[row, column].
    # Python sử dụng zero-based indexing (index bắt đầu từ 0).

    # 1. Lấy điểm của sinh viên thứ 3 ở môn thứ 2.
    #    Index: row = 2, column = 1.
    # 2. Lấy toàn bộ điểm của sinh viên thứ 2.
    #    Dấu : đại diện cho toàn bộ phần tử trên chiều đó.
    # 3. Lấy điểm của tất cả sinh viên ở môn thứ 1.
    #    : lấy toàn bộ hàng, column = 0.
    # 4. Lấy 3 sinh viên đầu tiên.
    #    :3 lấy các hàng có index từ 0 đến 2 (không bao gồm index 3).
    # 5. Lấy 2 môn cuối cùng của tất cả sinh viên.
    #    1: lấy các cột từ index 1 đến hết.
    print(scores[2, 1])
    print(scores[1,:])
    print(scores[:,0])
    print(scores[:3,:])
    print(scores[:, 1:])


    # ----- BROADCASTING -----

    # Giả sử mỗi môn học có một hệ số (weight) khác nhau.
    # Tổng các hệ số bằng 1.
    weights = np.array([0.2, 0.3, 0.5])

    # Broadcasting cho phép thực hiện phép toán giữa các array
    # có shape khác nhau nhưng tương thích.
    # scores có shape (5, 3).
    # weights có shape (3,).
    # NumPy tự động áp dụng weights lên từng hàng của scores.
    # Mỗi điểm được nhân với hệ số tương ứng của môn học.
    get_in = scores * weights
    print(get_in)

    # np.sum(..., axis=1):
    # Cộng các điểm đã nhân trọng số theo từng hàng.
    # Kết quả là điểm tổng hợp có trọng số của từng sinh viên.
    avg_new_weight = np.sum(get_in, axis = 1)
    print(avg_new_weight)


    # ----- COPY AND MODIFY ARRAY -----

    # .copy(): Tạo một bản sao độc lập của array ban đầu.
    # Tránh việc thay đổi array mới làm ảnh hưởng đến array gốc.
    scores_updated = scores.copy()

    # Cộng thêm 0.5 điểm cho tất cả sinh viên ở môn thứ 2.
    # [:, 1] chọn toàn bộ hàng tại cột có index = 1.
    # += thực hiện phép cộng và cập nhật trực tiếp các phần tử được chọn.
    scores_updated[:, 1] += 0.5

    # np.array_equal(): Kiểm tra hai array có cùng shape
    # và tất cả phần tử tương ứng có bằng nhau hay không.
    # Kết quả True nếu hai array giống nhau hoàn toàn.
    # Kết quả False nếu có ít nhất một phần tử khác nhau.
    check = np.array_equal(scores, scores_updated)

    print(scores_updated)
    print(check)

# ==========================================
# BÀI 3: RANDOM DATA GENERATION & LINEAR ALGEBRA
# ==========================================

# ----- TASK 1: RANDOM DATA GENERATION -----

# Tạo dữ liệu giả lập (synthetic data) cho 100 sinh viên.
# Mỗi sinh viên có điểm của 3 môn học.
#
# Yêu cầu:
# 1. Sử dụng NumPy random để tạo dữ liệu.
# 2. Điểm số nằm trong khoảng từ 0 đến 10.
# 3. Array có shape (100, 3).
# 4. In dữ liệu ra màn hình.
# 5. Tính mean, min, max của toàn bộ dữ liệu.
#
# Gợi ý:
# - Tìm hiểu np.random.uniform().
# - Tìm hiểu cách kiểm tra shape của array.

new_scores = np.round(np.random.uniform(low = 0, high =10 , size=(100, 3)), decimals=2)
print(new_scores)
print(f"Size of the table is: {new_scores.shape}")
print(f"Number of dimensions: {new_scores.ndim}")  
print(f"Number of elements in the table is: {new_scores.size}")
print(f"Element in the array are: {new_scores.dtype}")


print(f"Average of all elements: {np.mean(new_scores)}")
print(f"Average of each Student: {np.mean(new_scores, axis = 1)}")
print(f"Average of each Subject: {np.mean(new_scores, axis = 0)}")


min_score = np.min(new_scores)
max_score = np.max(new_scores)

print(f"Min of all: {min_score}")
print(f"Max of all: {max_score}")

# 1. Tính điểm trung bình của từng môn trong new_scores.
# 2. Tìm sinh viên có điểm trung bình cao nhất.

print()


# ----- TASK 2: RANDOM SEED & REPRODUCIBILITY -----

# Tìm hiểu random seed và khả năng tái lập dữ liệu ngẫu nhiên.
#
# Yêu cầu:
# 1. Tạo hai array ngẫu nhiên, mỗi array có 5 phần tử.
# 2. Sử dụng np.random.seed(42) và quan sát kết quả.
# 3. Chạy lại chương trình và kiểm tra kết quả.
# 4. Thử thay seed 42 bằng một giá trị khác.
# 5. Sử dụng np.random.default_rng(42) để tạo random generator.
#
# Câu hỏi cần trả lời:
# - Seed có tác dụng gì?
# - Tại sao cùng seed và cùng thao tác lại tạo ra cùng chuỗi số?
# - Tại sao hai lần gọi random liên tiếp vẫn cho hai kết quả khác nhau?
# - Tại sao Machine Learning cần reproducibility?


# ----- TASK 3: MATRIX OPERATIONS -----

# Tạo hai ma trận A và B:
#
# A = np.array([
#     [1, 2],
#     [3, 4]
# ])
#
# B = np.array([
#     [5, 6],
#     [7, 8]
# ])
#
# Yêu cầu:
# 1. Thực hiện phép cộng hai ma trận A và B.
# 2. Thực hiện phép nhân từng phần tử A và B.
# 3. Thực hiện phép nhân ma trận A và B.
# 4. Thực hiện np.dot(A, B).
# 5. Tính transpose của A.
# 6. Tính inverse của A bằng np.linalg.inv().
#
# Câu hỏi cần trả lời:
# - A * B và A @ B khác nhau như thế nào?
# - A.T có ý nghĩa gì?
# - Điều kiện để một ma trận có inverse là gì?
# - Tại sao phép nhân ma trận quan trọng trong Machine Learning?


# ----- TASK 4: MATRIX SHAPE & DIMENSION COMPATIBILITY -----

# Tìm hiểu điều kiện shape khi thực hiện phép nhân ma trận.
#
# Yêu cầu:
# 1. Tạo ma trận A có shape (2, 3).
# 2. Tạo ma trận B có shape (3, 4).
# 3. Thực hiện A @ B.
# 4. In shape của kết quả.
# 5. Thử thực hiện B @ A.
# 6. Quan sát và giải thích tại sao phép toán nào chạy được
#    và phép toán nào gây lỗi.
#
# Câu hỏi cần trả lời:
# - Điều kiện tương thích shape của matrix multiplication là gì?
# - Shape của kết quả được xác định như thế nào?
#
# ==========================================
# END OF EXERCISE 3
# ==========================================