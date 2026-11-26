import re

with open("src/pages/index.astro", "r") as f:
    content = f.read()

# Add theme switcher variables inside a style tag
style_tag = """
    <title>{title}</title>
    <style is:global>
      :root {
        --c-primary: var(--color-indigo-600);
        --c-primary-light: var(--color-indigo-500);
        --c-secondary: var(--color-blue-500);
        --c-bg-grad: var(--color-indigo-50);
        --c-badge-bg: var(--color-indigo-50);
        --c-badge-text: var(--color-indigo-600);
        --c-border: var(--color-indigo-100);
      }
      .dark {
        --c-primary: var(--color-indigo-400);
        --c-primary-light: var(--color-indigo-300);
        --c-secondary: var(--color-blue-400);
        --c-bg-grad: rgba(49, 46, 129, 0.2);
        --c-badge-bg: rgba(49, 46, 129, 0.3);
        --c-badge-text: var(--color-indigo-300);
        --c-border: rgba(55, 48, 163, 0.5);
      }
      html[data-hue="emerald"] {
        --c-primary: var(--color-emerald-600);
        --c-primary-light: var(--color-emerald-500);
        --c-secondary: var(--color-teal-500);
        --c-bg-grad: var(--color-emerald-50);
        --c-badge-bg: var(--color-emerald-50);
        --c-badge-text: var(--color-emerald-700);
        --c-border: var(--color-emerald-200);
      }
      html[data-hue="emerald"] .dark {
        --c-primary: var(--color-emerald-400);
        --c-primary-light: var(--color-emerald-300);
        --c-secondary: var(--color-teal-400);
        --c-bg-grad: rgba(6, 78, 59, 0.2);
        --c-badge-bg: rgba(6, 78, 59, 0.3);
        --c-badge-text: var(--color-emerald-300);
        --c-border: rgba(6, 95, 70, 0.5);
      }
      html[data-hue="rose"] {
        --c-primary: var(--color-rose-600);
        --c-primary-light: var(--color-rose-500);
        --c-secondary: var(--color-orange-500);
        --c-bg-grad: var(--color-rose-50);
        --c-badge-bg: var(--color-rose-50);
        --c-badge-text: var(--color-rose-700);
        --c-border: var(--color-rose-200);
      }
      html[data-hue="rose"] .dark {
        --c-primary: var(--color-rose-400);
        --c-primary-light: var(--color-rose-300);
        --c-secondary: var(--color-orange-400);
        --c-bg-grad: rgba(136, 19, 55, 0.2);
        --c-badge-bg: rgba(136, 19, 55, 0.3);
        --c-badge-text: var(--color-rose-300);
        --c-border: rgba(159, 18, 57, 0.5);
      }
    </style>
"""
content = re.sub(r'<title>\{title\}<\/title>', style_tag, content)

# Change body classes to use variables for selection and links
content = content.replace("selection:bg-indigo-100", "selection:bg-[var(--c-badge-bg)]")
content = content.replace("selection:text-indigo-900", "selection:text-[var(--c-primary)]")
content = content.replace("prose-a:text-indigo-600", "prose-a:text-[var(--c-primary)]")
content = content.replace("prose-a:dark:text-indigo-400", "prose-a:text-[var(--c-primary)]")

# Add the Theme Switcher UI & script right after <body>
theme_switcher = """    <!-- Theme Switcher -->
    <div class="fixed top-4 right-4 z-50 bg-white/90 dark:bg-slate-800/90 backdrop-blur px-3 py-2 rounded-full shadow-lg border border-slate-200 dark:border-slate-700 flex gap-2 items-center">
      <span class="text-xs font-semibold uppercase tracking-wider text-slate-500 mr-1">Theme</span>
      <button class="w-4 h-4 rounded-full bg-indigo-600 hover:scale-110 transition-transform cursor-pointer" onclick="document.documentElement.setAttribute('data-hue', 'indigo')" title="Indigo"></button>
      <button class="w-4 h-4 rounded-full bg-emerald-600 hover:scale-110 transition-transform cursor-pointer" onclick="document.documentElement.setAttribute('data-hue', 'emerald')" title="Emerald"></button>
      <button class="w-4 h-4 rounded-full bg-rose-600 hover:scale-110 transition-transform cursor-pointer" onclick="document.documentElement.setAttribute('data-hue', 'rose')" title="Rose"></button>
    </div>
"""
content = re.sub(r'(<body[^>]*>)', r'\1\n' + theme_switcher, content)

# Replace top banner color
content = content.replace("bg-indigo-600 text-white", "bg-[var(--c-primary)] text-white")

# Replace header background gradient
content = content.replace("bg-gradient-to-b from-indigo-50/80", "bg-gradient-to-b from-[var(--c-bg-grad)]")
content = content.replace("dark:from-indigo-900/20", "dark:from-[var(--c-bg-grad)]")

# Fix the badge
content = content.replace("bg-indigo-50 text-indigo-600", "bg-[var(--c-badge-bg)] text-[var(--c-badge-text)]")
content = content.replace("border-indigo-100", "border-[var(--c-border)]")
content = content.replace("dark:bg-indigo-900/30 dark:border-indigo-800/50 dark:text-indigo-300", "")
content = content.replace("bg-indigo-500 animate-pulse", "bg-[var(--c-primary)] animate-pulse")

# Refactor the text gradient
content = content.replace("from-indigo-600 to-blue-500", "from-[var(--c-primary)] to-[var(--c-secondary)]")
content = content.replace("dark:from-indigo-400 dark:to-blue-400", "dark:from-[var(--c-primary)] dark:to-[var(--c-secondary)]")

# Add importing Logo & rendering it gracefully at the hero
imports_text = """import Table from "../components/Table.astro";
import { Image } from "astro:assets";
import topLogo from "../assets/eclaw-logo.jpg";
"""
content = content.replace('import Table from "../components/Table.astro";', imports_text)

new_header = """
    <header class="pt-16 pb-16 px-4 sm:px-6 lg:px-8 max-w-[56rem] mx-auto text-center relative z-10">
      
      <div class="mb-4 mix-blend-multiply dark:mix-blend-screen dark:invert opacity-95 transition-all duration-500 ease-in-out">
        <Image src={topLogo} alt="EmbodiedClaw Logo" class="mx-auto w-[65%] h-auto drop-shadow-sm object-contain" />
      </div>

      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-[var(--c-badge-bg)] text-[var(--c-badge-text)] text-sm font-semibold mb-8 border border-[var(--c-border)] shadow-sm">
        <span class="w-2 h-2 rounded-full bg-[var(--c-primary)] animate-pulse"></span>
        Anonymous Submission
      </div>

      <h1 class="sr-only">
        {title.split(': ')[0]}: <br class="hidden sm:block" />
        {title.split(': ')[1]}
      </h1>

      {description && (
        <p class="mt-2 text-xl text-slate-600 dark:text-slate-300 max-w-3xl mx-auto leading-relaxed">
          {description}
        </p>
      )}
"""
content = re.sub(r'<header class="pt-20 pb-16 px-4 sm:px-6 lg:px-8.*?</p>[\s\n]*\)}', new_header, content, flags=re.DOTALL)


with open("src/pages/index.astro", "w") as f:
    f.write(content)
