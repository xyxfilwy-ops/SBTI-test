#!/usr/bin/env python3
"""
SBTI 情绪洞察版 - HTML 报告生成与截图工具

功能：
1. 根据测试结果生成 HTML 报告
2. 使用 Playwright 截图生成分享图片
3. 支持 12 种人格的自适应配色

设计原则（基于 UI/UX 最佳实践）：
- 极简主义：信息层级清晰，留白充足
- 颜色心理学：配色与情绪状态匹配
- 响应式设计：适配移动端
- 可访问性：符合 WCAG 对比度标准
"""

import json
import os
from datetime import datetime
from pathlib import Path

# ========== 配置 ==========
TEMPLATES_DIR = Path(__file__).parent
OUTPUT_DIR = Path(__file__).parent.parent / "output"

# ========== 报告生成器 ==========
class ReportGenerator:
    """生成 SBTI 测试报告 HTML"""
    
    def __init__(self):
        self.template_path = TEMPLATES_DIR / "report.html"
        self.colors_path = TEMPLATES_DIR / "personality-colors.json"
        self.colors = self._load_colors()
    
    def _load_colors(self):
        """加载人格配色配置"""
        with open(self.colors_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data['personalities']
    
    def generate(self, test_result: dict, output_path: str = None) -> str:
        """
        生成 HTML 报告
        
        Args:
            test_result: 测试结果数据
                - personality_id: 人格ID (如 'SEXY')
                - dimensions: 维度得分 {'energy': 87, 'valence': 67, ...}
                - interpretation: 情绪解读文本
                - suggestion: 建议数据
                - doggie_quote: Doggie 金句
        
        Returns:
            生成的 HTML 文件路径
        """
        # 获取人格配色
        personality_id = test_result.get('personality_id', 'SEXY')
        color_config = self.colors.get(personality_id, self.colors['SEXY'])
        
        # 构建报告数据
        report_data = {
            'personality': {
                'id': personality_id,
                'name_zh': color_config['name_zh'],
                'name_en': color_config['name_en'],
                'slogan': test_result.get('slogan', '行走的聚光灯'),
                'color': color_config['color'],
                'color_light': color_config['color_light'],
                'icon': color_config['icon'],
                'tags': test_result.get('tags', ['自信', '闪耀', '能量高']),
                'risk_level': test_result.get('risk_level', 'none')
            },
            'dimensions': test_result.get('dimensions', {
                'energy': {'value': 87, 'label': '能量值'},
                'valence': {'value': 67, 'label': '情绪效价'},
                'social': {'value': 87, 'label': '社交状态'},
                'control': {'value': 60, 'label': '掌控感'},
                'meaning': {'value': 100, 'label': '意义感'}
            }),
            'interpretation': test_result.get('interpretation', '你今天的状态好到发光！'),
            'suggestion': test_result.get('suggestion', {
                'strategy': '维持策略',
                'actions': [
                    {'icon': '✨', 'text': '记录今天让你开心的3件事'},
                    {'icon': '🌟', 'text': '给一个你感谢的人发消息表达感谢'},
                    {'icon': '🔥', 'text': '保持你的能量！今天做一件让你更闪耀的事'}
                ]
            }),
            'doggie_quote': test_result.get('doggie_quote', '今天也是闪闪发光的一天。')
        }
        
        # 读取 HTML 模板
        with open(self.template_path, 'r', encoding='utf-8') as f:
            html_template = f.read()
        
        # 注入数据到 HTML
        report_json = json.dumps(report_data, ensure_ascii=False, indent=2)
        html_output = html_template.replace(
            'const reportData = {',
            f'const reportData = {report_json};\n// Original template data below\nconst _templateData = {{'
        )
        
        # 输出文件
        if output_path is None:
            output_path = OUTPUT_DIR / f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_output)
        
        return str(output_path)


