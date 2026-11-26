import re

with open("src/paper.mdx", "r") as f:
    content = f.read()

pattern = re.compile(r'<div class="mx-auto max-w-3xl my-10 grid sm:grid-cols-3 gap-4 text-center text-sm">.*?</div>\n</div>', re.DOTALL)

new_boxes = """<div class="mx-auto max-w-4xl my-12 grid sm:grid-cols-3 gap-6 text-center">
  <!-- Card 1 (Sci-Fi) -->
  <div class="relative p-6 border border-cyan-500/40 bg-gradient-to-b from-cyan-950/40 to-transparent hover:bg-cyan-950/80 hover:border-cyan-400 transition-all duration-300 shadow-[0_0_15px_rgba(6,182,212,0.15)] group backdrop-blur-md">
    <div class="absolute border-l-2 border-t-2 border-cyan-400 w-3 h-3 top-0 left-0"></div>
    <div class="absolute border-l-2 border-b-2 border-cyan-400 w-3 h-3 bottom-0 left-0"></div>
    <div class="absolute border-r-2 border-t-2 border-cyan-400 w-3 h-3 top-0 right-0"></div>
    <div class="absolute border-r-2 border-b-2 border-cyan-400 w-3 h-3 bottom-0 right-0"></div>
    <div class="absolute top-0 left-1/2 -translate-x-1/2 w-1/2 h-[1px] bg-gradient-to-r from-transparent via-cyan-300 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
    <div class="text-2xl lg:text-3xl font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-cyan-300 to-blue-500 uppercase drop-shadow-[0_0_12px_rgba(103,232,249,0.8)]">Privilege-Free</div>
    <div class="mt-4 text-slate-800 dark:text-cyan-100/80 font-mono text-[0.75rem] uppercase tracking-wider border-t border-cyan-500/20 pt-3 leading-relaxed">No oracle APIs — pure RGB-based exploration tools for real robots</div>
  </div>

  <!-- Card 2 (Sci-Fi) -->
  <div class="relative p-6 border border-emerald-500/40 bg-gradient-to-b from-emerald-950/40 to-transparent hover:bg-emerald-950/80 hover:border-emerald-400 transition-all duration-300 shadow-[0_0_15px_rgba(16,185,129,0.15)] group backdrop-blur-md">
    <div class="absolute border-l-2 border-t-2 border-emerald-400 w-3 h-3 top-0 left-0"></div>
    <div class="absolute border-l-2 border-b-2 border-emerald-400 w-3 h-3 bottom-0 left-0"></div>
    <div class="absolute border-r-2 border-t-2 border-emerald-400 w-3 h-3 top-0 right-0"></div>
    <div class="absolute border-r-2 border-b-2 border-emerald-400 w-3 h-3 bottom-0 right-0"></div>
    <div class="absolute top-0 left-1/2 -translate-x-1/2 w-1/2 h-[1px] bg-gradient-to-r from-transparent via-emerald-300 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
    <div class="text-2xl lg:text-3xl font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-emerald-300 to-teal-500 uppercase drop-shadow-[0_0_12px_rgba(110,231,183,0.8)]">MCP-Native</div>
    <div class="mt-4 text-slate-800 dark:text-emerald-100/80 font-mono text-[0.75rem] uppercase tracking-wider border-t border-emerald-500/20 pt-3 leading-relaxed">Unified interface via Model Context Protocol — sim & real API</div>
  </div>

  <!-- Card 3 (Sci-Fi) -->
  <div class="relative p-6 border border-amber-500/40 bg-gradient-to-b from-amber-950/40 to-transparent hover:bg-amber-950/80 hover:border-amber-400 transition-all duration-300 shadow-[0_0_15px_rgba(245,158,11,0.15)] group backdrop-blur-md">
    <div class="absolute border-l-2 border-t-2 border-amber-400 w-3 h-3 top-0 left-0"></div>
    <div class="absolute border-l-2 border-b-2 border-amber-400 w-3 h-3 bottom-0 left-0"></div>
    <div class="absolute border-r-2 border-t-2 border-amber-400 w-3 h-3 top-0 right-0"></div>
    <div class="absolute border-r-2 border-b-2 border-amber-400 w-3 h-3 bottom-0 right-0"></div>
    <div class="absolute top-0 left-1/2 -translate-x-1/2 w-1/2 h-[1px] bg-gradient-to-r from-transparent via-amber-300 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
    <div class="text-2xl lg:text-3xl font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-amber-300 to-orange-500 uppercase drop-shadow-[0_0_12px_rgba(252,211,77,0.8)]">56.9% SUL</div>
    <div class="mt-4 text-slate-800 dark:text-amber-100/80 font-mono text-[0.75rem] uppercase tracking-wider border-t border-amber-500/20 pt-3 leading-relaxed">8B model outperforms commercial VLMs on interactive tasks</div>
  </div>
</div>
</div>"""

if pattern.search(content):
    content = pattern.sub(new_boxes, content)
    with open("src/paper.mdx", "w") as f:
        f.write(content)
    print("Replaced successfully!")
else:
    print("Not found regex.")
