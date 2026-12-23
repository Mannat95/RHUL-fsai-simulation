import rclpy
from eufs_msgs.msg import ConeWithColorProbabilityArray
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from visualization_msgs.msg import Marker


class ConeVisualiser(Node):
    def __init__(self):
        super().__init__("cone_visualiser")
        self.publisher = self.create_publisher(Marker, "/cone_markers", 10)
        self.subscription = self.create_subscription(
            ConeWithColorProbabilityArray,
            "/cones/lenient",
            self.draw_cones,
            qos_profile_sensor_data,
        )

    def draw_cones(self, message):
        marker = Marker()
        marker.header = message.header
        marker.ns = "eufs_cones"
        marker.type = Marker.SPHERE_LIST
        marker.action = Marker.ADD if message.cones else Marker.DELETE
        marker.pose.orientation.w = 1.0
        marker.scale.x = marker.scale.y = marker.scale.z = 0.35
        marker.color.r = 1.0
        marker.color.g = 0.5
        marker.color.a = 1.0
        marker.points = [cone.point for cone in message.cones]
        self.publisher.publish(marker)


def main():
    rclpy.init()
    node = ConeVisualiser()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()