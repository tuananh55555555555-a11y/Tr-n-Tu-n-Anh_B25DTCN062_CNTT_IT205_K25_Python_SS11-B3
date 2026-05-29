product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    print('===hệ thống quản lý sản phẩm yody===')
    print('1.Hiển thị danh sách sản phẩm')
    print('2.Thêm sản phẩm mới')
    print('3.Cập nhật thông tin sản phẩm')
    print('4.Xóa sản phẩm theo mã')
    print('5.thoát chương trình')
    Choose = input('Nhập lựa chọn của bạn: ')
    match Choose:
        case '1':
            print('Danh sách sản phẩm hiện tại')
            if product_list == []:
                print('Danh sách hiện đang trống')
            for index,name in enumerate(product_list):
                print(f'{index}. Mã SP: {name["product_id"]} | Tên:{name["product_name"]} | Giá:{name["price"]} | Số lượng:{name["quantity"]}')
        case '2':
            New_product_code = input('Nhập mã sản phẩm: ').strip().upper()
            for i in product_list:
                if New_product_code == i["product_id"]:
                    print('Mã sản phẩm đã tồn tại,vui lòng nhập lại')
                    while New_product_code == i["product_id"]:
                        New_product_code = input('Nhập mã sản phẩm: ').strip().upper()
            New_product_name = input('Nhập tên sản phẩm: ').strip()
            New_product_price = int(input('Nhập giá của sản phẩm: '))
            if New_product_price < 0:
                print('Giá phải là số nguyên dương')
                continue
            New_product_quantity = int(input('Nhập số lượng sản phẩm: '))
            if New_product_quantity < 0:
                print('Số lượng sản phẩm phải là số nguyên dương')
                continue
            product_list.append({
                "product_id":New_product_code,
                "product_name":New_product_name,
                "price":New_product_price,
                "quantity":New_product_quantity
            })
            print('Thêm sản phẩm thành công')
        case '3':
            Update_product_code = input('Nhập mã sản phẩm cần cập nhật').upper().strip()
            for i in product_list:
                if Update_product_code == i["product_id"]:
                    Update_name_product = input('Nhập tên sản phẩm: ')
                    Update_price_product = int(input('Nhập giá sản phẩm: '))
                    if Update_price_product < 0:
                        print('Giá phải là số nguyên dương')
                        break
                    Update_quantity_product = int(input('Nhập số lượng sản phẩm: '))
                    if Update_quantity_product < 0:
                        print('Số lượng phải là số nguyên dương')
                        break
                    i["product_name"] = Update_name_product
                    i["price"] = Update_price_product
                    i["quantity"] = Update_quantity_product
                else:
                    print('Không tìm thấy sản phẩm')
        case '4':
            Delete_product = input('Nhập mã sản phẩm muốn xóa: ').strip().upper()
            for i in product_list:
                if Delete_product == i['product_id']:
                    product_list.remove(i)
                    print(f'Đã xóa sản phẩm {Delete_product}')
        case '5':
            break
        case _:
            print('Sai cú pháp')



