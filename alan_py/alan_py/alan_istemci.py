import sys
import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class AlanIstemci(Node):
    def __init__(self):
        super().__init__('alan_istemci')
        self.cli = self.create_client(RectangleArea, 'rectangle_area')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis bekleniyor...')
        self.req = RectangleArea.Request()

    def istek_gonder(self, width, height):
        self.req.width = float(width)
        self.req.height = float(height)
        return self.cli.call_async(self.req)


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print('Kullanım: ros2 run alan_py istemci <width> <height>')
        rclpy.shutdown()
        return

    istemci = AlanIstemci()
    future = istemci.istek_gonder(sys.argv[1], sys.argv[2])
    rclpy.spin_until_future_complete(istemci, future)

    sonuc = future.result()
    if sonuc.success:
        istemci.get_logger().info(
            f'Başarılı (success=True) -> Alan: {sonuc.area}'
        )
    else:
        istemci.get_logger().error(
            f'Hata (success=False) -> Negatif değer reddedildi! (area={sonuc.area})'
        )

    istemci.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
