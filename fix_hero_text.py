with open("src/pages/index.astro", "r") as f:
    content = f.read()

# Make the hero section adapt text automatically and apply a nice drop shadow
old_content = """        <div class="flex flex-col items-center gap-6 mt-8">
          <div class="text-lg md:text-xl text-slate-200">
            <Authors authors={authors} />
          </div>
          {notes && <Notes notes={notes} />}
          <div class="mt-4 flex gap-4">
            {links && <Links links={links} />}
          </div>
        </div>"""

new_content = """        <div class="flex flex-col items-center gap-6 mt-8" data-theme="dark">
          <div class="text-lg md:text-xl text-slate-100 drop-shadow-md prose-a:text-white hover:prose-a:text-indigo-200">
            <Authors authors={authors} />
          </div>
          {notes && <Notes notes={notes} />}
          <div class="mt-4 flex gap-4 drop-shadow-lg">
            {links && <Links links={links} />}
          </div>
        </div>"""

content = content.replace(old_content, new_content)

with open("src/pages/index.astro", "w") as f:
    f.write(content)
