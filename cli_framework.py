class Arg:
    def __init__(s, name, short=None, type=str, default=None, required=False, help=""):
        s.name=name;s.short=short;s.type=type;s.default=default;s.required=required;s.help=help
class Command:
    def __init__(s, name, handler, args=None, help=""):
        s.name=name;s.handler=handler;s.args=args or[];s.help=help
class CLI:
    def __init__(s, name="app", version="1.0.0"):
        s.name=name;s.version=version;s.commands={}
    def command(s, name, args=None, help=""):
        def decorator(fn):
            s.commands[name] = Command(name, fn, args or [], help); return fn
        return decorator
    def parse(s, argv):
        if not argv: return None, {}
        cmd_name = argv[0]; cmd = s.commands.get(cmd_name)
        if not cmd: return None, {}
        parsed = {a.name: a.default for a in cmd.args}; i = 1
        while i < len(argv):
            arg = argv[i]
            if arg.startswith("--"):
                key = arg[2:]; val = argv[i+1] if i+1 < len(argv) else True
                for a in cmd.args:
                    if a.name == key: parsed[key] = a.type(val) if isinstance(val, str) else val; break
                i += 2
            elif arg.startswith("-"):
                key = arg[1:]
                for a in cmd.args:
                    if a.short == key: parsed[a.name] = a.type(argv[i+1]) if i+1<len(argv) else True; break
                i += 2
            else: i += 1
        return cmd, parsed
    def run(s, argv):
        cmd, args = s.parse(argv)
        if cmd: return cmd.handler(**args)
        return f"Unknown command. Available: {', '.join(s.commands)}"
def demo():
    cli = CLI("myapp", "1.0.0")
    @cli.command("greet", [Arg("name", "n", str, "World"), Arg("count", "c", int, 1)])
    def greet(name="World", count=1): return f"Hello {name}! " * count
    @cli.command("add", [Arg("a", type=int, default=0), Arg("b", type=int, default=0)])
    def add(a=0, b=0): return f"{a} + {b} = {a + b}"
    tests = [["greet","--name","Alice","--count","2"],["add","--a","3","--b","4"],["unknown"]]
    for argv in tests: print(f"  {' '.join(argv):30s} -> {cli.run(argv)}")
if __name__ == "__main__": demo()
