# Computer Hardware, Operating System & File Basics — Study Notes

## 1. Core Hardware Components

- **CPU (Central Processing Unit):** Executes program instructions and arithmetic/logic operations.
- **RAM (Random Access Memory):** Fast, volatile memory storing active programs and data while powered on.
- **Storage (SSD / HDD):** Non-volatile storage holding the OS, applications, source code, and datasets.
- **GPU (Graphics Processing Unit):** Parallel processor widely used for AI/ML matrix workloads and rendering.
- **I/O & Network Interfaces:** Keyboard, display, USB peripherals, Ethernet/Wi-Fi adapters.

## 2. Operating System (OS) Role

- Manages CPU scheduling, memory allocation, storage filesystems, drivers, and user permissions.
- Provides a shell/CLI (`PowerShell`, `cmd`, `bash`) and GUI for interacting with system resources.

## 3. File System & Good Organization

- **Absolute path** (e.g., `C:\Users\<user>\projects\week1\README.md`) starts from the drive root.
- **Relative path** (e.g., `.\outputs\day2_env_check.txt` or `..\README.md`) starts from the current directory.
- Keep source code, outputs, documentation, and secrets (`.env`, excluded via `.gitignore`) cleanly separated.
- Use lowercase, hyphen-separated folder and file names for cross-platform compatibility with Git and Linux servers.
