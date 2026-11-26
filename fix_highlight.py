with open("src/components/HighlightedSection.astro", "r") as f:
    content = f.read()

old_content = """<div class="full-bleed bg-slate-50/50 py-12 border-y border-slate-100 dark:bg-slate-800/20 dark:border-slate-800">
  <div class="mx-[var(--actual-inline-margin)] max-w-4xl mx-auto">
    <div class="bg-gradient-to-br from-indigo-50 to-blue-50 border border-indigo-100 rounded-2xl p-8 shadow-sm dark:from-indigo-950/30 dark:to-blue-900/20 dark:border-indigo-800/50 [&>:first-child]:mt-0 [&>:last-child]:mb-0">
      <slot />
    </div>
  </div>
</div>"""

new_content = """<div class="full-bleed py-16 border-y border-[var(--c-primary)]/20 relative overflow-hidden bg-slate-900 dark:bg-black/90">
  <!-- Sci-fi ambient grid background -->
  <div class="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.03)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.03)_1px,transparent_1px)] bg-[size:30px_30px] opacity-40 pointer-events-none"></div>
  <!-- Glowing orb behind -->
  <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[300px] bg-[var(--c-primary)] opacity-10 blur-[100px] pointer-events-none rounded-full"></div>

  <div class="mx-[var(--actual-inline-margin)] max-w-4xl mx-auto relative z-10">
    <div class="relative bg-slate-950/50 border border-[var(--c-primary)]/40 p-8 shadow-[0_0_25px_var(--c-bg-grad)] backdrop-blur-md text-slate-300 prose-headings:text-white prose-strong:text-cyan-200 [&>:first-child]:mt-0 [&>:last-child]:mb-0 overflow-hidden">
      <!-- Sci-fi brackets -->
      <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-[var(--c-primary)]"></div>
      <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-[var(--c-primary)]"></div>
      <div class="absolute bottom-0 left-0 w-8 h-8 border-b-2 border-l-2 border-[var(--c-primary)]"></div>
      <div class="absolute bottom-0 right-0 w-8 h-8 border-b-2 border-r-2 border-[var(--c-primary)]"></div>
      
      <!-- Scanline effect -->
      <div class="absolute inset-0 bg-[linear-gradient(rgba(0,0,0,0)_50%,rgba(0,0,0,0.1)_50%)] bg-[size:100%_4px] pointer-events-none"></div>
      
      <div class="relative z-10">
        <slot />
      </div>
    </div>
  </div>
</div>"""

if old_content in content:
    content = content.replace(old_content, new_content)
    with open("src/components/HighlightedSection.astro", "w") as f:
        f.write(content)
    print("Replaced HighlightedSection successfully!")
else:
    print("Could not find the target string to replace.")