# ========== 截图工具 ==========
class ScreenshotTool:
    """使用 Playwright 将 HTML 报告截图"""
    
    def __init__(self):
        self.browser = None
        self.page = None
    
    async def init_browser(self):
        """初始化浏览器"""
        from playwright.async_api import async_playwright
        
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=True)
        self.page = await self.browser.new_page(
            viewport={'width': 420, 'height': 1800},
            device_scale_factor=2  # 高清截图
        )
    
    async def capture(self, html_path: str, output_path: str = None) -> str:
        """
        将 HTML 页面截图
        
        Args:
            html_path: HTML 文件路径
            output_path: 输出图片路径（默认 PNG）
        
        Returns:
            生成的图片路径
        """
        if self.browser is None:
            await self.init_browser()
        
        # 加载页面
        await self.page.goto(f'file://{os.path.abspath(html_path)}')
        
        # 等待渲染完成
        await self.page.wait_for_load_state('networkidle')
        await self.page.wait_for_timeout(500)  # 额外等待动画
        
        # 截图
        if output_path is None:
            output_path = html_path.replace('.html', '.png')
        
        await self.page.screenshot(
            path=output_path,
            full_page=True,
            type='png'
        )
        
        return output_path
    
    async def close(self):
        """关闭浏览器"""
        if self.browser:
            await self.browser.close()
        if hasattr(self, 'playwright'):
            await self.playwright.stop()


# ========== 便捷函数 ==========
def generate_report(test_result: dict, output_path: str = None) -> str:
    """
    生成 HTML 报告（同步版本）
    
    使用示例:
        result = {
            'personality_id': 'SEXY',
            'dimensions': {
                'energy': {'value': 87, 'label': '能量值'},
                'valence': {'value': 67, 'label': '情绪效价'},
                ...
            },
            'interpretation': '你今天的状态好到发光！',
            'suggestion': {...},
            'doggie_quote': '今天也是闪闪发光的一天。'
        }
        html_path = generate_report(result)
    """
    generator = ReportGenerator()
    return generator.generate(test_result, output_path)


async def generate_report_image(test_result: dict) -> str:
    """
    生成 HTML 报告并截图（异步版本）
    
    返回图片路径
    """
    # 生成 HTML
    html_path = generate_report(test_result)
    
    # 截图
    tool = ScreenshotTool()
    try:
        image_path = await tool.capture(html_path)
        return image_path
    finally:
        await tool.close()


# ========== 测试 ==========
if __name__ == '__main__':
    # 测试数据
    test_result = {
        'personality_id': 'SEXY',
        'slogan': '行走的聚光灯',
        'tags': ['自信', '闪耀', '能量高'],
        'dimensions': {
            'energy': {'value': 87, 'label': '能量值'},
            'valence': {'value': 67, 'label': '情绪效价'},
            'social': {'value': 87, 'label': '社交状态'},
            'control': {'value': 60, 'label': '掌控感'},
            'meaning': {'value': 100, 'label': '意义感'}
        },
        'interpretation': '你今天的状态<span class="interpretation-highlight">好到发光</span>！🎉<br>能量满满，情绪积极，对生活充满热情。你是朋友圈的小太阳，走哪儿都带风。',
        'suggestion': {
            'strategy': '维持策略',
            'actions': [
                {'icon': '✨', 'text': '记录今天让你开心的3件事'},
                {'icon': '🌟', 'text': '给一个你感谢的人发消息表达感谢'},
                {'icon': '🔥', 'text': '保持你的能量！今天做一件让你更闪耀的事'}
            ]
        },
        'doggie_quote': '今天也是闪闪发光的一天。你的能量，会影响身边的人。'
    }
    
    # 生成 HTML
    html_path = generate_report(test_result)
    print(f"HTML 报告已生成: {html_path}")
    
    # 尝试截图
    try:
        import asyncio
        image_path = asyncio.run(generate_report_image(test_result))
        print(f"分享图片已生成: {image_path}")
    except ImportError:
        print("Playwright 未安装，跳过截图功能")
        print("安装方法: pip install playwright && playwright install chromium")
