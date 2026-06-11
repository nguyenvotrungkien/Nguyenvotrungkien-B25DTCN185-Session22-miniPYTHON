import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)
devices_list = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 10000,
        "new_index": 16000,
        "status": "Normal"
    },
    {
        "id": "M02",
        "location": "Mechanical Shop B",
        "old_index": 5000,
        "new_index": 7000,
        "status": "Normal"
    }
]
def find_device(devices_list, device_id):
    for device in devices_list:
        if device["id"].upper() == device_id.upper():
            return device
    return None
def show_devices(devices_list):
    logger.debug(f"show_devices: {len(devices_list)} devices")
    if not devices_list:
        print("hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    print("--- danh sách thiết bị ---")
    print(
        f'{"mã":<10}{"vị trí":<25}{"chỉ số cũ":>15}{"chỉ số mới":>15}{"trạng thái":>15}'
    )
    for device in devices_list:
        print(
            f'{device["id"]:<10}'
            f'{device["location"]:<25}'
            f'{device["old_index"]:>15}'
            f'{device["new_index"]:>15}'
            f'{device["status"]:>15}'
        )
    logger.info("display devices successfully")
def update_indices(devices_list):
    logger.debug("update_indices called")
    if not devices_list:
        print("hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    device_id = input("nhập mã thiết bị cần cập nhật chỉ số: ").strip()
    device = find_device(devices_list, device_id)
    if device is None:
        print("[lỗi] (ERR-E01): mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
    while True:
        try:
            old_index = float(input("nhập chỉ số cũ: "))
            if old_index < 0:
                print("[lỗi] (ERR-E03): định dạng không hợp lệ! chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                continue
            break
        except ValueError:
            logger.error("invalid old index")
            print("[lỗi] (ERR-E03): định dạng không hợp lệ! chỉ số điện phải là số lớn hơn hoặc bằng 0!")
    while True:
        try:
            new_index = float(input("nhập chỉ số mới: "))
            if new_index < 0:
                print("[lỗi] (ERR-E03): định dạng không hợp lệ! chỉ số điện phải là số lớn hơn hoặc bằng 0!")
                continue
            if new_index < old_index:
                print("[lỗi] (ERR-E02): số liệu lỗi! chỉ số mới không được nhỏ hơn chỉ số cũ!")
                continue
            break
        except ValueError:
            logger.error("invalid new index")
            print("[lỗi] (ERR-E03): định dạng không hợp lệ! chỉ số điện phải là số lớn hơn hoặc bằng 0!")
    device["old_index"] = old_index
    device["new_index"] = new_index
    logger.info(f"updated indices for {device_id}")
    print(f"[thành công]: đã cập nhật chỉ số cho thiết bị {device_id}")
def trigger_overload_alert(devices_list):
    logger.debug("trigger_overload_alert called")
    if not devices_list:
        print("hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    device_id = input("nhập mã thiết bị: ").strip()
    device = find_device(devices_list, device_id)
    if device is None:
        print("[lỗi] (ERR-E01): mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
    if device["status"] == "Overload":
        print("[lỗi] (ERR-E04): thao tác bị hủy! thiết bị này đã được kích hoạt trạng thái overload từ trước!")
        return
    consumption = device["new_index"] - device["old_index"]
    if consumption > 5000:
        device["status"] = "Overload"
        logger.warning(f"device {device_id} exceeded safe consumption threshold")
        print(f"[thành công]: thiết bị {device_id} đã được chuyển sang trạng thái overload")
    else:
        print("thiết bị chưa vượt ngưỡng 5000 kwh.")
def calculate_energy_financials(devices_list):
    logger.debug(f"calculating financials for {len(devices_list)} devices")
    if not devices_list:
        return 0.0, 0.0, 0.0
    total_kwh = 0
    for device in devices_list:
        total_kwh += (device["new_index"] - device["old_index"])
    total_cost = total_kwh * 3000
    discount = 3 if total_kwh >= 50000 else 0
    final_cost = total_cost - (total_cost * discount / 100)
    return total_kwh, discount, final_cost
def show_financial_report(devices_list):
    total_kwh, discount, final_cost = calculate_energy_financials(devices_list)
    print("--- báo cáo năng lượng ---")
    print(f"tổng điện tiêu thụ: {total_kwh:,.0f} kwh")
    print(f"chiết khấu: {discount}%")
    print(f"tổng tiền sau chiết khấu: {final_cost:,.0f} vnd")
    logger.info(f"financial report generated: {final_cost}")
if __name__ == "__main__":
    while True:
        print("\n===== SMART ENERGY MONITOR =====")
        print("1. xem danh sách thiết bị giám sát")
        print("2. cập nhật chỉ số điện tiêu thụ")
        print("3. kích hoạt trạng thái cảnh báo quá tải")
        print("4. tính tổng lượng điện và chi phí")
        print("5. thoát")
        print("================================")

        try:
            choice = int(input("nhập lựa chọn: "))

            match choice:
                case 1:
                    show_devices(devices_list)

                case 2:
                    update_indices(devices_list)

                case 3:
                    trigger_overload_alert(devices_list)

                case 4:
                    show_financial_report(devices_list)

                case 5:
                    logger.info("system closed")
                    print("cảm ơn bạn đã sử dụng hệ thống.")
                    break

                case _:
                    print("[lỗi] (ERR-E05): lựa chọn sai! vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")

        except ValueError:
            logger.error("invalid menu input")
            print("[lỗi] (ERR-E05): lựa chọn sai! vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")