"""
===========================================================
🚀 PROJECT 6: LOG-AWARE FILE MANAGER
===========================================================
Week 6 | Final Project
A file management tool with logging, error handling,
CSV/JSON support, and custom exceptions.
===========================================================
"""

import os
import csv
import json
import shutil
import logging
from datetime import datetime
from pathlib import Path


# ─── Custom Exceptions ──────────────────────────────────

class FileManagerError(Exception):
    """Base exception for the file manager."""
    def __init__(self, message, path=None):
        super().__init__(message)
        self.path = path

class FileNotFoundErr(FileManagerError):
    """File does not exist."""
    pass

class DirectoryNotFoundErr(FileManagerError):
    """Directory does not exist."""
    pass

class FileAlreadyExistsError(FileManagerError):
    """File already exists and overwrite is disabled."""
    pass

class InvalidFormatError(FileManagerError):
    """File format is not supported or corrupt."""
    def __init__(self, message, path=None, expected_format=None):
        super().__init__(message, path)
        self.expected_format = expected_format


# ─── Logger Setup ────────────────────────────────────────

def setup_logger(name="file_manager", log_file="file_manager.log"):
    """Configure application logger."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    # Console — INFO and above
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter("%(levelname)-8s | %(message)s"))
    logger.addHandler(ch)

    # File — all levels
    fh = logging.FileHandler(log_file)
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    ))
    logger.addHandler(fh)

    return logger


# ─── File Manager ────────────────────────────────────────

class FileManager:
    """
    A log-aware file manager with support for text, CSV, and JSON files.

    Features:
        - Read/write text, CSV, and JSON files
        - Copy, move, rename, and delete files
        - Search for files by pattern
        - File info and statistics
        - All operations logged
        - Custom exceptions for error handling
        - Operation history tracking
    """

    def __init__(self, workspace=None, log_file="file_manager.log"):
        self.workspace = Path(workspace) if workspace else Path.cwd()
        self.logger = setup_logger(log_file=log_file)
        self._history = []
        self.logger.info(f"FileManager initialized — workspace: {self.workspace}")

    # ── Internal Helpers ────────────────────────────────

    def _resolve(self, path):
        """Resolve path relative to workspace."""
        p = Path(path)
        if not p.is_absolute():
            p = self.workspace / p
        return p

    def _log_operation(self, operation, path, details=None):
        """Track operation in history."""
        entry = {
            "operation": operation,
            "path": str(path),
            "timestamp": datetime.now().isoformat(),
            "details": details,
        }
        self._history.append(entry)

    def _ensure_exists(self, path):
        """Raise if file does not exist."""
        p = self._resolve(path)
        if not p.exists():
            raise FileNotFoundErr(f"File not found: {p}", str(p))
        return p

    # ── Text File Operations ────────────────────────────

    def read_text(self, path, encoding="utf-8"):
        """Read a text file and return its contents."""
        p = self._ensure_exists(path)
        try:
            content = p.read_text(encoding=encoding)
            self.logger.info(f"Read text file: {p.name} ({len(content)} chars)")
            self._log_operation("read_text", p, {"chars": len(content)})
            return content
        except UnicodeDecodeError as e:
            self.logger.error(f"Encoding error reading {p.name}: {e}")
            raise InvalidFormatError(f"Cannot decode {p.name}", str(p), "utf-8") from e

    def write_text(self, path, content, overwrite=True, encoding="utf-8"):
        """Write content to a text file."""
        p = self._resolve(path)
        if p.exists() and not overwrite:
            raise FileAlreadyExistsError(f"File exists: {p}", str(p))

        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding=encoding)
        self.logger.info(f"Wrote text file: {p.name} ({len(content)} chars)")
        self._log_operation("write_text", p, {"chars": len(content)})

    def append_text(self, path, content, encoding="utf-8"):
        """Append content to a text file."""
        p = self._resolve(path)
        with open(p, "a", encoding=encoding) as f:
            f.write(content)
        self.logger.info(f"Appended to: {p.name} ({len(content)} chars)")
        self._log_operation("append_text", p, {"chars": len(content)})

    # ── CSV Operations ──────────────────────────────────

    def read_csv(self, path, as_dict=True):
        """Read CSV file. Returns list of dicts (as_dict=True) or lists."""
        p = self._ensure_exists(path)
        try:
            with open(p, "r", newline="") as f:
                if as_dict:
                    reader = csv.DictReader(f)
                    data = list(reader)
                else:
                    reader = csv.reader(f)
                    data = list(reader)
            self.logger.info(f"Read CSV: {p.name} ({len(data)} rows)")
            self._log_operation("read_csv", p, {"rows": len(data)})
            return data
        except csv.Error as e:
            self.logger.error(f"CSV error in {p.name}: {e}")
            raise InvalidFormatError(f"Invalid CSV: {p.name}", str(p), "csv") from e

    def write_csv(self, path, data, fieldnames=None, overwrite=True):
        """Write data to CSV file. Data can be list of dicts or list of lists."""
        p = self._resolve(path)
        if p.exists() and not overwrite:
            raise FileAlreadyExistsError(f"File exists: {p}", str(p))

        p.parent.mkdir(parents=True, exist_ok=True)

        with open(p, "w", newline="") as f:
            if data and isinstance(data[0], dict):
                fieldnames = fieldnames or list(data[0].keys())
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            else:
                writer = csv.writer(f)
                writer.writerows(data)

        self.logger.info(f"Wrote CSV: {p.name} ({len(data)} rows)")
        self._log_operation("write_csv", p, {"rows": len(data)})

    # ── JSON Operations ─────────────────────────────────

    def read_json(self, path):
        """Read and parse a JSON file."""
        p = self._ensure_exists(path)
        try:
            with open(p, "r") as f:
                data = json.load(f)
            self.logger.info(f"Read JSON: {p.name}")
            self._log_operation("read_json", p)
            return data
        except json.JSONDecodeError as e:
            self.logger.error(f"JSON decode error in {p.name}: {e}")
            raise InvalidFormatError(f"Invalid JSON: {p.name}", str(p), "json") from e

    def write_json(self, path, data, overwrite=True, indent=2):
        """Write data to a JSON file."""
        p = self._resolve(path)
        if p.exists() and not overwrite:
            raise FileAlreadyExistsError(f"File exists: {p}", str(p))

        p.parent.mkdir(parents=True, exist_ok=True)

        with open(p, "w") as f:
            json.dump(data, f, indent=indent, default=str)

        self.logger.info(f"Wrote JSON: {p.name}")
        self._log_operation("write_json", p)

    # ── File Management ─────────────────────────────────

    def copy(self, src, dest):
        """Copy a file."""
        src_p = self._ensure_exists(src)
        dest_p = self._resolve(dest)
        dest_p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_p, dest_p)
        self.logger.info(f"Copied: {src_p.name} → {dest_p.name}")
        self._log_operation("copy", src_p, {"destination": str(dest_p)})

    def move(self, src, dest):
        """Move/rename a file."""
        src_p = self._ensure_exists(src)
        dest_p = self._resolve(dest)
        dest_p.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src_p), str(dest_p))
        self.logger.info(f"Moved: {src_p.name} → {dest_p.name}")
        self._log_operation("move", src_p, {"destination": str(dest_p)})

    def delete(self, path):
        """Delete a file."""
        p = self._ensure_exists(path)
        p.unlink()
        self.logger.warning(f"Deleted: {p.name}")
        self._log_operation("delete", p)

    def file_info(self, path):
        """Get file metadata."""
        p = self._ensure_exists(path)
        stat = p.stat()
        info = {
            "name": p.name,
            "path": str(p),
            "size_bytes": stat.st_size,
            "size_human": self._human_size(stat.st_size),
            "extension": p.suffix,
            "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
            "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            "is_file": p.is_file(),
        }
        self.logger.debug(f"File info: {p.name} ({info['size_human']})")
        return info

    def search(self, pattern="*", recursive=True):
        """Search for files matching a glob pattern."""
        if recursive:
            files = list(self.workspace.rglob(pattern))
        else:
            files = list(self.workspace.glob(pattern))
        self.logger.info(f"Search '{pattern}': {len(files)} files found")
        return [str(f) for f in files if f.is_file()]

    # ── Statistics & History ────────────────────────────

    @property
    def history(self):
        """Return operation history."""
        return list(self._history)

    def workspace_stats(self):
        """Get workspace statistics."""
        all_files = list(self.workspace.rglob("*"))
        files = [f for f in all_files if f.is_file()]
        dirs = [f for f in all_files if f.is_dir()]

        by_ext = {}
        total_size = 0
        for f in files:
            ext = f.suffix or "(no ext)"
            by_ext[ext] = by_ext.get(ext, 0) + 1
            total_size += f.stat().st_size

        return {
            "total_files": len(files),
            "total_dirs": len(dirs),
            "total_size": self._human_size(total_size),
            "by_extension": by_ext,
            "operations_performed": len(self._history),
        }

    def display_stats(self):
        """Pretty-print workspace statistics."""
        stats = self.workspace_stats()
        print(f"\n{'═' * 45}")
        print(f"  📊 Workspace Statistics")
        print(f"{'═' * 45}")
        print(f"  Files: {stats['total_files']}")
        print(f"  Directories: {stats['total_dirs']}")
        print(f"  Total size: {stats['total_size']}")
        print(f"  Operations: {stats['operations_performed']}")
        print(f"\n  📁 By Extension:")
        for ext, count in sorted(stats["by_extension"].items()):
            print(f"     {ext:10s} {count:>4} files")
        print(f"{'═' * 45}")

    @staticmethod
    def _human_size(size_bytes):
        """Convert bytes to human-readable size."""
        for unit in ["B", "KB", "MB", "GB"]:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"


# ─── Interactive CLI ─────────────────────────────────────

def main():
    """Interactive file manager CLI."""
    import tempfile

    # Use a demo workspace
    demo_dir = tempfile.mkdtemp(prefix="filemanager_demo_")
    fm = FileManager(workspace=demo_dir)

    print("\n🚀 Log-Aware File Manager Demo")
    print(f"   Workspace: {demo_dir}\n")

    # Demo: Create some files
    fm.write_text("readme.txt", "Welcome to the File Manager!\nThis is a demo.\n")
    fm.write_text("notes.txt", "Important notes go here.\n")

    fm.write_csv("data/students.csv", [
        {"name": "Alice", "grade": "A", "score": 95},
        {"name": "Bob", "grade": "B", "score": 82},
        {"name": "Carol", "grade": "A-", "score": 90},
    ])

    fm.write_json("data/config.json", {
        "app": "FileManager",
        "version": "1.0",
        "settings": {"theme": "dark", "auto_save": True}
    })

    # Demo: Read files
    print("\n── Text File ──")
    print(fm.read_text("readme.txt"))

    print("── CSV Data ──")
    students = fm.read_csv("data/students.csv")
    for s in students:
        print(f"  {s['name']:8s} {s['grade']:3s} {s['score']}")

    print("\n── JSON Config ──")
    config = fm.read_json("data/config.json")
    print(f"  App: {config['app']} v{config['version']}")

    # Demo: File operations
    fm.copy("readme.txt", "backup/readme_backup.txt")
    fm.append_text("notes.txt", "Added a new note.\n")

    # Demo: Search
    print("\n── Search Results ──")
    txt_files = fm.search("*.txt")
    for f in txt_files:
        print(f"  📄 {Path(f).name}")

    # Demo: File info
    print("\n── File Info ──")
    info = fm.file_info("readme.txt")
    print(f"  {info['name']}: {info['size_human']}, modified: {info['modified']}")

    # Demo: Error handling
    print("\n── Error Handling ──")
    try:
        fm.read_text("nonexistent.txt")
    except FileNotFoundErr as e:
        print(f"  ❌ {type(e).__name__}: {e}")

    try:
        fm.write_text("readme.txt", "overwrite", overwrite=False)
    except FileAlreadyExistsError as e:
        print(f"  ❌ {type(e).__name__}: {e}")

    # Stats
    fm.display_stats()

    # History
    print(f"\n📜 Operation History ({len(fm.history)} operations):")
    for entry in fm.history[-5:]:
        print(f"  {entry['operation']:15s} | {Path(entry['path']).name}")

    # Cleanup
    shutil.rmtree(demo_dir)
    print(f"\n🧹 Cleaned up demo workspace")


if __name__ == "__main__":
    main()
