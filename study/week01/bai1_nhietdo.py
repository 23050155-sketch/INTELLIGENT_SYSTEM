# Bài 1: Phân loại nhiệt độ phòng

# Nhập nhiệt độ
nhiet_do = float(input("Nhập nhiệt độ trong phòng (Độ C): "))

if nhiet_do < 22:
    print("Lạnh")
elif nhiet_do >= 27:
    print("Nóng")
else:
    print("Vừa")