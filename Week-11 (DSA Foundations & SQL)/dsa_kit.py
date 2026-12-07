"""dsa_kit: helper module for DataraFlow Data Structures & Algorithms"""

import sys
import copy

def check(fn, tests, name=None, compare=None, verbose=False):
    """Run tests for fn. tests is a list of (args, expected) tuples."""
    name = name or getattr(fn, "__name__", "function")
    passed = 0
    for i, (args, expected) in enumerate(tests):
        call_args = args if isinstance(args, tuple) else (args,)
        try:
            got = fn(*copy.deepcopy(call_args))
        except NotImplementedError:
            print(f"{name}: not implemented yet. Replace the raise NotImplementedError")
            return False
        except Exception as err:
            print(f"{name}: {passed}/{len(tests)} tests passed")
            print(f"✘ {name}({call_args}) crashed with {type(err).__name__}: {err}")
            return False
        
        is_ok = compare(got, expected) if compare else (got == expected)
        if is_ok:
            passed += 1
            if verbose:
                print(f"✔ {name}({call_args}) == {expected}")
        else:
            print(f"{name}: {passed}/{len(tests)} tests passed")
            print(f"✘ {name}({call_args}) expected {expected!r}, got {got!r} instead")
            return False

    print(f"{name}: All {len(tests)} tests passed!")
    return True

def callout(text, kind="info"):
    from IPython.display import HTML
    colors = {
        "info": "#e8f4fd",
        "warning": "#fff4e5",
        "key": "#edf7ed"
    }
    bg = colors.get(kind, "#f0f0f0")
    return HTML(f"<div style='background:{bg}; padding:10px; border-radius:5px; margin:10px 0;'>{text}</div>")

print("dsa_kit loaded · Python", sys.version.split()[0])
