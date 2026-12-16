# System Health & Telemetry Monitor

System health and Telemetry Monitor is a Python program for collecting, managing, and viewing telemetric data of any 
given **Windows** computer (other operating systems are currently not supported).  
The CLI makes it easy to configure which telemetry should be displayed, logged, or labeled. 

## Installation

1. In the releases' [tab](https://github.com/Deadlyboy834/system-health-and-telemetry-monitor/releases/tag/1.0.0), 
download "SystemHealthMonitor.zip" and extract it to the desired folder (this will be where the program will live 
forever, so choose carefully).
2. Doubleclick "SystemHealthMonitor.exe" to start the app and authorizes it through UAC if necessary. 
3. (Optional) create a desktop or start menu shortcut. You are done!

> *Note: Docker is not supported*

### Versions

**IMPORTANT NOTE:** these **exact** components may **NOT** be necessary for the application to work correctly

- **Operating System (OS)**: Windows 11 (Tested on Windows 11 Education, 25H2, Build 26200.10251) 
- **Python:** (`3.14.5`)
- **PyInstaller:** (`6.22.3`) - Packaging project into one .exe file
- **psutil:** (`7.2.2`) - Collect telemetry from Windows' computer
- **Rich:** (`15.0.0`) - Formatting terminal output


## Usage Guide

### Commands

- Press **Enter** to confirm a command
- **Navigate:** 
  - Use the available commands <u>**name**</u> (NOT NUMBERS) displayed in the "Commands List"
  - The commands are **case-sensitive**
  - Enter nothing in other to go back to the previous directory
    | Commands List | Valid Commands | Invalid Commands |
    | --- | --- | --- |
    | 1. Warning Thresholds | "Warning Thresholds" | "1" |
    | 2. Resource Usage Levels | "Resource Usage Levels" | "warning thresholds" | 
    | 3. Telemetry Settings | "Telemetry Settings" | "3. Telemetry Settings" | 
    | 4. Input Settings | "Input Settings" | "Input" |
    | | ""| | 
- **Updating Fields:**
  - The new value must be of the **same type** as displayed (e.g. String → Operating system, Boolean → True)
  - Any value of the wrong type will be **discarded silently**
  - After a value has been entered, the program will automatically navigate back to the previous directory
  - Booleans accepts only "True" or "False" **(case-sensitive)**
- **Exit:**
  - Enter `exit` on any page to exit the program
  - The new configuration will be saved automatically
  
### Logs

- Navigate to the .exe folder, then data, and open data_telemetry.csv  
- The logs are organized in ascending order (latest entry last)
- Logs are **never** deleted automatically
- Delete old logs by opening them using **notepad** or **Excel**

### Configuration

* **`warning_thresholds`**: Different thresholds for categorizing **system's status** using **system's number**
  (incorporate RAM, DISK, and CPU usage to score criticality levels). Once system's number is above a threshold, the
  program's show the next status
  * **Example:**
    * If `normal threshold == 3 and current system's number == 2`
    * Then system's status is `NORMAL`
* **`resource_usage_levels`**: Display different strings for different thresholds levels (e.g. `n` instead of `NORMAL`)
* **`telemetry`**
  * `update_frequency`: The interval between each logging and data collection (seconds)
  * `ui_refresh_frequency`: The UI refresh rate (times per second)
  * **`fields`**: Determine which fields should be displayed, logged, and their labels
    * Each `field` has 3 attributes:
      * **`label`**: The displayed name in Command Lists, valid navigational inputs, and telemetry display
      * **`user`**: Whether the field should be displayed in telemetry table
      * **`log`**: Whether the field should be logged
    * **`cpu_usage_percentage`**
    * **`ram_usage_percentage`**
    * **`disk_usage_percentage`**
    * **`system_uptime`**
    * **`system_host_name`**
    * **`system_os`**
    * **`num_cpu_cores`**
    * **`total_ram`** 
    * **`disk_capacity`**
    * **`status_number`** 
    * **`system_status`**
    * **`timestamp`**
  * `logs_initialized`: **SHOULD ABSOLUTELY NEVER BE MODIFIED. THIS COULD WIPE YOUR ENTIRE LOG**

* **`input`**
  * `cursor_refresh_rate`: Not used for now