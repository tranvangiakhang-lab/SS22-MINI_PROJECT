import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


DEVICE_LIST = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1200,
        "new_index": 4500,
        "status": "Normal"
    },

    {
        "id": "M02",
        "location": "Assembly Line B",
        "old_index": 2300,
        "new_index": 5500,
        "status": "Overload"
    }
]


class DeviceNotFoundError(Exception):
    """
    Lỗi khi không tìm thấy thiết bị.
    """
    pass


class InvalidIndexError(Exception):
    """
    Lỗi khi chỉ số điện không hợp lệ.
    """
    pass


def show_devices(device_list):
    """
    Hiển thị danh sách thiết bị.
    """

    if not device_list:
        print(
            "Không có thiết bị trong hệ thống!"
        )
        return


    print(
        "\n--- DANH SÁCH THIẾT BỊ ---"
    )


    print(
        "ID | Location | Old Index | "
        "New Index | Status"
    )


    print("-" * 70)


    for device in device_list:

        print(
            f"{device['id']} | "
            f"{device['location']} | "
            f"{device['old_index']} | "
            f"{device['new_index']} | "
            f"{device['status']}"
        )



def find_device(device_id):
    """
    Tìm thiết bị theo ID.
    """

    for device in DEVICE_LIST:

        if device["id"] == device_id:
            return device


    raise DeviceNotFoundError(device_id)



def update_device_status(
        device_id,
        new_status
):
    """
    Cập nhật trạng thái thiết bị.
    """

    device = find_device(
        device_id
    )


    device["status"] = new_status


    logging.info(
        f"Updated {device_id} status"
    )



def calculate_energy(device):
    """
    Tính lượng điện tiêu thụ.

    Công thức:
    new_index - old_index
    """

    energy = (
        device["new_index"]
        -
        device["old_index"]
    )


    if energy < 0:
        raise InvalidIndexError()


    return energy



def check_warning(device_list):
    """
    Kiểm tra thiết bị tiêu thụ vượt mức.

    Nếu > 3000 kWh:
    WARNING
    """

    print(
        "\n--- KIỂM TRA CẢNH BÁO ---"
    )


    for device in device_list:

        energy = calculate_energy(
            device
        )


        if energy > 3000:

            print(
                f"[WARNING] "
                f"{device['id']} - "
                f"{device['location']} "
                f"{energy} kWh"
            )


            logging.warning(
                f"High energy usage {device['id']}"
            )


        else:

            print(
                f"[NORMAL] "
                f"{device['id']} "
                f"{energy} kWh"
            )



def calculate_total_energy(
        device_list
):
    """
    Tính tổng điện năng tiêu thụ.
    """

    total = 0


    for device in device_list:

        total += calculate_energy(
            device
        )


    return total