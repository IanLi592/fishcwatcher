#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定时调度功能测试脚本
用于验证定时调度逻辑是否正常工作
"""

from fishc_monitor import FishCMonitor
from datetime import datetime, timedelta
import json

def test_schedule_logic():
    """测试定时调度逻辑"""
    print("=== 鱼C论坛监控定时调度测试 ===")
    
    # 创建监控实例
    monitor = FishCMonitor()
    
    # 显示当前配置
    print(f"\n当前配置:")
    print(f"- URL: {monitor.config['url']}")
    print(f"- 定时调度启用: {monitor.config.get('schedule', {}).get('enabled', False)}")
    
    if monitor.config.get('schedule', {}).get('enabled', False):
        target_time = monitor.config['schedule']['time']
        print(f"- 检查时间: 每天 {target_time}")
        
        # 计算下次检查时间
        next_check = monitor.get_next_check_time()
        if next_check:
            now = datetime.now()
            wait_seconds = (next_check - now).total_seconds()
            wait_hours = wait_seconds / 3600
            
            print(f"\n时间计算:")
            print(f"- 当前时间: {now.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"- 下次检查: {next_check.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"- 等待时间: {wait_seconds:.0f} 秒 ({wait_hours:.1f} 小时)")
            
            if wait_seconds > 86400:  # 超过24小时
                print("⚠️  等待时间超过24小时，请检查时间配置")
            elif wait_seconds < 60:  # 少于1分钟
                print("✅ 即将执行检查（1分钟内）")
            else:
                print("✅ 定时调度配置正常")
        else:
            print("❌ 无法计算下次检查时间")
    else:
        interval = monitor.config.get('check_interval', 300)
        print(f"- 检查间隔: {interval} 秒 ({interval/60:.1f} 分钟)")
        print("✅ 使用间隔模式")
    
    # 显示历史状态
    print(f"\n历史状态:")
    print(f"- 上次主题数量: {monitor.last_topic_count}")
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    test_schedule_logic()