#!/usr/bin/env python3
"""CLI framework — argument parsing, commands, help generation."""
import sys

class Arg:
    def __init__(self,name,type=str,default=None,help="",required=False,flag=False):
        self.name=name;self.type=type;self.default=default;self.help=help;self.required=required;self.flag=flag

class Command:
    def __init__(self,name,fn,help=""): self.name=name;self.fn=fn;self.help=help;self.args=[]
    def add_arg(self,*a,**kw): self.args.append(Arg(*a,**kw)); return self

class CLI:
    def __init__(self,name,version="1.0"): self.name=name;self.version=version;self.commands={}
    def command(self,name,help=""):
        def decorator(fn): cmd=Command(name,fn,help); self.commands[name]=cmd; return cmd
        return decorator
    def run(self,argv=None):
        argv=argv or sys.argv[1:]
        if not argv or argv[0] in ("-h","--help"): self._help(); return
        if argv[0]=="--version": print(f"{self.name} {self.version}"); return
        cmd=self.commands.get(argv[0])
        if not cmd: print(f"Unknown command: {argv[0]}"); return
        parsed=self._parse(cmd,argv[1:])
        cmd.fn(**parsed)
    def _parse(self,cmd,argv):
        result={a.name:a.default for a in cmd.args}; i=0
        while i<len(argv):
            for arg in cmd.args:
                if argv[i]==f"--{arg.name}":
                    if arg.flag: result[arg.name]=True
                    elif i+1<len(argv): i+=1; result[arg.name]=arg.type(argv[i])
                    break
            i+=1
        return result
    def _help(self):
        print(f"{self.name} v{self.version}\n\nCommands:")
        for name,cmd in self.commands.items(): print(f"  {name:15s} {cmd.help}")

if __name__ == "__main__":
    app=CLI("mytool","2.0")
    @app.command("greet",help="Greet someone")
    def greet(name="World",loud=False):
        msg=f"Hello, {name}!"; print(msg.upper() if loud else msg)
    greet_cmd=app.commands["greet"]
    greet_cmd.add_arg("name",str,"World","Name to greet")
    greet_cmd.add_arg("loud",flag=True,help="Shout")
    app.run(["greet","--name","Rogue","--loud"])
    app.run(["--help"])
