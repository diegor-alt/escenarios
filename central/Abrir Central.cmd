@echo off
chcp 65001 >nul
title Central Exorion
start "" "http://localhost:4747"
node "%~dp0Central\central.mjs"
pause
