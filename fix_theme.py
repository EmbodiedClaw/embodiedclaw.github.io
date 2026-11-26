with open("src/pages/index.astro", "r") as f:
    text = f.read()

import re

# Update default Indigo theme to "Cyber Blue"
text = re.sub(r'--c-primary:\s*var\(--color-indigo-600\);', '--c-primary: var(--color-cyan-500);', text)
text = re.sub(r'--c-primary-light:\s*var\(--color-indigo-500\);', '--c-primary-light: var(--color-cyan-400);', text)
text = re.sub(r'--c-badge-text:\s*var\(--color-indigo-600\);', '--c-badge-text: var(--color-cyan-300);', text)
text = re.sub(r'--c-badge-bg:\s*var\(--color-indigo-50\);', '--c-badge-bg: rgba(6, 182, 212, 0.15);', text)

text = re.sub(r'--c-primary:\s*var\(--color-indigo-400\);', '--c-primary: var(--color-cyan-400);', text)
text = re.sub(r'--c-primary-light:\s*var\(--color-indigo-300\);', '--c-primary-light: var(--color-cyan-300);', text)

# Update Emerald theme to "Matrix Green"
text = re.sub(r'--c-primary:\s*var\(--color-emerald-600\);', '--c-primary: var(--color-emerald-500);', text)
text = re.sub(r'--c-badge-text:\s*var\(--color-emerald-700\);', '--c-badge-text: var(--color-emerald-300);', text)
text = re.sub(r'--c-badge-bg:\s*var\(--color-emerald-50\);', '--c-badge-bg: rgba(16, 185, 129, 0.15);', text)

# Update Rose theme to "Neon Magenta" 
text = re.sub(r'--c-primary:\s*var\(--color-rose-600\);', '--c-primary: var(--color-fuchsia-500);', text)
text = re.sub(r'--c-primary-light:\s*var\(--color-rose-500\);', '--c-primary-light: var(--color-fuchsia-400);', text)
text = re.sub(r'--c-badge-text:\s*var\(--color-rose-700\);', '--c-badge-text: var(--color-fuchsia-300);', text)
text = re.sub(r'--c-badge-bg:\s*var\(--color-rose-50\);', '--c-badge-bg: rgba(217, 70, 239, 0.15);', text)

with open("src/pages/index.astro", "w") as f:
    f.write(text)
