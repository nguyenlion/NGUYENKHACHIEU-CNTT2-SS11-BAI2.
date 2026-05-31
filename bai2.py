# Dictionary employee có 4 key: "employee_id", "full_name", "department", "status"
# dòng employee_id = employee[0] gây lỗi vì không có key nào tên 0, Dictionary quản lý dữ liệu bằng các cặp key: value, muốn lấy giá trị thì phải gọi đúng tên key
# Muốn lấy mã nhân viên "NV001", viết là employee_id = employee["employee_id"]
# dòng full_name = employee["name"] gây lỗi vì ban đầu không có key nào tên name, Key đúng được khai báo ban đầu để lấy họ tên là "full_name"
# dòng employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên vì ban đầu không có key tên employee_status, do đó nó sẽ tạo ra key mới kèm giá trị official, Để cập nhật đúng trạng thái,  phải dùng chính xác key cũ là "status"
# Dòng employee.append("base_salary", 15000000) gây lỗi vì dictionary không có phương thức .append(), muốn thêm thì đơn giản gán trực tiếp employee["base_salary"] = 15000000 là xong
# Dòng del employee["team"] gây lỗi KeyError: 'team' vì trong hệ thống không có key nào tên là "team", Để xóa thông tin phòng ban, phải chỉ định đúng key quản lý phòng ban là "department"

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)