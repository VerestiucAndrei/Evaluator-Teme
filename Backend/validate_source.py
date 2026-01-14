from pathlib import Path

FORBIDDEN_HEADERS = {
    "<fstream>",
    "<filesystem>",
    "<dirent.h>",
    "<sys/stat.h>",
    "<sys/socket.h>",
    "<netinet/in.h>",
    "<arpa/inet.h>",
    "<winsock2.h>",
    "<windows.h>",
    "<unistd.h>",
    "<dlfcn.h>",
}

FORBIDDEN_TOKENS = {
    "system(",
    "popen(",
    "_popen(",
    "fork(",
    "exec",
    "CreateProcess",
    "LoadLibrary",
    "dlopen",
    "asm",
    "__asm__",
}


def validate_cpp_source(source_path: Path) -> bool:
    # Returns True is source code is allowed, False otherwise

    try:
        code = source_path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return False

    # Check forbidden headers
    for header in FORBIDDEN_HEADERS:
        if f"#include {header}" in code:
            return False

    # Check forbidden function / keyword usage
    for token in FORBIDDEN_TOKENS:
        if token in code:
            return False

    return True
