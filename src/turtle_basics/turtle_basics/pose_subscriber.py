import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose


class PoseSubscriber(Node):
    def __init__(self):
        super().__init__('pose_subscriber')
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.on_pose, 10)

    def on_pose(self, msg):
        self.get_logger().info(
            f'x={msg.x:.2f} y={msg.y:.2f} theta={msg.theta:.2f}',
            throttle_duration_sec=1.0)


def main():
    rclpy.init()
    try:
        rclpy.spin(PoseSubscriber())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
