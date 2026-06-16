import logging


from energy_logic import (
    DEVICE_LIST,
    show_devices,
    update_device_status,
    check_warning,
    calculate_total_energy,
    DeviceNotFoundError
)



def menu():
    """
    Hiển thị menu chương trình.
    """

    print(
        """
========== SMART ENERGY MONITOR ==========
1. Xem danh sách thiết bị
2. Cập nhật trạng thái thiết bị
3. Kiểm tra cảnh báo tiêu thụ
4. Tính tổng lượng điện tiêu thụ
5. Thoát chương trình
==========================================
"""
    )



def update_status_menu():
    """
    Menu cập nhật trạng thái.
    """

    try:

        device_id = input(
            "Nhập ID thiết bị: "
        ).upper()


        status = input(
            "Nhập trạng thái mới: "
        )


        update_device_status(
            device_id,
            status
        )


        print(
            "Cập nhật thành công!"
        )


    except DeviceNotFoundError:

        print(
            "Không tìm thấy thiết bị!"
        )


        logging.error(
            "DeviceNotFoundError"
        )



def main():
    """
    Chương trình chính.
    """

    while True:

        menu()


        choice = input(
            "Chọn chức năng (1-5): "
        )



        if choice == "1":

            show_devices(
                DEVICE_LIST
            )


        elif choice == "2":

            update_status_menu()



        elif choice == "3":

            check_warning(
                DEVICE_LIST
            )



        elif choice == "4":

            total = calculate_total_energy(
                DEVICE_LIST
            )


            print(
                f"Tổng điện năng tiêu thụ: "
                f"{total} kWh"
            )



        elif choice == "5":

            logging.info(
                "Smart Energy Monitor shutdown"
            )


            print(
                "Cảm ơn bạn đã sử dụng hệ thống!"
            )

            break



        else:

            print(
                "Lựa chọn không hợp lệ!"
            )



if __name__ == "__main__":
    main()