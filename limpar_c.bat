@echo off
rem Apaga do C: o que ja esta no HD externo. Rode este arquivo na pasta que esta no D:.
cd /d "%~dp0"
powershell -ExecutionPolicy Bypass -NoProfile -File "%~dp0limpar_c.ps1"
pause
