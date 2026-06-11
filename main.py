def check_space(prompt):
    while True:
        value = input(prompt).strip()
        if len(value) == 0:
            print("Dữ liệu đầu vào không được để trống!")
        else:
            return value

def check_num(prompt):
    while True:
        try:
            value = int(check_space(prompt))
            if value > 0:
                return value
            else:
                print("Dữ liệu đầu vào phải lớn hơn 0!")
        except ValueError:
            print("Dữ liệu đầu vào phải là số!")

def show_list(orders):
    if len(orders) == 0:
        print("Hệ thống hiện chưa có đơn hàng nào!")
    else:
        print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<20} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI'}")
        print("-" * 65)
        for o in orders:
            print(f"{o.get('id'):<10} | {o.get('name'):<20} | {o.get('price'):<15} | {o.get('status')}")

def add_order(orders):
    list_id = [o.get('id') for o in orders]
    while True:
        input_id = check_space("Nhập mã đơn hàng: ")
        if input_id.upper() in list_id:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
        else:
            break
            
    input_name = check_space("Nhập tên đại lý: ")
    input_price = check_num("Nhập giá trị đơn hàng (VND): ")
    
    new_order = {
        'id': input_id.upper(),
        'name': input_name,
        'price': input_price,
        'status': 'Unpaid'
    }
    orders.append(new_order)
    print("[Thành công]: Đơn hàng đã được tạo thành công!")

def update_order(orders):
    if len(orders) == 0:
        print("Danh sách đơn hàng rỗng!")
        return
        
    id_update = check_space("Nhập mã đơn hàng cần cập nhật: ")
    flag = False
    for o in orders:
        if id_update.upper() == o.get('id'):
            flag = True
            if o.get('status') == 'Paid':
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
            else:
                o['status'] = 'Paid'
                print(f"Tìm thấy đơn hàng của: {o.get('name')} (Giá trị: {o.get('price')})")
                print("[Thành công]: Đơn hàng đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
            break
    if not flag:
        print("[Lỗi]: Không tìm thấy mã đơn hàng! (ERR-03)")

def calculate_finance(orders):
    total_rev = sum(o.get('price') for o in orders if o.get('status') == 'Paid')
    discount_rate = 5 if total_rev >= 100000000 else 0
    discount_money = int(total_rev * (discount_rate / 100))
    
    # Đã dồn logic in ấn vào trong hàm theo yêu cầu của bạn
    print("\n--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
    print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {total_rev:,} VND")
    print(f"+ Tỷ lệ chiết khấu áp dụng: {discount_rate}%")
    print(f"+ Số tiền chiết khấu đại lý nhận lại: {discount_money:,} VND")
    
    return (total_rev, discount_rate, discount_money)

def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]
    
    while True:
        print("\n--- QUẢN LÝ ĐƠN HÀNG ---")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & chiết khấu")
        print("5. Thoát chương trình")
        print("--------------------------------")
        
        choice = input("Mời chọn chức năng (1-5): ")
        
        match choice:
            case "1":
                show_list(orders)
            case "2":
                add_order(orders)
            case "3":
                update_order(orders)
            case "4":
                calculate_finance(orders)
            case "5":
                print("Cảm ơn bạn đã sử dụng phần mềm!\n[Chương trình kết thúc]")
                break
            case _:
                print("Chỉ được nhập lựa chọn từ 1 đến 5!")
main()