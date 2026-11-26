import re

with open("src/paper.mdx", "r") as f:
    content = f.read()

old_videos = """<div class="grid md:grid-cols-2 gap-8 mt-4">
  <Figure>
    <Video slot="figure" src={simulatorDemo} />
    <Fragment slot="caption">**Simulator Demo.** The agent autonomously explores indoor environments without privilege.</Fragment>
  </Figure>
  <Figure>
    <Video slot="figure" src={realworldDemo} />
    <Fragment slot="caption">**Real-World Deployment.** Zero-shot sim-to-real deployment on an Ark LIFT2 dual-arm robot.</Fragment>
  </Figure>
</div>"""

new_videos = """<div class="mt-4">
  <Tabs defaultValue="sim">
    <TabsList class="justify-center flex mb-6">
      <TabsTrigger value="sim">Simulator Demo</TabsTrigger>
      <TabsTrigger value="real">Real-World Deployment</TabsTrigger>
    </TabsList>
    <TabsContent value="sim">
      <Figure>
        <Video slot="figure" src={simulatorDemo} />
        <Fragment slot="caption">**Simulator Demo.** The agent autonomously explores indoor environments without privilege.</Fragment>
      </Figure>
    </TabsContent>
    <TabsContent value="real">
      <Figure>
        <Video slot="figure" src={realworldDemo} />
        <Fragment slot="caption">**Real-World Deployment.** Zero-shot sim-to-real deployment on an Ark LIFT2 dual-arm robot.</Fragment>
      </Figure>
    </TabsContent>
  </Tabs>
</div>"""

if old_videos in content:
    content = content.replace(old_videos, new_videos)
    with open("src/paper.mdx", "w") as f:
        f.write(content)
    print("Videos updated to Tabs successfully!")
else:
    print("Old videos string not found.")
