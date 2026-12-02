# FOSSBot Control Interface

A Python-based graphical control interface for the FOSSBot mobile robot.
# Authors
**Borys Ovsiyenko**
**Pavel Soshko**
# The project uses ROS 2 for robot communication and Tkinter for the graphical user interface.

## Current features

- ROS 2 publisher uses `geometry_msgs/msg/Twist` messages.
- Predefined velocity is being sent to the `/cmd_vel` topic.
- Graphical control panel created with Tkinter.
- Receiving mouse commands and coordinate logging.
- Robot moves in four directions: forward, backward, left and right.
- Ability to stop the robot using the graphical control panel.
- Startup with launch file
- Configurable velocity parameters

## GUI controls

| Control | Intended action |
| --- | --- |
| ↑ Forward | Move forward |
| ↓ Backward | Move backward |
| ← Left | Turn left |
| → Right | Turn right |
| + Speed | Increase movement speed |
| STOP | Stop the robot |
| - Speed | Decrease movement speed |

Currently, GUI clicks print the selected command to the terminal, and sending it to the actual control node. Increase and descrease functions currently do not work.

## Project structure

```text
fossbot_control_interface_pkg/
├── fossbot_control_interface_pkg/
│   ├── __init__.py
│   ├── control_interface.py
│   └── control_interface_gui.py
├── launch/
│   └── control.launch.py
├── resource/
├── test/
├── LICENSE
├── package.xml
├── setup.cfg
└── setup.py
```

## Requirements

- Python 3
- ROS 2 with `rclpy`, `geometry_msgs`, `launcg` and `launch_ros`
- Tkinter
- FOSSBotEduSim repository for simulation

## Installation and usage

Clone this repository and copy `fossbot_control_interface_pkg` into the `src` directory of your ROS 2 workspace.

```bash
git clone git@github.com:barynzik/FOSSBot_Control_Interface.git
```

From the ROS 2 workspace, build the package and source the workspace:

```bash
colcon build --symlink-install --packages-select fossbot_control_interface_pkg
source install/setup.bash
```

### Run the Gazebo simulation

```bash
ros2 launch fossbot_educational_description single.launch.py
```

### Run the control interface

While the simulator running, open a second terminal in the ROS 2 environment:

```bash
source install/setup.bash
ros2 launch fossbot_control_interface_pkg control.launch.py
```
The launch file automatically starts the ROS 2 controller with the GUI panel and sets the velocity parameters from launch file.

### Parameter configuration
Linear and rotational velocity values can be modified directly in the launch/control.launch.py file. Parameters for stop command do not exist. They can be modified directly in the control node.

### Robot control

For now, you can use the graphical control panel to move the robot forward, backward, turn left or right, and stop its movement.