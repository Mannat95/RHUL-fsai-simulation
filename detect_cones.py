import rclpy
from eufs_msgs.msg import ConeWithColorProbabilityArray
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data


class ConeReader(Node):
    def __init__(self):
        super().__init__("cone_reader")
        self.subscription = self.create_subscription(
            ConeWithColorProbabilityArray,
            "/cones/lenient",
            self.on_cones,
            qos_profile_sensor_data,
        )

    def on_cones(self, message):
        if not message.cones:
            self.get_logger().info("No cones in this message")
            return

        point = message.cones[0].point
        self.get_logger().info(
            f"Received {len(message.cones)} cones. "
            f"First cone: x={point.x:.2f}, y={point.y:.2f}",
            throttle_duration_sec=1.0,
        )


def main():
    rclpy.init()
    node = ConeReader()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()