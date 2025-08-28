#!/usr/bin/env python3
import csv
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry

class OdomToCSV(Node):
    def __init__(self, csv_path='odom_log.csv'):
        super().__init__('odom_to_csv')
        self.csv = open(csv_path, 'w', newline='')
        self.writer = csv.writer(self.csv)
        self.writer.writerow(['t_sec','x','y','vx','vy','wz'])
        self.sub = self.create_subscription(Odometry, '/odom', self.cb, 10)

    def cb(self, msg):
        t = msg.header.stamp.sec + msg.header.stamp.nanosec*1e-9
        p = msg.pose.pose.position; v = msg.twist.twist
        self.writer.writerow([t, p.x, p.y, v.linear.x, v.linear.y, v.angular.z])

    def destroy_node(self):
        self.csv.close()
        super().destroy_node()

def main():
    rclpy.init()
    node = OdomToCSV()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
if __name__ == '__main__': main()

