import re

with open("src/pages/index.astro", "r") as f:
    content = f.read()

# Add hero background image import
if 'import heroBg from "../assets/test_scene.png";' not in content:
    content = content.replace('import topLogo from "../assets/eclaw-logo.jpg";', 'import topLogo from "../assets/eclaw-logo.jpg";\nimport heroBg from "../assets/test_scene.png";')

# We want to replace the whole header and background decoration area.
start_idx = content.find('<!-- Background decoration -->')
end_idx = content.find('</header>') + len('</header>')

new_header = """<!-- Hero Section -->
    <div class="relative w-full min-h-[60vh] flex flex-col justify-center items-center py-24 mb-12 full-bleed mt-[-4rem]">
      <!-- Full-bleed background image with dark overlay -->
      <div class="absolute inset-0 z-0 overflow-hidden">
        <Image src={heroBg} alt="Background Scene" class="w-full h-full object-cover" />
        <div class="absolute inset-0 bg-slate-900/80 mix-blend-multiply"></div>
        <div class="absolute inset-x-0 bottom-0 h-32 bg-gradient-to-t from-white dark:from-slate-900 to-transparent"></div>
      </div>

      <!-- Hero Content -->
      <header class="relative z-10 w-full max-w-[64rem] mx-auto px-4 sm:px-6 lg:px-8 text-center text-white select-none">
        
        <h1 class="text-4xl md:text-6xl font-extrabold tracking-tight mb-8 leading-tight text-white !mt-0 drop-shadow-lg">
          {title.split(': ')[0]}: <br class="hidden sm:block" />
          <span class="text-slate-200 font-medium">
            {title.split(': ')[1]}
          </span>
        </h1>

        <div class="flex flex-col items-center gap-6 mt-8">
          <div class="text-lg md:text-xl text-slate-200">
            <Authors authors={authors} />
          </div>
          {notes && <Notes notes={notes} />}
          <div class="mt-4 flex gap-4">
            {links && <Links links={links} />}
          </div>
        </div>
      </header>
    </div>"""

content = content[:start_idx] + new_header + content[end_idx:]

with open("src/pages/index.astro", "w") as f:
    f.write(content)
