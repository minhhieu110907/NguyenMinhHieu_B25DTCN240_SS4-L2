count = 0 
total_value = 0

for i in range (1,8):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))

    total_value += revenue

    if revenue >= 5_000_000:
        count += 1


print(f'''
    --- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---
Tổng doanh thu cả tuần: {total_value} VND
Doanh thu trung bình mỗi ngày: {round(total_value / 7,3)} VND
Số ngày đạt doanh thu mục tiêu ( >= 5_000_000 VND): {count} ngày
''')