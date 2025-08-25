@echo off
echo 启动鱼C论坛闪拍定时监控（每天9点执行）...
echo 当前配置：每天上午9:00执行检查
echo 按 Ctrl+C 可以停止监控
echo.
cd /d "%~dp0.."
python fishc_monitor.py
pause