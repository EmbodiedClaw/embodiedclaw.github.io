import re

with open("src/paper.mdx", "r") as f:
    text = f.read()

ugly_cards = """<div class="mx-auto max-w-4xl my-12 grid sm:grid-cols-3 gap-6 text-center">
  {/* Card 1 */}
  <div class="relative p-6 border border-cyan-500/40 bg-gradient-to-b from-cyan-950/40 to-transparent hover:bg-cyan-950/60 hover:border-cyan-400 transition-all duration-300 shadow-[0_0_15px_rgba(6,182,212,0.1)] group">
    <div class="absolute border-l-2 border-t-2 border-cyan-400 w-3 h-3 top-0 left-0"></div>
    <div class="absolute border-r-2 border-b-2 border-cyan-400 w-3 h-3 bottom-0 right-0"></div>
    <div class="absolute top-0 left-1/2 -translate-x-1/2 w-1/2 h-[1px] bg-gradient-to-r from-transparent via-cyan-300 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
    <div class="text-2xl lg:text-3xl font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-cyan-300 to-blue-500 uppercase drop-shadow-[0_0_8px_rgba(103,232,249,0.8)]">Privilege-Free</div>
    <div class="mt-4 text-cyan-100/80 font-mono text-[0.75rem] uppercase tracking-wider border-t border-cyan-500/20 pt-3 leading-relaxed">No oracle APIs — pure RGB-based exploration tools for real robots</div>
  </div>

  {/* Card 2 */}
  <div class="relative p-6 border border-emerald-500/40 bg-gradient-to-b from-emerald-950/40 to-transparent hover:bg-emerald-950/60 hover:border-emerald-400 transition-all duration-300 shadow-[0_0_15px_rgba(16,185,129,0.1)] group">
    <div class="absolute border-l-2 border-t-2 border-emerald-400 w-3 h-3 top-0 left-0"></div>
    <div class="absolute border-r-2 border-b-2 border-emerald-400 w-3 h-3 bottom-0 right-0"></div>
    <div class="absolute top-0 left-1/2 -translate-x-1/2 w-1/2 h-[1px] bg-gradient-to-r from-transparent via-emerald-300 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
    <div class="text-2xl lg:text-3xl font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-emerald-300 to-teal-500 uppercase drop-shadow-[0_0_8px_rgba(110,231,183,0.8)]">MCP-Native</div>
    <div class="mt-4 text-emerald-100/80 font-mono text-[0.75rem] uppercase tracking-wider border-t border-emerald-500/20 pt-3 leading-relaxed">Unified interface via Model Context Protocol — sim & real API</div>
  </div>

  {/* Card 3 */}
  <div class="relative p-6 border border-amber-500/40 bg-gradient-to-b from-amber-950/40 to-transparent hover:bg-amber-950/60 hover:border-amber-400 transition-all duration-300 shadow-[0_0_15px_rgba(245,158,11,0.1)] group">
    <div class="absolute border-l-2 border-t-2 border-amber-400 w-3 h-3 top-0 left-0"></div>
    <div class="absolute border-r-2 border-b-2 border-amber-400 w-3 h-3 bottom-0 right-0"></div>
    <div class="absolute top-0 left-1/2 -translate-x-1/2 w-1/2 h-[1px] bg-gradient-to-r from-transparent via-amber-300 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
    <div class="text-2xl lg:text-3xl font-black tracking-widest text-transparent bg-clip-text bg-gradient-to-r from-amber-300 to-orange-500 uppercase drop-shadow-[0_0_8px_rgba(252,211,77,0.8)]">56.9% SUL</div>
    <div class="mt-4 text-amber-100/80 font-mono text-[0.75rem] uppercase tracking-wider border-t border-amber-500/20 pt-3 leading-relaxed">8B model outperforms commercial VLMs on interactive tasks</div>
  </div>
</div>"""

clean_cards = """<div class="mx-auto max-w-4xl my-10 grid sm:grid-cols-3 gap-6 text-center">
  <div class="p-6 rounded-2xl border border-indigo-100/60 dark:border-indigo-800/40 bg-indigo-50/50 dark:bg-indigo-900/10 shadow-sm transition-transform hover:-translate-y-1">
    <div class="text-2xl font-bold text-indigo-700 dark:text-indigo-400 mb-2 tracking-tight">Privilege-Free</div>
    <div class="mt-2 text-slate-600 dark:text-slate-400 text-sm leading-relaxed">No oracle APIs — pure RGB-based exploration tools deployable on real robots</div>
  </div>
  <div class="p-6 rounded-2xl border border-emerald-100/60 dark:border-emerald-800/40 bg-emerald-50/50 dark:bg-emerald-900/10 shadow-sm transition-transform hover:-translate-y-1">
    <div class="text-2xl font-bold text-emerald-700 dark:text-emerald-400 mb-2 tracking-tight">MCP-Native</div>
    <div class="mt-2 text-slate-600 dark:text-slate-400 text-sm leading-relaxed">Unified interface via Model Context Protocol — same API for sim & real</div>
  </div>
  <div class="p-6 rounded-2xl border border-amber-100/60 dark:border-amber-800/40 bg-amber-50/50 dark:bg-amber-900/10 shadow-sm transition-transform hover:-translate-y-1">
    <div class="text-2xl font-bold text-amber-700 dark:text-amber-400 mb-2 tracking-tight">56.9% SUL</div>
    <div class="mt-2 text-slate-600 dark:text-slate-400 text-sm leading-relaxed">8B model outperforms commercial VLMs on interactive tasks via SFT+RL</div>
  </div>
</div>"""

text = text.replace(ugly_cards, clean_cards)

with open("src/paper.mdx", "w") as f:
    f.write(text)
