# Bài 2: Gợi ý công suất điều hòa đơn giản

# Nhập từ bàn phím
T_in = float(input("Nhiệt độ trong phòng (Độ c): "))
T_out = float(input("Nhiệt độ ngoài trời (Độ c): "))
n_people = int(input("Số người trong phòng (Số nguyên): "))


# Công suất ban đầu (%)
cong_suat = 30


# Điều kiện
if T_in > 28:
    cong_suat += 20

if T_out > 35:
    cong_suat += 20
    
if n_people > 30:
    cong_suat += 20

if cong_suat > 100:
    cong_suat = 100
    

# In kết quả
print("Nhiệt độ trong phòng là :", T_in, "Độ c")
print("Nhiệt độ ngoài trời là: ", T_out, "Độ c")
print("Số người trong phòng là: ", n_people, "Người")
print("Công suất đề nghị: ", cong_suat, "%")