# Task 2: Keystroke Logging Simulation

### Project Overview
The objective of this project is to simulate a basic keylogger in a controlled environment. This helps in understanding how keyboard inputs are intercepted by malware and highlights the security risks associated with such attacks.

### Technical Requirements
* **Language:** Python 3.x
* **Library:** `pynput` (`pip install pynput`)
* **Environment:** Tested in a safe, local environment.

### Key Features
1. **Keystroke Monitoring:** Captures every key pressed by the user.
2. **Log File Generation:** Automatically saves all keystrokes into a `keylog.txt` file.
3. **Special Key Handling:** Properly formats special keys like Space, Enter, and Shift.
4. **Listener Control:** The program can be safely stopped by pressing the `Esc` key.

### Risk Analysis & Mitigation
Keyloggers pose a significant threat to cybersecurity. Key risks include:
* **Credential Theft:** Passwords and usernames can be stolen.
* **Privacy Breach:** Personal conversations and emails can be exposed.
* **Mitigation:** To protect against keyloggers, users should use Antivirus/EDR solutions, Two-Factor Authentication (2FA), and Virtual Keyboards for sensitive data.

### How to Run
1. Install the required library: `pip install pynput`.
2. Run the script: `python keylogger.py`.
3. Type text in any application (e.g., Notepad).
4. Review the captured logs in the `keylog.txt` file.