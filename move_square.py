#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class SquareDriver(Node):
    def __init__(self, side_m=0.5, speed=0.15, turn_rate=0.6):
        super().__init__('square_driver')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.odom_sub = self.create_subscription(Odometry, '/odom', self.on_odom, 10)
        self.side, self.speed, self.turn_rate = side_m, speed, turn_rate
        self.phase = 'forward'
        self.start_x = self.start_y = self.start_yaw = None
        self.edge_count = 0
        self.latest_pose = None
        self.timer = self.create_timer(0.1, self.loop)  # 10 Hz

    @staticmethod
    def yaw_from_quat(q):
        siny_cosp = 2.0*(q.w*q.z + q.x*q.y)
        cosy_cosp = 1.0 - 2.0*(q.y*q.y + q.z*q.z)
        return math.atan2(siny_cosp, cosy_cosp)

    def on_odom(self, msg):
        self.latest_pose = msg
        if self.start_x is None:
            self.start_x  = msg.pose.pose.position.x
            self.start_y  = msg.pose.pose.position.y
            self.start_yaw= self.yaw_from_quat(msg.pose.pose.orientation)

    def loop(self):
        if self.latest_pose is None:
            return
        pose = self.latest_pose.pose.pose
        x, y = pose.position.x, pose.position.y
        yaw  = self.yaw_from_quat(pose.orientation)
        cmd = Twist()

        if self.edge_count >= 4:
            self.pub.publish(Twist())
            self.get_logger().info('Finished square.')
            rclpy.shutdown()
            return

        if self.phase == 'forward':
            dist = math.hypot(x - self.start_x, y - self.start_y)
            if dist < self.side:
                cmd.linear.x = self.speed
            else:
                self.phase = 'turn'
                self.start_yaw = yaw
        else:  # turn
            target = self.start_yaw + math.pi/2.0
            ang_err = (target - yaw + math.pi) % (2*math.pi) - math.pi
            if abs(ang_err) > math.radians(2.0):
                cmd.angular.z = self.turn_rate if ang_err > 0 else -self.turn_rate
            else:
                self.phase = 'forward'
                self.start_x, self.start_y = x, y
                self.edge_count += 1

        self.pub.publish(cmd)

def main():
    rclpy.init()
    rclpy.spin(SquareDriver())

if __name__ == '__main__':
    main()
