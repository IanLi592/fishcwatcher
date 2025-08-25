# 鱼C论坛闪拍监控工具

这是一个用于监控鱼C论坛闪拍页面主题数量变化的工具，当检测到变化时会通过邮件或微信发送通知。

## 功能特点

- 定期监控鱼C论坛闪拍页面
- 检测主题数量变化
- 支持邮件通知
- 支持企业微信机器人通知
- **🕘 支持定时调度**（每天固定时间检查）
- 可配置检查间隔
- 自动保存监控状态
- 详细的日志记录

## 安装依赖

### 方法1: 使用安装脚本（推荐）
双击运行 `install_dependencies.bat` 文件，脚本会自动安装所需依赖。

### 方法2: 手动安装
如果遇到pip路径问题，请使用以下命令：
```bash
python -m pip install requests beautifulsoup4 lxml
```

### 方法3: 传统方式
```bash
pip install -r requirements.txt
```

**注意**: 如果遇到 "Fatal error in launcher" 错误，请使用方法1或方法2。

## 配置说明

1. 编辑 `config.json` 文件
2. 根据需要启用邮件或微信通知
3. 填写相应的配置信息

### 邮件配置

- `enabled`: 是否启用邮件通知
- `smtp_server`: SMTP服务器地址
- `smtp_port`: SMTP端口
- `sender_email`: 发送者邮箱
- `sender_password`: 邮箱授权码（不是登录密码）
- `receiver_email`: 接收者邮箱

### 微信配置

- `enabled`: 是否启用微信通知
- `webhook_url`: 企业微信机器人的Webhook地址

### 定时调度配置

- `schedule.enabled`: 是否启用定时调度（true/false）
- `schedule.time`: 每天执行检查的时间（格式："HH:MM"，如"09:00"）
- `schedule.timezone`: 时区设置（默认："Asia/Shanghai"）

**注意**: 启用定时调度后，程序将每天在指定时间执行一次检查，而不是按间隔持续检查。

## 使用方法

### 方法1: 定时调度模式（推荐）
双击 `start_scheduled_monitor.bat` 启动定时监控
- 每天上午9:00自动执行检查
- 适合长期监控，资源占用少
- 程序会一直运行，等待到指定时间执行

### 方法2: 间隔模式
双击 `start_monitor.bat` 启动间隔监控
- 每5分钟检查一次（可在config.json中修改）
- 适合需要频繁检查的场景

### 方法3: 直接运行
```bash
python fishc_monitor.py
```
根据config.json中的schedule.enabled设置自动选择模式

## 获取企业微信机器人

1. 在企业微信群中添加机器人
2. 获取Webhook地址
3. 将地址填入配置文件

## 获取QQ邮箱授权码

1. 登录QQ邮箱
2. 设置 -> 账户
3. 开启SMTP服务
4. 获取授权码

## 注意事项

- 请合理设置检查间隔，避免对服务器造成压力
- 首次运行会创建默认配置文件
- 监控状态会自动保存，重启后会继续之前的状态
- 日志文件为 `fishc_monitor.log`

## Linux服务器部署

### 🐧 Linux环境安装

1. **安装依赖**
```bash
# 设置脚本权限
chmod +x *.sh

# 安装Python依赖
./install_dependencies.sh
```

2. **配置文件**
编辑 `config.json` 配置通知方式（与Windows版本相同）

### 🚀 运行方式

#### 方法1: 前台运行
```bash
./start_monitor.sh
```

#### 方法2: 定时调度模式
```bash
./start_scheduled_monitor.sh
```

#### 方法3: 后台运行（推荐）
```bash
# 启动后台监控
./run_background.sh

# 检查运行状态
./check_status.sh

# 停止监控
./stop_monitor.sh
```

### 🔧 系统服务（可选）

如果需要开机自启和系统级管理：

```bash
# 安装systemd服务
sudo ./install_service.sh

# 启用开机自启
sudo systemctl enable fishc-monitor

# 启动服务
sudo systemctl start fishc-monitor

# 查看状态
sudo systemctl status fishc-monitor

# 查看日志
sudo journalctl -u fishc-monitor -f
```

### 📋 Linux管理命令

| 脚本 | 功能 |
|------|------|
| `install_dependencies.sh` | 安装Python依赖 |
| `start_monitor.sh` | 前台启动监控 |
| `start_scheduled_monitor.sh` | 定时调度启动 |
| `run_background.sh` | 后台启动监控 |
| `stop_monitor.sh` | 停止后台监控 |
| `check_status.sh` | 检查运行状态 |
| `install_service.sh` | 安装systemd服务 |

### 💡 Linux部署建议

- **开发测试**: 使用前台运行模式
- **生产环境**: 使用systemd服务模式
- **临时监控**: 使用后台运行模式
- **定时检查**: 启用定时调度功能

## 故障排除

### Windows环境
1. 如果无法获取页面内容，检查网络连接
2. 如果邮件发送失败，检查SMTP配置和授权码
3. 如果微信通知失败，检查Webhook地址是否正确
4. 如果pip安装失败，使用 `python -m pip install` 命令

### Linux环境
1. 权限问题：确保脚本有执行权限 `chmod +x *.sh`
2. Python环境：确保安装了Python3和pip3
3. 依赖安装：运行 `./install_dependencies.sh` 安装依赖
4. 服务问题：使用 `./check_status.sh` 检查状态
5. 日志查看：`tail -f fishc_monitor.log` 查看实时日志