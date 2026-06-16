import unittest


from energy_logic import (
    calculate_total_energy,
    find_device,
    DeviceNotFoundError
)



class TestEnergyMonitor(
    unittest.TestCase
):


    def test_calculate_total_energy(self):
        """
        Test tính tổng điện năng.
        """


        mock_data = [

            {
                "id": "M01",
                "location": "A",
                "old_index": 1000,
                "new_index": 3000,
                "status": "Normal"
            },

            {
                "id": "M02",
                "location": "B",
                "old_index": 2000,
                "new_index": 4000,
                "status": "Normal"
            }

        ]


        result = calculate_total_energy(
            mock_data
        )


        self.assertEqual(
            result,
            4000
        )



    def test_device_not_found(self):
        """
        Test lỗi không tìm thấy ID.
        """


        with self.assertRaises(
            DeviceNotFoundError
        ):

            find_device(
                "M99"
            )



if __name__ == "__main__":

    unittest.main()