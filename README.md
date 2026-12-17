# termux-cybersecurity-port-probe

A lightweight Python TCP socket port checker designed for local loopback (`127.0.0.1`) testing inside a Termux environment.

## Overview

`port_check.py` uses Python's built-in `socket` module to perform a basic TCP socket connect probe (`connect_ex`) against a list of target ports on `127.0.0.1`, reporting each port as `OPEN` or `CLOSED` within a short timeout.

## Requirements

- Python 3.x
- Termux (or any Linux/macOS/Windows environment with Python 3)

## Usage

Run with the default ports (`80`, `443`, `8080`, `8443`):

```bash
python port_check.py


``` Disclaimer```
​This script is created strictly for educational purposes, local development, and authorized lab testing on 127.0.0.1. Do not run port scanning or probing scripts against systems or networks without explicit permission.

## Example Output

![Termux Output](Screenshot_20261217_130516_Termux.jpg)

