@echo off
cd /d "%~dp0"
python appy.py
if errorlevel 1 pause
