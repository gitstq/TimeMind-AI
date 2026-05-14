#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
⏱️ TimeMind-AI - Lightweight AI Time Tracking & Productivity Analysis Engine
轻量级AI时间追踪与智能生产力分析引擎

A zero-dependency Python CLI tool for intelligent time tracking with AI-powered
insights, natural language input, and beautiful TUI dashboard.

Author: AI Agent
License: MIT
Version: 1.0.0
"""

import os
import sys
import json
import csv
import re
import time
import datetime
import hashlib
import argparse
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from collections import defaultdict

# Version info
__version__ = "1.0.0"
__author__ = "TimeMind AI Team"

# Constants
APP_NAME = "TimeMind-AI"
DATA_DIR = Path.home() / ".timemind"
DATA_FILE = DATA_DIR / "entries.json"
CONFIG_FILE = DATA_DIR / "config.json"
REPORTS_DIR = DATA_DIR / "reports"

# ANSI Colors for TUI
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_BLUE = "\033[44m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_RED = "\033[41m"

# AI Keywords for smart categorization
CATEGORY_KEYWORDS = {
    "coding": ["code", "program", "develop", "debug", "fix", "implement", "feature", "api", "backend", "frontend"],
    "meeting": ["meet", "discuss", "call", "sync", "standup", "review", "interview", "presentation"],
    "learning": ["learn", "study", "read", "research", "explore", "tutorial", "course", "document"],
    "writing": ["write", "doc", "blog", "article", "readme", "documentation", "note"],
    "design": ["design", "ui", "ux", "mockup", "prototype", "figma", "sketch", "wireframe"],
    "planning": ["plan", "organize", "schedule", "roadmap", "strategy", "estimate", "prioritize"],
    "testing": ["test", "qa", "quality", "verify", "validate", "bug", "issue"],
    "deployment": ["deploy", "release", "publish", "build", "ci", "cd", "pipeline", "server"],
    "communication": ["email", "slack", "message", "chat", "respond", "reply", "communicate"],
    "break": ["break", "lunch", "rest", "pause", "coffee", "walk", "relax"]
}

@dataclass
class TimeEntry:
    """Represents a single time tracking entry"""
    id: str
    task: str
    category: str
    tags: List[str]
    start_time: str
    end_time: Optional[str]
    duration_minutes: int
    notes: str
    created_at: str
    
    def to_dict(self) -> Dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'TimeEntry':
        return cls(**data)

class TimeMindAI:
    """Main application class for TimeMind-AI"""
    
    def __init__(self):
        self.ensure_data_dir()
        self.config = self.load_config()
        self.entries = self.load_entries()
        self.current_session: Optional[TimeEntry] = None
    
    def ensure_data_dir(self):
        """Ensure data directory exists"""
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    
    def load_config(self) -> Dict:
        """Load or create default configuration"""
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        default_config = {
            "default_tags": ["work", "personal"],
            "pomodoro_duration": 25,
            "break_duration": 5,
            "long_break_duration": 15,
            "currency": "USD",
            "hourly_rate": 0,
            "theme": "default",
            "auto_categorize": True,
            "language": "zh"
        }
        self.save_config(default_config)
        return default_config
    
    def save_config(self, config: Dict):
        """Save configuration to file"""
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    
    def load_entries(self) -> List[TimeEntry]:
        """Load time entries from file"""
        if DATA_FILE.exists():
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [TimeEntry.from_dict(e) for e in data.get('entries', [])]
        return []
    
    def save_entries(self):
        """Save time entries to file"""
        data = {
            'entries': [e.to_dict() for e in self.entries],
            'updated_at': datetime.datetime.now().isoformat()
        }
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def generate_id(self) -> str:
        """Generate unique entry ID"""
        timestamp = datetime.datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:12]
    
    def ai_categorize(self, task: str) -> Tuple[str, List[str]]:
        """AI-powered task categorization"""
        task_lower = task.lower()
        
        # Find best matching category
        best_category = "other"
        max_matches = 0
        
        for category, keywords in CATEGORY_KEYWORDS.items():
            matches = sum(1 for kw in keywords if kw in task_lower)
            if matches > max_matches:
                max_matches = matches
                best_category = category
        
        # Extract tags from task
        tags = []
        words = re.findall(r'\b\w+\b', task_lower)
        for word in words:
            if len(word) > 3 and word not in ['with', 'from', 'this', 'that', 'they', 'them']:
                for category, keywords in CATEGORY_KEYWORDS.items():
                    if word in keywords:
                        tags.append(word)
                        break
        
        return best_category, list(set(tags))[:3]  # Max 3 tags
    
    def parse_natural_language(self, input_str: str) -> Tuple[str, int]:
        """Parse natural language time input"""
        # Patterns like "2 hours", "30 minutes", "1.5h"
        patterns = [
            (r'(\d+(?:\.\d+)?)\s*h(?:our)?s?', lambda x: int(float(x) * 60)),
            (r'(\d+)\s*m(?:inute)?s?', lambda x: int(x)),
            (r'半\s*小时', lambda x: 30),
            (r'一\s*小时', lambda x: 60),
            (r'两\s*小时', lambda x: 120),
        ]
        
        duration = 0
        for pattern, converter in patterns:
            match = re.search(pattern, input_str, re.IGNORECASE)
            if match:
                duration = converter(match.group(1) if match.groups() else 0)
                input_str = re.sub(pattern, '', input_str, flags=re.IGNORECASE).strip()
                break
        
        return input_str, duration
    
    def start_timer(self, task: str, category: Optional[str] = None, 
                    tags: Optional[List[str]] = None, notes: str = ""):
        """Start a new time tracking session"""
        if self.current_session:
            print(f"{Colors.YELLOW}⚠️ 已有进行中的会话，请先停止当前会话{Colors.RESET}")
            return False
        
        # Parse natural language
        task, duration = self.parse_natural_language(task)
        
        # AI categorization if enabled
        if self.config.get('auto_categorize', True) and not category:
            category, auto_tags = self.ai_categorize(task)
            tags = list(set((tags or []) + auto_tags))
        
        entry = TimeEntry(
            id=self.generate_id(),
            task=task,
            category=category or "other",
            tags=tags or [],
            start_time=datetime.datetime.now().isoformat(),
            end_time=None,
            duration_minutes=0,
            notes=notes,
            created_at=datetime.datetime.now().isoformat()
        )
        
        self.current_session = entry
        print(f"{Colors.GREEN}▶️ 开始追踪: {Colors.BOLD}{task}{Colors.RESET}")
        print(f"   类别: {category or 'other'} | 标签: {', '.join(tags) if tags else '无'}")
        return True
    
    def stop_timer(self, notes: str = "") -> Optional[TimeEntry]:
        """Stop current time tracking session"""
        if not self.current_session:
            print(f"{Colors.YELLOW}⚠️ 没有进行中的会话{Colors.RESET}")
            return None
        
        end_time = datetime.datetime.now()
        start = datetime.datetime.fromisoformat(self.current_session.start_time)
        duration = int((end_time - start).total_seconds() / 60)
        
        self.current_session.end_time = end_time.isoformat()
        self.current_session.duration_minutes = duration
        if notes:
            self.current_session.notes = notes
        
        self.entries.append(self.current_session)
        self.save_entries()
        
        entry = self.current_session
        self.current_session = None
        
        print(f"{Colors.GREEN}⏹️ 停止追踪: {Colors.BOLD}{entry.task}{Colors.RESET}")
        print(f"   时长: {self.format_duration(duration)} | 结束时间: {end_time.strftime('%H:%M')}")
        
        return entry
    
    def add_entry(self, task: str, duration_minutes: int, category: Optional[str] = None,
                  tags: Optional[List[str]] = None, notes: str = "", date: Optional[str] = None):
        """Add a manual time entry"""
        # Parse natural language
        task, parsed_duration = self.parse_natural_language(task)
        if parsed_duration > 0:
            duration_minutes = parsed_duration
        
        # AI categorization
        if self.config.get('auto_categorize', True) and not category:
            category, auto_tags = self.ai_categorize(task)
            tags = list(set((tags or []) + auto_tags))
        
        now = datetime.datetime.now()
        if date:
            try:
                entry_date = datetime.datetime.strptime(date, '%Y-%m-%d')
                now = entry_date.replace(hour=now.hour, minute=now.minute)
            except ValueError:
                print(f"{Colors.RED}❌ 日期格式错误，使用今天{Colors.RESET}")
        
        end_time = now
        start_time = end_time - datetime.timedelta(minutes=duration_minutes)
        
        entry = TimeEntry(
            id=self.generate_id(),
            task=task,
            category=category or "other",
            tags=tags or [],
            start_time=start_time.isoformat(),
            end_time=end_time.isoformat(),
            duration_minutes=duration_minutes,
            notes=notes,
            created_at=now.isoformat()
        )
        
        self.entries.append(entry)
        self.save_entries()
        
        print(f"{Colors.GREEN}✅ 已添加记录: {Colors.BOLD}{task}{Colors.RESET}")
        print(f"   时长: {self.format_duration(duration_minutes)} | 类别: {category or 'other'}")
        return entry
    
    def format_duration(self, minutes: int) -> str:
        """Format duration in human readable format"""
        hours = minutes // 60
        mins = minutes % 60
        if hours > 0:
            return f"{hours}小时{mins}分钟" if mins > 0 else f"{hours}小时"
        return f"{mins}分钟"
    
    def get_status(self):
        """Get current tracking status"""
        if not self.current_session:
            return None
        
        start = datetime.datetime.fromisoformat(self.current_session.start_time)
        elapsed = int((datetime.datetime.now() - start).total_seconds() / 60)
        
        return {
            'task': self.current_session.task,
            'category': self.current_session.category,
            'elapsed_minutes': elapsed,
            'start_time': start.strftime('%H:%M')
        }
    
    def get_stats(self, days: int = 7) -> Dict:
        """Get time tracking statistics"""
        cutoff = datetime.datetime.now() - datetime.timedelta(days=days)
        recent_entries = [e for e in self.entries 
                         if datetime.datetime.fromisoformat(e.start_time) > cutoff]
        
        total_minutes = sum(e.duration_minutes for e in recent_entries)
        
        # Category breakdown
        by_category = defaultdict(int)
        for e in recent_entries:
            by_category[e.category] += e.duration_minutes
        
        # Daily breakdown
        by_day = defaultdict(int)
        for e in recent_entries:
            day = datetime.datetime.fromisoformat(e.start_time).strftime('%Y-%m-%d')
            by_day[day] += e.duration_minutes
        
        return {
            'total_entries': len(recent_entries),
            'total_minutes': total_minutes,
            'by_category': dict(by_category),
            'by_day': dict(by_day),
            'avg_daily': total_minutes / days if days > 0 else 0
        }
    
    def get_ai_insights(self, days: int = 7) -> List[str]:
        """Generate AI-powered productivity insights"""
        stats = self.get_stats(days)
        insights = []
        
        if stats['total_minutes'] == 0:
            return ["暂无数据，开始记录你的时间吧！"]
        
        # Productivity insights
        total_hours = stats['total_minutes'] / 60
        if total_hours < 20:
            insights.append(f"📊 过去{days}天共记录 {total_hours:.1f} 小时，建议增加时间追踪频率")
        elif total_hours > 50:
            insights.append(f"🔥 过去{days}天共记录 {total_hours:.1f} 小时，工作效率很高！")
        else:
            insights.append(f"📊 过去{days}天共记录 {total_hours:.1f} 小时，保持良好节奏")
        
        # Category insights
        if stats['by_category']:
            top_category = max(stats['by_category'].items(), key=lambda x: x[1])
            cat_hours = top_category[1] / 60
            insights.append(f"💡 主要时间投入在「{top_category[0]}」({cat_hours:.1f}小时)，占比 {(cat_hours/total_hours*100):.1f}%")
        
        # Daily average
        avg_hours = stats['avg_daily'] / 60
        if avg_hours < 4:
            insights.append(f"⏰ 日均工作 {avg_hours:.1f} 小时，建议制定更明确的每日目标")
        elif avg_hours > 8:
            insights.append(f"⚠️ 日均工作 {avg_hours:.1f} 小时，注意劳逸结合")
        
        # Pattern analysis
        if len(stats['by_day']) >= 3:
            insights.append(f"📈 在 {len(stats['by_day'])} 天中有记录，保持连续性有助于提高效率")
        
        return insights
    
    def export_csv(self, filename: Optional[str] = None) -> str:
        """Export entries to CSV"""
        if not filename:
            filename = REPORTS_DIR / f"timemind_export_{datetime.datetime.now().strftime('%Y%m%d')}.csv"
        else:
            filename = Path(filename)
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Task', 'Category', 'Tags', 'Start Time', 'End Time', 
                           'Duration (min)', 'Notes'])
            for e in self.entries:
                writer.writerow([
                    e.id, e.task, e.category, ','.join(e.tags),
                    e.start_time, e.end_time or '', e.duration_minutes, e.notes
                ])
        
        return str(filename)
    
    def export_html(self, filename: Optional[str] = None) -> str:
        """Export entries to HTML report"""
        if not filename:
            filename = REPORTS_DIR / f"timemind_report_{datetime.datetime.now().strftime('%Y%m%d')}.html"
        else:
            filename = Path(filename)
        
        stats = self.get_stats(30)
        insights = self.get_ai_insights(30)
        
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TimeMind-AI 报告</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; 
               max-width: 1200px; margin: 0 auto; padding: 20px; background: #f5f5f5; }}
        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                  color: white; padding: 30px; border-radius: 10px; margin-bottom: 20px; }}
        .stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-bottom: 20px; }}
        .stat-card {{ background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .insights {{ background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; }}
        .entries {{ background: white; padding: 20px; border-radius: 10px; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #eee; }}
        th {{ background: #f8f9fa; font-weight: 600; }}
        .tag {{ background: #e3f2fd; color: #1976d2; padding: 2px 8px; border-radius: 12px; font-size: 12px; }}
        .category {{ background: #f3e5f5; color: #7b1fa2; padding: 4px 12px; border-radius: 20px; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>⏱️ TimeMind-AI 时间追踪报告</h1>
        <p>生成时间: {datetime.datetime.now().strftime('%Y年%m月%d日 %H:%M')}</p>
    </div>
    
    <div class="stats-grid">
        <div class="stat-card">
            <h3>总记录数</h3>
            <p style="font-size: 32px; margin: 10px 0; color: #667eea;">{stats['total_entries']}</p>
        </div>
        <div class="stat-card">
            <h3>总时长</h3>
            <p style="font-size: 32px; margin: 10px 0; color: #667eea;">{stats['total_minutes']/60:.1f} 小时</p>
        </div>
        <div class="stat-card">
            <h3>日均时长</h3>
            <p style="font-size: 32px; margin: 10px 0; color: #667eea;">{stats['avg_daily']/60:.1f} 小时</p>
        </div>
    </div>
    
    <div class="insights">
        <h2>🤖 AI 智能洞察</h2>
        {''.join(f'<p>{insight}</p>' for insight in insights)}
    </div>
    
    <div class="entries">
        <h2>📋 详细记录</h2>
        <table>
            <tr><th>任务</th><th>类别</th><th>标签</th><th>时长</th><th>时间</th></tr>
            {''.join(f'''<tr>
                <td>{e.task}</td>
                <td><span class="category">{e.category}</span></td>
                <td>{' '.join(f'<span class="tag">{t}</span>' for t in e.tags)}</td>
                <td>{self.format_duration(e.duration_minutes)}</td>
                <td>{datetime.datetime.fromisoformat(e.start_time).strftime('%m-%d %H:%M')}</td>
            </tr>''' for e in reversed(self.entries[-50:]))}
        </table>
    </div>
</body>
</html>"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return str(filename)
    
    def list_entries(self, limit: int = 20, category: Optional[str] = None):
        """List recent entries"""
        entries = self.entries
        if category:
            entries = [e for e in entries if e.category == category]
        
        entries = sorted(entries, key=lambda x: x.start_time, reverse=True)[:limit]
        
        if not entries:
            print(f"{Colors.YELLOW}📭 暂无记录{Colors.RESET}")
            return
        
        print(f"\n{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{'最近记录':^80}{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*80}{Colors.RESET}\n")
        
        for e in entries:
            date_str = datetime.datetime.fromisoformat(e.start_time).strftime('%m-%d %H:%M')
            tags_str = f"[{', '.join(e.tags)}]" if e.tags else ""
            print(f"{Colors.GREEN}●{Colors.RESET} {Colors.BOLD}{e.task}{Colors.RESET} {tags_str}")
            print(f"   {Colors.DIM}类别:{Colors.RESET} {e.category} | "
                  f"{Colors.DIM}时长:{Colors.RESET} {self.format_duration(e.duration_minutes)} | "
                  f"{Colors.DIM}时间:{Colors.RESET} {date_str}")
            if e.notes:
                print(f"   {Colors.DIM}备注:{Colors.RESET} {e.notes}")
            print()
    
    def show_dashboard(self):
        """Show TUI dashboard"""
        status = self.get_status()
        stats = self.get_stats(7)
        insights = self.get_ai_insights(7)
        
        # Clear screen
        os.system('clear' if os.name != 'nt' else 'cls')
        
        # Header
        print(f"{Colors.BG_BLUE}{Colors.WHITE}{' '*80}{Colors.RESET}")
        print(f"{Colors.BG_BLUE}{Colors.WHITE}{Colors.BOLD} ⏱️ TimeMind-AI 智能时间追踪{' '*54}{Colors.RESET}")
        print(f"{Colors.BG_BLUE}{Colors.WHITE}{' '*80}{Colors.RESET}\n")
        
        # Current session
        if status:
            elapsed = status['elapsed_minutes']
            print(f"{Colors.GREEN}▶️ 当前追踪中{Colors.RESET}")
            print(f"   任务: {Colors.BOLD}{status['task']}{Colors.RESET}")
            print(f"   类别: {status['category']} | 已进行: {self.format_duration(elapsed)}")
            print(f"   开始时间: {status['start_time']}\n")
        else:
            print(f"{Colors.YELLOW}⏸️ 无进行中的追踪{Colors.RESET}\n")
        
        # Stats
        print(f"{Colors.CYAN}📊 过去7天统计{Colors.RESET}")
        print(f"   总记录: {stats['total_entries']} 条")
        print(f"   总时长: {self.format_duration(stats['total_minutes'])}")
        print(f"   日均: {self.format_duration(int(stats['avg_daily']))}\n")
        
        # Category breakdown
        if stats['by_category']:
            print(f"{Colors.CYAN}📈 类别分布{Colors.RESET}")
            for cat, mins in sorted(stats['by_category'].items(), key=lambda x: -x[1])[:5]:
                bar_len = int(mins / max(stats['by_category'].values()) * 30)
                bar = '█' * bar_len
                print(f"   {cat:12} {bar} {self.format_duration(mins)}")
            print()
        
        # AI Insights
        print(f"{Colors.MAGENTA}🤖 AI 洞察{Colors.RESET}")
        for insight in insights[:3]:
            print(f"   {insight}")
        print()
        
        # Recent entries
        print(f"{Colors.CYAN}📝 最近记录 (最近5条){Colors.RESET}")
        recent = sorted(self.entries, key=lambda x: x.start_time, reverse=True)[:5]
        for e in recent:
            date_str = datetime.datetime.fromisoformat(e.start_time).strftime('%m-%d %H:%M')
            print(f"   {date_str} | {e.task[:30]:30} | {self.format_duration(e.duration_minutes):>10}")
        
        print(f"\n{Colors.DIM}提示: 使用 'timemind start <任务>' 开始追踪 | 'timemind stop' 停止追踪{Colors.RESET}")

def main():
    parser = argparse.ArgumentParser(
        description='⏱️ TimeMind-AI - 轻量级AI时间追踪与智能生产力分析引擎',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  timemind start "开发API接口"                    # 开始追踪任务
  timemind start "2小时 编写文档"                 # 自然语言输入
  timemind stop                                   # 停止当前追踪
  timemind add "会议讨论" 60 --category meeting   # 手动添加记录
  timemind status                                 # 查看当前状态
  timemind list                                   # 列出最近记录
  timemind stats                                  # 显示统计信息
  timemind dashboard                              # TUI仪表板
  timemind export --format html                   # 导出HTML报告
  timemind insights                               # AI智能洞察
        """
    )
    
    parser.add_argument('command', choices=[
        'start', 'stop', 'add', 'status', 'list', 'stats', 
        'dashboard', 'export', 'insights', 'config'
    ], help='命令')
    parser.add_argument('args', nargs='*', help='参数')
    parser.add_argument('--category', '-c', help='任务类别')
    parser.add_argument('--tags', '-t', help='标签 (逗号分隔)')
    parser.add_argument('--notes', '-n', help='备注')
    parser.add_argument('--date', '-d', help='日期 (YYYY-MM-DD)')
    parser.add_argument('--format', '-f', choices=['csv', 'html', 'json'], 
                       default='html', help='导出格式')
    parser.add_argument('--days', type=int, default=7, help='统计天数')
    parser.add_argument('--version', '-v', action='version', version=f'%(prog)s {__version__}')
    
    args = parser.parse_args()
    
    app = TimeMindAI()
    
    if args.command == 'start':
        if not args.args:
            print(f"{Colors.RED}❌ 请提供任务名称{Colors.RESET}")
            print(f"示例: timemind start '开发API接口'")
            return
        task = ' '.join(args.args)
        tags = args.tags.split(',') if args.tags else None
        app.start_timer(task, args.category, tags, args.notes or "")
    
    elif args.command == 'stop':
        app.stop_timer(args.notes or "")
    
    elif args.command == 'add':
        if len(args.args) < 2:
            print(f"{Colors.RED}❌ 请提供任务名称和时长{Colors.RESET}")
            print(f"示例: timemind add '会议讨论' 60")
            return
        task = args.args[0]
        try:
            duration = int(args.args[1])
        except ValueError:
            print(f"{Colors.RED}❌ 时长必须是数字（分钟）{Colors.RESET}")
            return
        tags = args.tags.split(',') if args.tags else None
        app.add_entry(task, duration, args.category, tags, args.notes or "", args.date)
    
    elif args.command == 'status':
        status = app.get_status()
        if status:
            print(f"{Colors.GREEN}▶️ 当前追踪中{Colors.RESET}")
            print(f"   任务: {status['task']}")
            print(f"   类别: {status['category']}")
            print(f"   已进行: {app.format_duration(status['elapsed_minutes'])}")
            print(f"   开始时间: {status['start_time']}")
        else:
            print(f"{Colors.YELLOW}⏸️ 无进行中的追踪{Colors.RESET}")
    
    elif args.command == 'list':
        category = args.category
        limit = int(args.args[0]) if args.args else 20
        app.list_entries(limit, category)
    
    elif args.command == 'stats':
        days = args.days
        stats = app.get_stats(days)
        print(f"\n{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"{Colors.BOLD}{f'过去{days}天统计':^60}{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}\n")
        print(f"总记录数: {stats['total_entries']}")
        print(f"总时长: {app.format_duration(stats['total_minutes'])}")
        print(f"日均时长: {app.format_duration(int(stats['avg_daily']))}")
        
        if stats['by_category']:
            print(f"\n{Colors.BOLD}类别分布:{Colors.RESET}")
            for cat, mins in sorted(stats['by_category'].items(), key=lambda x: -x[1]):
                print(f"  {cat}: {app.format_duration(mins)}")
    
    elif args.command == 'dashboard':
        app.show_dashboard()
    
    elif args.command == 'export':
        if args.format == 'csv':
            filename = app.export_csv()
        elif args.format == 'html':
            filename = app.export_html()
        else:
            filename = app.export_csv()
        print(f"{Colors.GREEN}✅ 已导出到: {filename}{Colors.RESET}")
    
    elif args.command == 'insights':
        days = args.days
        insights = app.get_ai_insights(days)
        print(f"\n{Colors.MAGENTA}{'='*60}{Colors.RESET}")
        print(f"{Colors.BOLD}{f'🤖 AI 智能洞察 (过去{days}天)':^60}{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*60}{Colors.RESET}\n")
        for insight in insights:
            print(f"  {insight}")
        print()
    
    elif args.command == 'config':
        print(f"{Colors.CYAN}当前配置:{Colors.RESET}")
        for key, value in app.config.items():
            print(f"  {key}: {value}")

if __name__ == '__main__':
    main()
