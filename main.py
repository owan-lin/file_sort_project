from pathlib import Path
import re
import shutil


INPUT_DIR = Path("data/input")
OUTPUT_BASE_DIR = Path("data/output")


def format_lesson_number(lesson_input: str) -> int:
    lesson_input = lesson_input.strip()

    if not lesson_input.isdigit():
        raise ValueError("输入必须是纯数字，比如 13")

    lesson_number = int(lesson_input)

    if lesson_number <= 0:
        raise ValueError("讲次必须大于 0")

    return lesson_number


def scan_all_files(root_dir: Path) -> list[Path]:
    all_files = []

    if not root_dir.exists():
        print(f"输入目录不存在：{root_dir}")
        return all_files

    for path in root_dir.rglob("*"):
        if path.is_file():
            all_files.append(path)

    return all_files


def is_target_lesson_file(file_path: Path, lesson_number: int) -> bool:
    file_name = file_path.name.lower()

    if "workbook" in file_name:
        return False

    patterns = [
        rf"l\s*{lesson_number}(?!\d)",
        rf"lesson\s*{lesson_number}(?!\d)",
    ]

    for pattern in patterns:
        if re.search(pattern, file_name):
            return True

    return False


def print_matched_files(matched_files: list[Path], root_dir: Path) -> None:
    if not matched_files:
        print("没有找到命中文件。")
        return

    print("命中文件列表：")
    print("-" * 50)

    for index, file_path in enumerate(matched_files, start=1):
        relative_path = file_path.relative_to(root_dir)
        print(f"{index}. 文件名：{file_path.name}")
        print(f"   路径：{relative_path}")
        print("-" * 50)


def create_output_folder(base_dir: Path, lesson_number: int) -> Path:
    output_dir = base_dir / f"L{lesson_number}"
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def copy_matched_files(matched_files: list[Path], output_dir: Path) -> None:
    for file_path in matched_files:
        target_path = output_dir / file_path.name
        shutil.copy2(file_path, target_path)


def main():
    user_input = input("请输入讲次数字：")

    try:
        lesson_number = format_lesson_number(user_input)
    except ValueError as e:
        print("输入错误：", e)
        return

    all_files = scan_all_files(INPUT_DIR)

    matched_files = []
    for file_path in all_files:
        if is_target_lesson_file(file_path, lesson_number):
            matched_files.append(file_path)

    output_dir = create_output_folder(OUTPUT_BASE_DIR, lesson_number)
    copy_matched_files(matched_files, output_dir)

    print()
    print(f"本次目标讲次：L{lesson_number}")
    print(f"共扫描到 {len(all_files)} 个文件")
    print(f"命中文件数：{len(matched_files)}")
    print(f"输出文件夹：{output_dir}")
    print("命中文件已复制完成。")
    print()

    print_matched_files(matched_files, INPUT_DIR)


if __name__ == "__main__":
    main()