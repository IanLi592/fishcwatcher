import requests
from bs4 import BeautifulSoup
import logging

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def fetch_page_content():
    """获取页面内容"""
    url = "https://fishc.com.cn/forum-400-1.html"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }
    
    try:
        print(f"正在获取页面: {url}")
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        response.encoding = 'utf-8'
        print(f"页面获取成功，状态码: {response.status_code}")
        print(f"页面大小: {len(response.text)} 字符")
        
        # 保存页面内容用于调试
        with open('page_content.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        print("页面内容已保存到 page_content.html")
        
        return response.text
    except requests.RequestException as e:
        logger.error(f"获取页面内容失败: {e}")
        return None

def parse_topic_count_correct(html_content):
    """正确解析主题数量 - 基于瀑布流布局"""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        print("\n=== 正确的主题数量解析 ===")
        
        # 方法1: 查找瀑布流容器中的主题
        waterfall_container = soup.find('ul', id='waterfall')
        if waterfall_container:
            topic_items = waterfall_container.find_all('li')
            print(f"瀑布流容器中的主题数量: {len(topic_items)}")
            
            # 验证每个li是否确实是主题
            valid_topics = []
            for i, li in enumerate(topic_items, 1):
                # 检查是否包含主题链接
                topic_link = li.find('a', href=lambda x: x and 'thread-' in x)
                if topic_link:
                    title = topic_link.get('title', '无标题')
                    print(f"主题 {i}: {title[:50]}...")
                    valid_topics.append(li)
            
            print(f"\n有效主题数量: {len(valid_topics)}")
            return len(valid_topics)
        else:
            print("未找到瀑布流容器")
            return 0
            
    except Exception as e:
        logger.error(f"解析主题数量失败: {e}")
        return 0

def parse_topic_count_old(html_content):
    """旧的解析方法 - 用于对比"""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        print("\n=== 旧解析方法对比 ===")
        
        # 方法1: 查找主题列表
        topic_elements = soup.find_all('tr', class_=['tr3', 'tr2'])
        print(f"方法1 - 找到 tr.tr3/tr2 元素: {len(topic_elements)} 个")
        
        # 方法2: 查找tbody中的tr元素
        tbody = soup.find('tbody')
        if tbody:
            topic_rows = tbody.find_all('tr')
            print(f"方法2 - tbody中的tr元素: {len(topic_rows)} 个")
            
            # 过滤掉表头和其他非主题行
            valid_topics = [tr for tr in topic_rows if tr.find('a', href=lambda x: x and 'thread-' in x)]
            print(f"方法2 - 包含thread链接的tr: {len(valid_topics)} 个")
        
        # 方法3: 直接查找包含thread链接的元素
        thread_links = soup.find_all('a', href=lambda x: x and 'thread-' in x)
        print(f"方法3 - 包含thread链接的a元素: {len(thread_links)} 个")
        
        return len(thread_links)
        
    except Exception as e:
        logger.error(f"旧解析方法失败: {e}")
        return 0

def main():
    # 获取页面内容
    html_content = fetch_page_content()
    if not html_content:
        return
    
    # 使用正确的方法解析主题数量
    correct_count = parse_topic_count_correct(html_content)
    
    # 使用旧方法对比
    old_count = parse_topic_count_old(html_content)
    
    print("\n=== 解析结果对比 ===")
    print(f"正确方法检测到的主题数量: {correct_count}")
    print(f"旧方法检测到的主题数量: {old_count}")
    
    # 检查页面标题
    soup = BeautifulSoup(html_content, 'html.parser')
    title = soup.find('title')
    if title:
        print(f"\n页面标题: {title.get_text()}")
    
    # 查找页面中显示的主题统计信息
    stats = soup.find('span', class_='xs1')
    if stats:
        print(f"页面显示的统计信息: {stats.get_text()}")

if __name__ == "__main__":
    main()