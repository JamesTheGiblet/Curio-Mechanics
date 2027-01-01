def sub(p,L):
    t=open(p,encoding="utf-8").read()
    for a,b in L:
        assert t.count(a)==1,(p,t.count(a),a[:70]);t=t.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(t)
sub("tools/page.py",[
('from PIL import Image\nP="C:/Users/gilbe/OneDrive/Projects/Curio Mechanics/"\n','"""Writes index.html. Run update.py instead of this: it refreshes the pictures first."""\nimport os\nfrom PIL import Image\nHERE=os.path.dirname(os.path.abspath(__file__)).replace("\\\\","/")+"/"\nP=os.path.dirname(HERE[:-1])+"/"\n'),
("import sys;sys.path.insert(0,'.')\nfrom mk import D","from mark import D"),
('import json,os\nif os.path.exists("w.json"):W=json.load(open("w.json"))','import json\nW=json.load(open(HERE+"name_widths.json"))'),
('bench=[\n','''bench=[
("kip","Kip","A trapeze robot who kicks his legs to work his own swing. His face is a little screen.","See him swing"),
("sherpa","Sherpa","Climbs stairs one step at a time, and stays level so his tray doesn’t tip.","See him climb"),
("tinker","Tinker","A small rover who swaps his own tools: gripper, scoop, pusher and pen holder.","See him swap"),
("loopy","Loopy","A robot that is its own wheel. Two crossed rings tumble along while the pilot stays upright.","See it roll"),
("morph","Morph","Six wheels and a body that bends, so he can lift himself up small steps.","See him bend"),
("sway","Sway","A rolling barrel with no steering wheel. It slides its own weight sideways and leans into the turn.","See it steer"),
("shifty","Shifty","One motor and a gearbox. Spin it one way to drive, the other way to change direction.","See it shift"),
("digby","Digby","A blind mole with six whiskers. Two big feet lift him, step and set him down.","See him explore"),
("molly","Molly","Digby’s sister does it all with one motor: one way she walks, the other way she turns.","See her explore"),
'''),
("Walks on two servos and a lot of gears. This is the MK3, with a third servo for its twisting chest and swinging arms.\",\"See it dance\"","Bent knees, geared ankles and only two servos. The gears do the rest.\",\"See it walk\""),
('if i not in("loco","mojo","hipster")','if i not in("loco","mojo","hipster","kip","sherpa","tinker","morph")'),
('  <ul>{"".join(map(card,bench))}','''  <ul>
    <li class="arena taxi"><img src="assets/studio/hurdle.webp" data-still="assets/studio/hurdle.webp" data-move="assets/motion/hurdle.webp" {size("studio/hurdle.webp")} loading="lazy" alt="Angry yellow taxi robot, shown driving on four wheels and flying with the wheels tipped flat">
      <div><h3>Hurdle</h3><p>A furious little taxi with no patience for traffic. His wheels tip flat and become propellers, so he can fly over whatever is in his way.</p>
      <button type="button" id="see-hurdle" aria-pressed="false" data-on="See him take off" aria-label="See him take off: Hurdle">See him take off</button></div></li>{"".join(map(card,bench))}'''),
('<p>Twenty-eight original','<p>Thirty-eight original'),
('prototype is being printed now. The other','prototype is being printed now, and its first test pieces fit. The other'),
])
sub("style.css",[("/* */","")] if False else [(".arena>div{",".bench .taxi{background:#ffc62b;color:var(--ink)}.taxi button{color:var(--ink);border-color:var(--ink)}.taxi button:hover,.taxi button[aria-pressed=true]{background:var(--ink);color:#fff}.taxi :focus-visible{outline-color:var(--ink)}\n.arena>div{")])
sub("README.md",[("for 28 original","for 38 original"),("It is a plain static site with no build step. Open `index.html` to view it.","It is a plain static site. Open `index.html` to view it.\n\n**To update it,** keep this folder next to the `Cybot Robot` folder and run `python tools/update.py` (it needs Python with Pillow). It refreshes changed pictures, rebuilds `index.html` and lists any robots that aren't on the site yet. Words and robots are edited in `tools/page.py`, so don't edit `index.html` by hand."),
("| `assets/pull/` |","| `tools/` | Scripts that make the page and its pictures |\n| `assets/pull/` |")])
