sum = 0
total_order = 0
aim = 0

while True:
    amount = float(input(f'Khách hàng {total_order + 1} - Nhập giá trị hóa đơn: '))

    sum += amount
    total_order += 1
    if amount > 1_000_000:
        aim += 1

    confirm = input('Có muốn tiếp nhận hay không? (C/K): ')
    match confirm:
        case 'C':
            continue
        case 'K':
            break
        case _:
            print('Không phải C or K')

proportion = (aim / total_order) * 100

print('--- Báo cáo doanh thu cuối ngày Rikkei Store ---')
print('Tổng số hóa đơn đã xử lý: ', total_order)
print('Tổng doanh thu ngày: ', sum)
print('Số hóa đơn lớn (>= 1_000_000 VND):', aim, 'hóa đơn')
print('Tỷ lệ hóa đơn đạt: ', proportion, '% trên tổng số đơn hàng')