# Bài 3: Vòng lặp mô phỏng nhiều bước thời gian

# Lưu các quyết định
ac = []

# Vòng lặp 
for step in range(1,6):
    
    # Nhập từ bàn phím
    T_in = float(input("Nhập nhiệt độ trong phòng (Độ c): "))
    n_people = int(input("Nhập số người hiện tại (Người): "))
    
    # Điều kiện
    if T_in < 25:
        quyet_dinh = "AC OFF"
    elif n_people > 30:
        quyet_dinh = "AC HiGH"
    else: 
        quyet_dinh = "AC MEDIUM"
        
    ac.append(quyet_dinh)
        
    print(f"Bước {step}, Nhiệt độ trong phòng = {T_in}, Số người hiện tại là: = {n_people},  Quyết định = {quyet_dinh}")
    
    
    
# In kết quả
print("Số lần bật AC OFF là: ", ac.count("AC OFF"))
print("Số lần bật AC MEDIUM là: ", ac.count("AC MEDIUM"))
print("Số lần bật AC HIGH là: ", ac.count("AC HIGHT"))
