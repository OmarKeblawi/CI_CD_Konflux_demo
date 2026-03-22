import importlib.util
import inspect
import pathlib
import sys
import traceback


def _iter_test_files(test_root):
    return sorted(test_root.glob("test_*.py"))


def _load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _iter_test_functions(module):
    for name, obj in inspect.getmembers(module, inspect.isfunction):
        if name.startswith("test_"):
            yield name, obj


def main():
    target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "tests")
    if not target.exists() or not target.is_dir():
        print(f"ERROR: test path not found: {target}")
        return 1

    test_files = _iter_test_files(target)
    total = 0
    failed = 0

    for index, test_file in enumerate(test_files):
        module_name = f"_local_test_module_{index}"
        module = _load_module(test_file, module_name)

        for test_name, test_fn in _iter_test_functions(module):
            total += 1
            try:
                test_fn()
                print(f"PASS {test_file.name}::{test_name}")
            except Exception:
                failed += 1
                print(f"FAIL {test_file.name}::{test_name}")
                traceback.print_exc()

    print(f"\n{total - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())