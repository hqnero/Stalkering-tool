# Stalker Tool

A small, English-only console application for quick access to public OSINT resources.

## Features

1. World webcams through GeoCam
2. IP lookup, domain/DNS lookup, and public search links
3. Official Nmap website
4. Evil PDF GitHub repository
5. Exit

## Run

### Windows

Install Python 3.10 or newer, then double-click `run.bat`.
You can also open PowerShell in this folder and run:

```powershell
python main.py
```

If `python` is not recognized in PowerShell, install Python and enable the
option to add it to PATH. The batch launcher also tries the `py -3` launcher.

### Linux and macOS

Install Python 3.10 or newer. From a terminal opened in the project folder run:

```sh
chmod +x run.sh
./run.sh
```

Or run it directly without changing permissions:

```sh
python3 main.py
```

## Requirements

- Python 3.10 or newer
- Internet access for OSINT and browser features

No third-party Python packages are required.

## Safety

The application does not download, execute, or generate PDF payloads. It only opens public browser pages and performs read-only lookup requests.
