from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    url: str
    note: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def formatted_output(self) -> str:
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return (
            f"关键词: {self.keyword}\n"
            f"来源URL: {self.url}\n"
            f"笔记: {self.note}\n"
            f"标签: {tag_str}\n"
            f"创建时间: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
        )


def format_notes_batch(notes: List[KeywordNote]) -> str:
    result_parts = []
    for i, note in enumerate(notes, 1):
        header = f"--- 笔记 #{i} ---"
        body = note.formatted_output()
        result_parts.append(f"{header}\n{body}")
    return "\n".join(result_parts)


def filter_notes_by_keyword(notes: List[KeywordNote], keyword: str) -> List[KeywordNote]:
    return [note for note in notes if keyword.lower() in note.keyword.lower()]


def filter_notes_by_tag(notes: List[KeywordNote], tag: str) -> List[KeywordNote]:
    return [note for note in notes if tag.lower() in [t.lower() for t in note.tags]]


def create_default_notes() -> List[KeywordNote]:
    sample_url = "https://zhweb-leyu.com.cn"
    return [
        KeywordNote(
            keyword="乐鱼体育",
            url=sample_url,
            note="乐鱼体育平台官方网站入口，提供体育赛事资讯与娱乐服务。",
            tags=["体育", "娱乐", "官网"],
        ),
        KeywordNote(
            keyword="乐鱼体育 APP",
            url=sample_url + "/app",
            note="乐鱼体育移动端下载页面，支持 iOS 和 Android 系统。",
            tags=["APP", "下载"],
        ),
        KeywordNote(
            keyword="乐鱼体育注册",
            url=sample_url + "/register",
            note="注册乐鱼体育账号，参与体育竞猜和互动活动。",
            tags=["注册", "账号", "体育"],
        ),
    ]


def print_notes(notes: List[KeywordNote]) -> None:
    print(format_notes_batch(notes))


def main():
    all_notes = create_default_notes()

    print("===== 全部关键词笔记 =====")
    print_notes(all_notes)

    print("\n===== 过滤：包含'乐鱼体育'的笔记 =====")
    filtered = filter_notes_by_keyword(all_notes, "乐鱼体育")
    print_notes(filtered)

    print("\n===== 过滤：标签包含'体育'的笔记 =====")
    filtered = filter_notes_by_tag(all_notes, "体育")
    print_notes(filtered)


if __name__ == "__main__":
    main()