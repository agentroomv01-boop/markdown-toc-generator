import pytest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from toc_gen import (
    parse_headings,
    generate_toc,
    insert_toc,
    remove_toc,
    process_file,
    slugify,
)


def test_slugify():
    assert slugify("Hello World") == "hello-world"
    assert slugify("Hello_World") == "hello-world"
    assert slugify("Hello World!") == "hello-world"
    assert slugify("  Hello World  ") == "hello-world"
    assert slugify("API v2.0") == "api-v20"
    assert slugify("C++") == "c"


def test_parse_headings():
    content = """# H1
## H2
### H3
#### H4
##### H5
###### H6
Not a heading
# Another H1"""
    headings = parse_headings(content)
    assert len(headings) == 7
    assert headings[0] == (1, "H1", "h1")
    assert headings[1] == (2, "H2", "h2")
    assert headings[2] == (3, "H3", "h3")
    assert headings[3] == (4, "H4", "h4")
    assert headings[4] == (5, "H5", "h5")
    assert headings[5] == (6, "H6", "h6")
    assert headings[6] == (1, "Another H1", "another-h1")


def test_generate_toc():
    headings = [
        (1, "H1", "h1"),
        (2, "H2", "h2"),
        (3, "H3", "h3"),
        (2, "H2 Again", "h2-again"),
    ]
    toc = generate_toc(headings, 1, 3)
    assert "- [H1](#h1)" in toc
    assert "  - [H2](#h2)" in toc
    assert "    - [H3](#h3)" in toc
    assert "  - [H2 Again](#h2-again)" in toc


def test_generate_toc_level_filter():
    headings = [
        (1, "H1", "h1"),
        (2, "H2", "h2"),
        (3, "H3", "h3"),
    ]
    toc = generate_toc(headings, 2, 3)
    assert "- [H1](#h1)" not in toc
    assert "- [H2](#h2)" in toc
    assert "  - [H3](#h3)" in toc


def test_insert_toc_new():
    content = "# Hello\n## World\n"
    toc = "- [Hello](#hello)\n  - [World](#world)"
    result = insert_toc(content, toc)
    assert "<!-- toc -->" in result
    assert "<!-- tocstop -->" in result
    assert "- [Hello](#hello)" in result


def test_insert_toc_replace():
    content = """# Hello
<!-- toc -->
- [Old](#old)
<!-- tocstop -->
## World"""
    toc = "- [Hello](#hello)\n  - [World](#world)"
    result = insert_toc(content, toc)
    assert "- [Old](#old)" not in result
    assert "- [Hello](#hello)" in result
    assert "  - [World](#world)" in result


def test_remove_toc():
    content = """# Hello
<!-- toc -->
- [Hello](#hello)
<!-- tocstop -->
## World"""
    result = remove_toc(content)
    assert "<!-- toc -->" not in result
    assert "<!-- tocstop -->" not in result
    assert "- [Hello](#hello)" not in result
    assert "# Hello" in result
    assert "## World" in result


def test_process_file(tmp_path):
    file = tmp_path / "test.md"
    file.write_text("# Hello\n## World\n")
    changed, msg = process_file(file)
    assert changed
    content = file.read_text()
    assert "<!-- toc -->" in content
    assert "- [Hello](#hello)" in content
    assert "  - [World](#world)" in content


def test_process_file_idempotent(tmp_path):
    file = tmp_path / "test.md"
    file.write_text("# Hello\n## World\n")
    process_file(file)
    changed, msg = process_file(file)
    assert not changed
    assert "already up to date" in msg.lower()


def test_remove_flag(tmp_path):
    file = tmp_path / "test.md"
    file.write_text("# Hello\n<!-- toc -->\n- [Hello](#hello)\n<!-- tocstop -->\n## World\n")
    changed, msg = process_file(file, remove=True)
    assert changed
    content = file.read_text()
    assert "<!-- toc -->" not in content
    assert "Removed TOC" in msg


if __name__ == "__main__":
    pytest.main([__file__, "-v"])