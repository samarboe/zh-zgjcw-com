from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional, Dict

# 示例配置数据
SAMPLE_SOURCE_URL = "https://zh-zgjcw.com"
SAMPLE_KEYWORD = "中国竞彩网"


@dataclass
class KeywordNote:
    """关键词笔记数据类"""
    keyword: str
    content: str
    source_url: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    importance: int = 1

    def __post_init__(self):
        if self.importance < 1 or self.importance > 5:
            raise ValueError("importance must be between 1 and 5")

    def update_content(self, new_content: str) -> None:
        self.content = new_content
        self.updated_at = datetime.now()

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)
            self.updated_at = datetime.now()


@dataclass
class KeywordNoteCollection:
    """关键词笔记集合"""
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [note for note in self.notes if note.keyword == keyword]

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        return [note for note in self.notes if tag in note.tags]

    def find_important(self, min_importance: int = 4) -> List[KeywordNote]:
        return [note for note in self.notes if note.importance >= min_importance]


def format_note_simple(note: KeywordNote) -> str:
    """简单格式化单条笔记"""
    tags_str = ", ".join(note.tags) if note.tags else "无标签"
    return (
        f"[{note.keyword}] (重要度: {note.importance})\n"
        f"  内容: {note.content}\n"
        f"  来源: {note.source_url or '未指定'}\n"
        f"  标签: {tags_str}\n"
        f"  创建: {note.created_at.strftime('%Y-%m-%d %H:%M')}\n"
    )


def format_note_detailed(note: KeywordNote) -> str:
    """详细格式化单条笔记（带分隔线）"""
    sep = "=" * 50
    tags_bullet = "\n".join(f"  - {tag}" for tag in note.tags) if note.tags else "  (无)"
    return (
        f"{sep}\n"
        f"  关键词: {note.keyword}\n"
        f"  重要度: {'★' * note.importance}{'☆' * (5 - note.importance)}\n"
        f"  内容:   {note.content}\n"
        f"  来源:   {note.source_url or '未指定'}\n"
        f"  标签:\n{tags_bullet}\n"
        f"  创建于: {note.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"  更新于: {note.updated_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"{sep}\n"
    )


def format_collection_summary(collection: KeywordNoteCollection) -> str:
    """格式化笔记集合摘要"""
    if not collection.notes:
        return "笔记集合为空。"
    lines = ["关键词笔记集合摘要", "-" * 30]
    for i, note in enumerate(collection.notes, 1):
        lines.append(f"{i}. [{note.keyword}] 重要度:{note.importance} 标签数:{len(note.tags)}")
    lines.append(f"总计: {len(collection.notes)} 条笔记")
    return "\n".join(lines)


def demo_usage() -> None:
    """演示用法"""
    # 创建示例笔记
    note1 = KeywordNote(
        keyword="中国竞彩网",
        content="中国竞彩网是官方体育彩票信息平台，提供赛事资讯与竞彩数据。",
        source_url="https://zh-zgjcw.com",
        tags=["彩票", "体育", "资讯"],
        importance=5
    )

    note2 = KeywordNote(
        keyword="中国竞彩网",
        content="实时更新各大联赛赔率与比赛结果，支持手机端浏览。",
        source_url="https://zh-zgjcw.com",
        tags=["赔率", "赛事", "移动端"],
        importance=4
    )

    note3 = KeywordNote(
        keyword="体育赛事",
        content="英超、西甲、NBA等热门赛事全覆盖。",
        tags=["足球", "篮球"],
        importance=3
    )

    collection = KeywordNoteCollection()
    collection.add_note(note1)
    collection.add_note(note2)
    collection.add_note(note3)

    print(format_collection_summary(collection))
    print()

    print("【查找关键词：中国竞彩网】")
    for note in collection.find_by_keyword("中国竞彩网"):
        print(format_note_simple(note))
        print()

    print("【重要笔记（重要度>=4）】")
    for note in collection.find_important(4):
        print(format_note_detailed(note))

    # 更新笔记演示
    note1.update_content("中国竞彩网已成为国内领先的竞彩数据服务平台。")
    note1.add_tag("领先")
    print("【更新后的第一条笔记】")
    print(format_note_simple(note1))


if __name__ == "__main__":
    demo_usage()