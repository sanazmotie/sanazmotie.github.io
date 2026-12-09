// All the site's content lives here. Edit this file to update the website.
// Images go in assets/img/, videos in assets/media/, PDFs in assets/files/.

window.SITE = {
  profile: {
    name: "Sanaz Motie",
    role: "M.Sc. student, Automation and Control Engineering",
    school: "Politecnico di Milano",
    email: "sanaz.motie@mail.polimi.it",
    github: "https://github.com/sanazmotie",
    linkedin: "https://www.linkedin.com/in/sanaz-motie/",
    location: "Milan, Italy",
    avatar: "assets/img/avatar.jpg",
    hero: "assets/img/hero-polimi.jpg",
    typed: ["robotics", "control systems", "robot learning", "SLAM and localization", "embedded systems"],
    about: [
      "I'm an M.Sc. student in Automation and Control Engineering at Politecnico di Milano, with a B.Sc. in Electrical Engineering from Iran University of Science and Technology.",
      "I like building robots end to end: the PCB, the controller, the perception and, lately, the learning. My work so far covers real-time localization, SLAM, PID and model-based control, hardware-in-the-loop simulation and imitation learning on real robot arms.",
      "Outside my own projects I've spent years on the other side of robotics competitions, writing rules and judging teams for RoboCup and FIRA events."
    ],
    facts: [
      ["Degree", "M.Sc. Automation and Control Engineering, Politecnico di Milano"],
      ["Bachelor", "Electrical Engineering, IUST, top 4 student"],
      ["City", "Milan, Italy"],
      ["Languages", "English (TOEFL 98), Persian"],
      ["Interests", "Robotics, autonomous systems, localization, image processing"],
      ["Email", "sanaz.motie@mail.polimi.it"]
    ]
  },

  skills: [
    ["Control and estimation", ["PID", "Kalman filter", "Data fusion", "Smith predictor", "System identification"]],
    ["Modeling and simulation", ["MATLAB", "Simulink", "Simscape", "Hardware-in-the-loop", "SLDRT", "MuJoCo"]],
    ["Robotics and vision", ["ROS 2", "SLAM", "OpenCV", "LiDAR", "LeRobot", "Imitation learning"]],
    ["Embedded and hardware", ["STM32", "ESP32", "Arduino", "PLC", "Altium Designer"]],
    ["Programming", ["Python", "C", "C++", "MATLAB", "Git", "LaTeX"]]
  ],

  // cats: robotics, control, embedded, ml
  // media: {img: "..."} or {video: "..."}; without media a drawn icon (glyph) is shown
  projects: [
    { title: "Voice-controlled robot arm with imitation learning", date: "Nov 2026", context: "Mosaico Physical AI hackathon, Milan · with Ana Vuksanović and Gabriele Boscarini",
      desc: "Trained an SO-101 arm with LeRobot ACT to pack a figurine into a box and stack a cube tower. We cleaned the demonstrations, added recovery demos that start from a mistake, merged another team's data through Mosaico, and gave the robot an ElevenLabs voice agent that takes commands and checks with a camera whether it succeeded.",
      tags: ["Python", "LeRobot ACT", "Imitation learning", "ElevenLabs"], cats: ["robotics", "ml"], featured: true,
      media: { img: "assets/img/robot-arm.jpg" }, code: "https://github.com/sanazmotie/voice-robot-arm-imitation-learning" },
    { title: "Field robotics on an agricultural robot", date: "Oct 2026", context: "ENHANCE Field Robotics Bootcamp, TU Berlin and ATB",
      desc: "Path planning, path following and obstacle avoidance on a real agricultural robot with ROS 2: robot localization and TF transforms, action servers, linear and angular velocity control, LiDAR data and costmaps.",
      tags: ["ROS 2", "LiDAR", "Path planning", "Costmaps"], cats: ["robotics"], featured: true,
      media: { img: "assets/img/berlin-bootcamp.jpg", pos: "50% 60%" } },
    { title: "Balance of a Unitree G1 humanoid in MuJoCo", date: "Nov 2026", context: "Humanoid Robotics course, Politecnico di Milano",
      desc: "Studied how humanoids keep balance and walk: ZMP, support polygons, the linear inverted pendulum and stability margins, simulated on a Unitree G1 in Python and MuJoCo.",
      tags: ["Python", "MuJoCo", "ZMP", "LIPM"], cats: ["robotics", "control"],
      media: { img: "assets/img/humanoid-g1.jpg" } },
    { title: "DC motor speed control for tramway traction", date: "Jul 2026", context: "Dynamics of Electrical Machines and Drives, Politecnico di Milano · Prof. Marco Mauri",
      desc: "Modeled the electrical and mechanical dynamics of a separately excited DC motor, designed PI controllers for armature current, excitation current and speed, and built the complete drive in MATLAB/Simulink.",
      tags: ["MATLAB", "Simulink", "PI control", "Electric drives"], cats: ["control"],
      media: { img: "assets/img/tram-drive.jpg" }, code: "https://github.com/sanazmotie/DC-Motor-Speed-Control-for-Tramway-Traction" },
    { title: "Two-wheeled robot with camera-based SLAM", date: "Sep 2024", context: "B.Sc. thesis, IUST · supervised by Dr. Saeed Ebadollahi",
      desc: "Designed and built an ESP32 robot that maps unknown environments in real time with vision-based SLAM, detects AprilTags, and uses a PD controller for precise motion and positioning, with a web interface for remote control.",
      tags: ["C++", "Python", "OpenCV", "SLAM", "ESP32"], cats: ["robotics", "embedded"], featured: true,
      media: { img: "assets/img/thesis-defense.jpg" }, code: "https://github.com/sanazmotie/Hybrid-Robot-VSLAM-and-AprilTags" },
    { title: "Indoor localization with machine learning on WiFi signals", date: "Spring 2024", context: "Course project",
      desc: "Fingerprint-based indoor positioning from WiFi signal strength, comparing SVM, decision tree, KNN and random forest.",
      tags: ["MATLAB", "SVM", "KNN", "Random forest"], cats: ["ml"], glyph: "wifi",
      code: "https://github.com/sanazmotie/Machine-Learning-for-Indoor-Localization-Using-WiFi-Signals" },
    { title: "Accident alert system with live GPS tracking", date: "Winter 2024", context: "IoT project",
      desc: "ESP32 device that tracks a vehicle, detects crashes and harsh driving with an MPU6050, and sends alerts over SIM800L to a ThingsBoard dashboard.",
      tags: ["C++", "ESP32", "SIM800L", "ThingsBoard"], cats: ["embedded"], glyph: "map",
      code: "https://github.com/sanazmotie/Accident-Alert-and-GPS-Tracker-with-SIM800L" },
    { title: "Industrial controller with PID tuning and Smith predictor", date: "Fall 2023", context: "Industrial Control Systems course",
      desc: "Modeled an industrial process in MATLAB/Simulink, tuned PID controllers and added a Smith predictor to handle dead time.",
      tags: ["MATLAB", "Simulink", "PID"], cats: ["control"], glyph: "step",
      code: "https://github.com/sanazmotie/Industrial-Control-System-Project" },
    { title: "DC motor control with SLDRT and Arduino", date: "Winter 2023", context: "Hardware-in-the-loop",
      desc: "Closed-loop speed control of a real DC motor from Simulink Desktop Real-Time through an Arduino.",
      tags: ["Simulink", "SLDRT", "Arduino"], cats: ["control", "embedded"], glyph: "motor" },
    { title: "Self-balancing robot with PID control", date: "Spring 2023", context: "Design, simulation and PCB",
      desc: "Two-wheeled robot that stays upright using an MPU6050 and a PID controller adjusting motor speeds, with its own PCB designed in Altium.",
      tags: ["C++", "PID", "Altium", "MPU6050"], cats: ["control", "robotics", "embedded"], glyph: "balance",
      code: "https://github.com/sanazmotie/Self-Balancing-Robot" },
    { title: "Signal generator with selectable waveforms", date: "Spring 2023", context: "Microcontrollers",
      desc: "Function generator on an STM32 with selectable output waveforms.",
      tags: ["C", "STM32"], cats: ["embedded"], glyph: "wave" },
    { title: "Modern control paper simulation", date: "", context: "Advanced control",
      desc: "Analyzed a research paper on advanced control techniques, posed guiding questions and reproduced its results in MATLAB.",
      tags: ["MATLAB"], cats: ["control"], glyph: "step",
      code: "https://github.com/sanazmotie/Modern-Control-Paper-Simulation" },
    { title: "Image encryption and decryption", date: "", context: "Image processing",
      desc: "Image processing and encryption techniques in MATLAB.",
      tags: ["MATLAB"], cats: ["ml"], glyph: "lock",
      code: "https://github.com/sanazmotie/MATLAB-Project-Image-Encryption-and-Decryption" },
    { title: "Markov chain probabilities and stationary distribution", date: "", context: "Probability",
      desc: "Python tool that computes state probabilities after n steps and the stationary distribution of a Markov chain.",
      tags: ["Python"], cats: ["ml"], glyph: "chain",
      code: "https://github.com/sanazmotie/Markov-Chain-Probability-Calculation-and-Stationary-Distribution" },
    { title: "Autonomous maze-solving rescue robot", date: "2017 – 2018", context: "RoboCup Rescue Maze · team of two",
      desc: "Designed and built a robot that explores a maze, detects heat and visual victims, drops rescue kits, and returns to the start by the shortest path. 1st place at RoboCup Asia-Pacific 2018.",
      tags: ["C", "C#", "MPLAB", "Altium", "SolidWorks", "OpenMV"], cats: ["robotics", "embedded"], featured: true,
      media: { video: "assets/media/maze-robot.mp4" }, links: [["Team description paper (PDF)", "assets/files/rescue-maze-tdp.pdf"]] }
  ],

  research: [
    { title: "Research assistant, Control and Artificial Intelligence Lab", org: "Iran University of Science and Technology · Dr. Saeed Ebadollahi", date: "Feb 2023 – Jul 2025",
      points: ["SLAM and computer vision with OpenCV for real-time robotics", "Bluetooth Low Energy for real-time indoor localization", "Co-authored a survey on BLE indoor positioning"] }
  ],

  publications: [
    { authors: "M. Ghaemifar, S. Motie, S. M. Moosaviun, Y. Nemati, S. Ebadollahi",
      title: "Bluetooth low energy for indoor positioning: Challenges, algorithms and datasets",
      venue: "Automation in Construction, 2025", link: "https://doi.org/10.1016/j.autcon.2025.106316" }
  ],

  experience: [
    { title: "Electronics and Control Department, Team Green Mecc", org: "Politecnico di Milano · Shell Eco-marathon, battery-electric Urban Concept car", date: "Sep 2025 – present",
      points: ["Real-time control and C++ for the team's energy-efficient vehicle", "Team result at Shell Eco-marathon Europe 2026: 3rd overall in Urban Concept Battery Electric and 2nd for the Off-Track Innovation Award", "The only Europe-Africa team qualified for the 2027 world final in Qatar"] },
    { title: "Intern, Shirvan Combined Cycle Power Plant", org: "Power plant and energy systems", date: "Summer 2023" }
  ],

  // Robotics awards, as on the original site
  awards: [
    { title: "1st place", org: "RoboCup Asia-Pacific 2018, Rescue Maze League", date: "Dec 2018", icon: "trophy", gold: true },
    { title: "Best team technical challenge", org: "RoboCup Asia-Pacific 2018, Rescue Maze League", date: "Dec 2018", icon: "award" },
    { title: "Best hardware solution", org: "RoboCup Asia-Pacific 2018, Rescue Maze League", date: "Dec 2018", icon: "award" },
    { title: "2nd place", org: "RoboCup Iran Open 2018, Rescue Maze League", date: "Apr 2018", icon: "trophy", gold: true },
    { title: "Best presentation", org: "RoboCup Iran Open 2018, Rescue Maze League", date: "Apr 2018", icon: "award" },
    { title: "Top 0.5% in the national university entrance exam", org: "Mathematics and physics, of 155,250 candidates", date: "2020", icon: "school" }
  ],

  certificates: [
    { title: "Field Robotics Bootcamp", org: "Technische Universität Berlin", date: "Oct 2026" },
    { title: "Physical AI Hackathon, Physical Education Vol. 1", org: "Mosaico", date: "Nov 2026" },
    { title: "Automotive Career Competition", org: "Politecnico di Milano", date: "Apr 2026" },
    { title: "AI Career Competition", org: "Politecnico di Milano", date: "Apr 2026" },
    { title: "TOEFL iBT 98", org: "Listening 30, reading 24, speaking 23, writing 21", date: "Jan 2025" },
    { title: "Technical committee certificate", org: "Z-Tech 2024, FIRA RoboWorld Cup", date: "May 2024", img: "assets/img/ztech-certificate.jpg" },
    { title: "Understanding Prompt Engineering", org: "DataCamp", date: "Sep 2024" },
    { title: "Intermediate Python", org: "DataCamp", date: "Aug 2024" },
    { title: "Supervised Learning with scikit-learn", org: "DataCamp", date: "Aug 2024" },
    { title: "AI Hackathon", org: "MTN Irancell", date: "Dec 2023" },
    { title: "Best video presentation of summer internship", org: "Iran University of Science and Technology", date: "Sep 2023" },
    { title: "MATLAB", org: "University of Tehran", date: "2021" }
  ],

  committees: [
    { title: "Co-chair, technical committee", org: "FIRA RoboWorld Cup 2025, Tehran", date: "Spring 2025", img: "assets/img/fira-2025.jpg" },
    { title: "Organizing committee and HuroCup co-chair", org: "FIRA Eurasia Open 2024, Van, Turkey", date: "Nov 2024", img: "assets/img/fira-eurasia.jpg" },
    { title: "Organization committee", org: "FIRA RoboWorld Cup at Techolympics", date: "Fall 2024", img: "assets/img/techolympics.jpg" },
    { title: "Technical committee", org: "Z-Tech 2024 AI and Robotics Innovation, FIRA RoboWorld Cup, Canada", date: "May 2024", img: "assets/img/ztech-group.jpg", desc: "Evaluated and scored teams and checked the technical quality of the event." },
    { title: "Technical committee, Mission Impossible league", org: "FIRA Cup 2023", date: "2023", img: "assets/img/fira-2023.jpg" },
    { title: "Technical committee, Rescue and In-Situ leagues", org: "RoboCup IranOpen", date: "2021 – 2024", img: "assets/img/iranopen-2024.jpg", desc: "Rule development, scenario design and performance evaluation in line with RoboCup standards." },
    { title: "Technical committee", org: "FIRA RoboWorld Cup, Iran regional chapter", date: "Nov 2023 – Aug 2025", desc: "Setup, troubleshooting and rules compliance across leagues." }
  ],

  teaching: {
    feature: { title: "Course instructor, Digital Control Lab", org: "Iran University of Science and Technology · with Arian Hajizadeh", date: "Fall 2024 and Spring 2025",
      points: ["Digital controllers on the Arduino Due", "Controllers in continuous and discrete time, including dead-beat control", "System identification"],
      img: "assets/img/digital-lab.jpg" },
    list: [
      { title: "Lab assistant, Linear Control Lab and Industrial Control Lab", org: "IUST", date: "2024" },
      { title: "Teaching assistant, Linear Control", org: "IUST · Dr. Ebadollahi, Dr. Ganjefar", date: "Spring 2023, Spring 2024" },
      { title: "Teaching assistant, Linear Algebra", org: "IUST · Dr. Ebadollahi", date: "Fall 2023, Fall 2024" },
      { title: "Teaching assistant, Electrical Circuits II", org: "IUST · Dr. Darestani Farahani", date: "Spring and Fall 2024" },
      { title: "Teaching assistant, Instrumentation", org: "IUST", date: "Spring 2024" },
      { title: "Robotics teacher", org: "Novin Zehn", date: "Summer 2024" },
      { title: "Python bootcamp instructor", org: "scikit-learn, Matplotlib, SymPy", date: "Spring 2024" }
    ]
  }
};
