import re

with open("src/paper.mdx", "r") as f:
    text = f.read()

# Remove TableOfContents import and usage
text = re.sub(r'import TableOfContents from "\./components/TableOfContents\.astro";\n', '', text)
text = re.sub(r'<TableOfContents />\n', '', text)

# Fix contrast in the list
old_badge = '<div class="mt-8 p-6 bg-[var(--c-badge-bg)] text-[var(--c-badge-text)] border border-[var(--c-border)] rounded-xl max-w-4xl mx-auto transition-colors duration-500">'
new_badge = '<div class="mt-8 p-6 bg-slate-50 dark:bg-slate-900/50 text-slate-800 dark:text-slate-200 border border-slate-200 dark:border-slate-800 rounded-xl max-w-4xl mx-auto transition-colors duration-500">'

text = text.replace(old_badge, new_badge)

with open("src/paper.mdx", "w") as f:
    f.write(text)
