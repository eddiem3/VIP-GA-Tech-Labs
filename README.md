# VIP-GA-Tech-Labs
Starter Repo Labs for Autolidar Vip Class at GA Tech


Assignment 3

Note: Starter code is imperfect. There are a few bugs left for you to fix in this exercise.

ROS 2 TurtleBot Lab
Part 0 — Setup the Workspace and Package
1. Create a workspace (if not already created):
```
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
```
2. Clone the GitHub repo with the `.py` files:
```
git clone https://github.com/eddiem3/Autolidar-VIP-GA-Tech-Labs.git 
```
Now you’ll have:
```
~/ros2_ws/src/autolidar-vip-ga-tech-onboarding
/
■■■ move_square.py
■■■ odom_to_csv.py
```
3. Wrap these into a ROS 2 Python package.
Create a new package called `tb3_control`:
```
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python tb3_control --dependencies rclpy geometry_msgs
nav_msgs
```
This will generate:
```
~/ros2_ws/src/tb3_control/
■■■ package.xml
■■■ setup.py
■■■ resource/
■■■ tb3_control/
■■■ __init__.py
```
4. Move the provided `.py` files into the package folder:
```
mv ~/ros2_ws/src/autolidar-vip-ga-tech-onboarding
/move_square.py ~/ros2_ws/src/tb3_control/tb3_control/
mv ~/ros2_ws/src/autolidar-vip-ga-tech-onboarding
/odom_to_csv.py ~/ros2_ws/src/tb3_control/tb3_control/
```
Now the structure looks like:
```
~/ros2_ws/src/tb3_control/
■■■ package.xml
■■■ setup.py
■■■ resource/
■■■ tb3_control/
■■■ __init__.py
■■■ move_square.py
■■■ odom_to_csv.py
```
5. Edit `setup.py` to add entry points
Open `setup.py` and make sure it includes:
```
entry_points={
'console_scripts': [
'move_square = tb3_control.move_square:main',
'odom_to_csv = tb3_control.odom_to_csv:main',
],
}
```
6. Build and source the workspace:
```
cd ~/ros2_ws
colcon build
source install/setup.bash
```
At this point, the two provided scripts are proper ROS 2 executables you can run.
---
Part 1 — Bring Up Simulation
Terminal 1 — Gazebo world
```
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo empty_world.launch.py
```
Terminal 2 — robot nodes
```
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_bringup robot.launch.py
```
Check topics:
```
ros2 topic list | grep -E '/(cmd_vel|odom)'
ros2 topic echo /odom --once
```
---
Part 2 — Run the Provided Example
Run the square-driving node:
```
ros2 run tb3_control move_square
```
---
Part 3 — Your Task: New Shape
Students create another file inside the same package:
```
cd ~/ros2_ws/src/tb3_control/tb3_control
cp move_square.py move_triangle.py
```
Edit `move_triangle.py` to make the robot trace a different path (triangle, circle, zig-zag, etc.).
Add it to `setup.py`:
```
'console_scripts': [
'move_square = tb3_control.move_square:main',
'move_triangle = tb3_control.move_triangle:main',
'odom_to_csv = tb3_control.odom_to_csv:main',
],
```
Rebuild:
```
cd ~/ros2_ws
colcon build
source install/setup.bash
```
Run:
```
ros2 run tb3_control move_triangle
```
---
Part 4 — Record Rosbag
Terminal 3:
```
ros2 bag record /cmd_vel /odom -o tb3_run_custom
```
Run your new shape controller.
Stop recording (CTRL-C).
Check:
```
ros2 bag info tb3_run_custom
```
---
Part 5 — Export CSV & Plot Exercise
1. Run the logger node:
```
ros2 run tb3_control odom_to_csv
```
2. In another terminal, play back your bag:
```
ros2 bag play tb3_run_custom
```
3. You will get `odom_log.csv` in your current directory.
---
Part 6 — Exercise: Plot Speed vs Time
Use the CSV to plot forward velocity (`vx`) vs time.
`plot_speed.py`:
```
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('odom_log.csv')
t0 = df['t_sec'].min()
df['t_rel'] = df['t_sec'] - t0
plt.plot(df['t_rel'], df['vx'])
plt.xlabel('time (s)')
plt.ylabel('linear velocity vx (m/s)')
plt.title('TurtleBot forward speed vs time')
plt.grid(True)
plt.show()
```
---
Deliverables
1. Run provided `move_square` node (screenshot)
2. Write your own shape node (screenshot + code snippet)
3. Record and inspect rosbag (`ros2 bag info`)
4. Plot velocity vs time from CSV
5. Reflection paragraph
---