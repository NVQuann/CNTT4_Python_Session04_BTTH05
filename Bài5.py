total_revenue = 0
total_invoices = 0
large_invoices = 0

while True:
    amount = int(input(f"Khách hàng {total_invoices + 1} - Nhập giá trị hóa đơn: "))
    total_revenue = total_revenue + amount
    total_invoices = total_invoices + 1

    if amount >= 1000000:
        large_invoices = large_invoices + 1

    choice = input("Có muốn nhập tiếp không? (C/K): ")
    if choice == "K" or choice == "k":
        break

print("---- BÁO CÁO DOANH THU CUỐI NGÀY ----")
print("Tổng số hóa đơn:", total_invoices)
print("Tổng doanh thu:", total_revenue, "VND")
print("Số hóa đơn lớn:", large_invoices)

if total_invoices > 0:
    ty_le = large_invoices / total_invoices * 100
    print("Tỷ lệ hóa đơn lớn:", ty_le, "%")