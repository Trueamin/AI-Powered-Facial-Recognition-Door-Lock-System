# AI-Powered Facial Recognition Smart Door Lock (Raspberry Pi)

This project implements an intelligent **smart door access control system** that uses **Facial Recognition** to securely authenticate authorized individuals and automatically unlock the door. The system runs on a **Raspberry Pi**, combining computer vision (ML/DL) with physical hardware control (GPIO/Relay) to create a real-world security solution.

## 💡 How It Works

The system continuously monitors the entrance through a webcam, operating in a seamless authentication loop:

1.  **Image Input:** Captures real-time video frames from the webcam.
2.  **Face Detection & Recognition:** Uses powerful ML/DL algorithms to detect faces in the frame.
3.  **Authentication:** Compares the detected face against a database of authorized faces.
4.  **Access Granted:** If a match is confirmed, an electrical signal is sent to the physical lock.
5.  **Physical Control:** A **Relay Module** connected to the Raspberry Pi controls the electric door strike/lock.

---

## 🛠️ Technology Stack

| Component | Technology / Library | Role |
| :--- | :--- | :--- |
| **Programming Language** | Python | Core logic and scripting. |
| **Face Recognition** | `face_recognition`, `OpenCV` | Algorithms for accurate face detection and comparison. |
| **Webcam Access** | `OpenCV (cv2)` | Handling real-time video stream input from the camera. |
| **Hardware Control** | Raspberry Pi (GPIO), Relay Module | Sending the electrical signal to unlock the physical door. |
| **Naming Suggestion** | `main.py`, `relay_controller.py` | Recommended file names for better clarity. |

---

## 🔌 Hardware Integration (Physical Lock Control)

To enable the physical control of the door, the system interfaces with dedicated hardware components via the **Raspberry Pi's GPIO pins**.

### Key Components:

1.  **Raspberry Pi:** The micro-controller running the recognition script and sending low-voltage signals.
2.  **Relay Module:** **Crucial** component that isolates the Pi's low voltage from the higher voltage/current required by the lock. It acts as an electrical **switch**.
3.  **Electric/Magnetic Lock (Door Strike):** The physical locking mechanism that unlocks when the relay is activated.

### Control Flow:

1.  Face is **recognized and authorized** by the Python script.
2.  The script sends a signal to a specific **GPIO pin** on the Raspberry Pi.
3.  The **Relay Module** switches its main circuit on.
4.  The **Electric Lock** activates and **unlocks** momentarily.

---

## 📦 Prerequisites

### 1. Hardware Setup

* **Raspberry Pi (Model 3/4 or higher):** Required for code execution and GPIO control.
* **Webcam:** Must be positioned clearly to capture faces at the door.
* **Relay Module:** Essential for safe operation of the lock.
* **Electric Lock/Door Strike:** The physical locking mechanism.

### 2. Software Dependencies

Install the necessary Python libraries.

```bash
# Install core Python libraries
pip install face_recognition opencv-python
# You might also need the RPi.GPIO library for hardware control
# pip install RPi.GPIO
```
## 🚀 Getting Started

### 1.Prepare Faces: Place images of authorized faces in a designated directory (e.g., /authorized_faces). The script will use these to create encodings.

### 2.Run the System: Execute your main script.

```bash
python MainDoorAccess.py
```

### 3.Test Access: Present an authorized face to the camera. The relay should activate, and the lock should open momentarily.
