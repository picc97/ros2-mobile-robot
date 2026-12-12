# ros2-mobile-robot

Learning project: a mobile robot built with ROS 2, developed first in
simulation (Gazebo) and later on real hardware.

## Goals
- ROS 2 fundamentals: nodes, topics, services, actions, TF2
- Differential-drive robot in simulation with lidar, camera and IMU
- Autonomous navigation with SLAM Toolbox and Nav2
- Computer vision with OpenCV: object detection and following
- Later: real hardware with micro-ROS on an RTOS

## Environment
- Windows + WSL2 (Ubuntu <version>)
- ROS 2 <distro>
- Gazebo

## Roadmap
- [ ] Week 1: ROS 2 basics
- [ ] Week 2: robot simulation
- [ ] Week 3: SLAM and navigation
- [ ] Week 4: computer vision
- [ ] Next: hardware and RTOS

## Build
```bash
cd ~/ros2-mobile-robot
colcon build
source install/setup.bash
```

## Status
Work in progress. Demo GIFs and videos will be added here.