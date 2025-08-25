@echo off
echo 安装鱼C论坛监控工具依赖...
echo.

cd /d "%~dp0.."
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo.
echo 依赖安装完成！
echo 现在可以运行 scripts\start_monitor.bat 启动监控
pause