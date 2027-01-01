"""Writes index.html. Run update.py instead: it refreshes the pictures first."""
import json
import os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)).replace("\\","/")+"/"
P=os.path.dirname(HERE[:-1])+"/"
def size(p):return "width={} height={}".format(*Image.open(P+"assets/"+p).size)
from mark import D
MARK=f'<path fill-rule="evenodd" d="{D}"/>'
def mark(c="mark"):return f'<svg class="{c}" viewBox="0 0 269 186" aria-hidden="true">{MARK}</svg>'
# id, name, colour, line, facts, motion caption, detail file, detail caption, detail fit, alt
six=[
("scuttle","Scuttle","#cfe07a","An eight-legged spider that really walks, using only two motors.",
 [("8 legs","worked by 2 motors"),("4 of 8","feet always on the ground"),("15 mm","foot lift, with about 1 mm of body bob")],
 "Plant, push, lift, swing forward. Run the motors in opposite directions and it turns on the spot.",
 "scuttle_drive","One crankshaft on each side works four legs through these links.","contain","purple spider robot with orange legs and lime green eyes"),
("rollo","Rollo","#f4b6a8","A ball that opens into a walker, with no wrong way up.",
 [("4 + 4","legs, top and bottom"),("190 mm","across when shut"),("2.3 m","roll on a hard floor, in simulation")],
 "It bows, pushes off, shuts and rolls. Whichever four legs end up underneath do the walking.",
 "rollo_inside","Top legs off. A top leg and the bottom leg below it share one swing servo.","contain","navy and yellow ball robot opened out onto four legs"),
("wriggle","Wriggle","#9fd3e6","A quadcopter that folds its arms to slip through a gap.",
 [("332 mm","wide with its arms open"),("211 mm","wide with them folded"),("37°","of arm swing, through 2:1 gears")],
 "Fold, slip through, open up again.",
 "wriggle_inside","Each pair of arms is geared together, so left and right always move the same amount.","cover","purple and lime quadcopter with folding arms"),
("tumble","Tumble","#c3c6f2","A cube copter with a propeller on every corner and no fixed up.",
 [("8","propellers that spin both ways"),("12","bumpers, so it can land on any side"),("284 mm","cube, over the bumpers")],
 "It should be able to slide sideways without tilting, hover upside down or roll over on the spot.",
 "tumble_side","The four orange bumpers mark the front. Otherwise you would never know.","contain","cube-shaped copter with yellow and orange bumpers and eight propellers"),
("tiltwhirl","Tiltwhirl","#7fc8bb","A one-eyed copter that steers by tilting its propellers inside a gyroscope.",
 [("2","propellers, spinning opposite ways"),("15°","of tilt in every direction"),("505 g","estimated, with its battery")],
 "The body hangs still while the propellers lean into the turn.",
 "tiltwhirl_joint","One servo tilts the hub. A second tilts it the other way from the ring.","bottom","copter with a round camera-like eye, orange feet and a ring of propellers above"),
("bloom","Arachnobloom","#f6b25a","A ball that opens like a flower and walks away on four armoured legs.",
 [("156 mm","across when shut"),("9 servos","one opens all four petals"),("40","printed pieces, in 15 shapes")],
 "Roll in, open, walk, shut.",
 "bloom_closed","Shut, the legs become part of the ball. The battery sits low, so it rocks back upright.","contain","purple and cream robot with open petals standing on four curved legs"),
]
# name widths in em, measured in the browser
W=json.load(open(HERE+"name_widths.json"))
def bg(i):
    c=Image.open(P+f"assets/motion/{i}-still.webp").convert("RGB").getpixel((4,4));return ' whole" style="--m:#%02x%02x%02x">'%c
M=dict(scuttle='">',rollo='">',**{i:bg(i) for i in ("wriggle","tumble","tiltwhirl","bloom")})
def robot(k,r):
    i,n,c,line,facts,mc,d,dc,fit,alt=r
    f="".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in facts)
    flip=" flip" if k%2 else ""
    return f'''
<section class="robot" id="{i}" style="--c:{c};--n:{W[i]}">
  <div class="run"><div class="stage">
    <h2>{n}</h2>
    <canvas data-pull="{i}" width="1100" height="900" role="img" aria-label="{n}, a {alt}. Scrolling pulls it apart into its separate pieces.">
    </canvas>
    <noscript><img class="fall" src="assets/pull/{i}/00.webp" alt="{n}, a {alt}"></noscript>
    <p class="line">{line}</p>
    <dl>{f}</dl>
  </div></div>
  <div class="plates{flip}">
    <figure class="studio"><img src="assets/studio/{i}.webp" {size(f"studio/{i}.webp")} loading="lazy" alt="Studio render of {n}"></figure>
    <figure class="motion{M[i]}<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/motion/{i}-still.webp"><img src="assets/motion/{i}.webp" {size(f"motion/{i}.webp")} loading="lazy" alt="Animation of {n} moving"></picture><figcaption>{mc}</figcaption></figure>
    <figure class="detail {fit}"><img src="assets/detail/{d}.webp" {size(f"detail/{d}.webp")} loading="lazy" alt="Close view of {n}"><figcaption>{dc}</figcaption></figure>
  </div>
</section>'''
bench=[
("hurdle","Hurdle","A furious little taxi. His wheels tip flat and become propellers, so he can fly over the traffic.","See him take off"),
("sproing","Sproing","A clockwork frog. One motor winds his spring, then he leaps and steers by swinging a heavy fly.","See him hop"),
("scritch","Scritch","A violin that unfolds into a grasshopper, then pretends to fiddle with his own back leg.","See him unfold"),
("kip","Kip","A trapeze robot who kicks his legs to work his own swing. His face is a little screen.","See him swing"),
("sherpa","Sherpa","Climbs stairs one step at a time, and stays level so his tray doesn’t tip.","See him climb"),
("tinker","Tinker","A small rover who swaps his own tools: gripper, scoop, pusher and pen holder.","See him swap"),
("loopy","Loopy","A robot that is its own wheel. Two crossed rings tumble along while the pilot stays upright.","See it roll"),
("morph","Morph","Six wheels and a body that bends, so he can lift himself up small steps.","See him bend"),
("sway","Sway","A rolling barrel with no steering wheel. It slides its own weight sideways and leans into the turn.","See it steer"),
("shifty","Shifty","One motor and a gearbox. Spin it one way to drive, the other way to change direction.","See it shift"),
("digby","Digby","A blind mole with six whiskers. Two big feet lift him, step and set him down.","See him explore"),
("molly","Molly","Digby’s sister does it all with one motor: one way she walks, the other way she turns.","See her explore"),
("loco","Loco","A wacky train. Its wheels pump the chimney, spin the umbrella and pop up a brass band.","See it go"),
("mojo","Mojo","A dancing bluesman. Three slanted joints let his body bend any way he likes.","See him dance"),
("hipster","Hipster","Bent knees, geared ankles and only two servos. The gears do the rest.","See it walk"),
("majestic","Majestic","A manta ray that glides on a wave running down its 24 ribs.","See it glide"),
("wag","Wag","The tail wags the dog. Swinging that heavy bone is what drives it along.","See it wag"),
("buzz","Buzz","A bumblebee with no wheels. Two off-centre weights spin, and he shakes his way along.","See him shuffle"),
("skitter","Skitter","A tiny bug with one motor and no computer. It bumps into something, turns and runs off.","See it run"),
("augie","Augie","A mole in a mining helmet that drives on two giant screws, for sand and snow.","See the screws turn"),
("limpet","Limpet","A wall climber, designed to be held on by the suction from one fan.","See the wheels turn"),
("hula","Hula","Lives inside its own wheels. It can swing right round without touching the floor.","See the drive"),
("jab","Jab","A boxer whose two drive motors also throw its punches.","See it punch"),
("mochi","Mochi","Its ears bob as it drives. Swap them for cat or bear ears without tools.","See it hop"),
("rumble","Rumble","A chunky café racer that looks where it’s going.","See it ride"),
("vesper","Vesper","A bat that flies on two propellers, with a tilting motor in each wing tip.","See it fly"),
("flipcrab","Flipcrab","Walks, hops, and is designed to get back on its feet when it’s knocked over.","See it flip"),
("teeter","Teeter","Balances on one wheel. Its round belly is a reaction wheel.","See it balance"),
("zephyr","Zephyr","A flying motorcycle. The wheels are propellers lying flat.","See it fly"),
("talon","Talon","A desk raptor that watches the room, turns its head and spreads its wings.","See it move"),
]
def track(i,c):
    return f'<div class="track" data-run="{i}" style="--bg:{c}" aria-hidden="true"><img src="assets/roam/{i}-still.webp" {size(f"roam/{i}-still.webp")} alt=""></div>'
def tall(i):
    if i not in("loco","mojo","hipster","kip","sherpa","tinker","morph","hurdle","sproing","scritch"):return ""
    c=Image.open(P+f"assets/motion/{i}.webp").convert("RGB").getpixel((4,4));return ' class="whole" style="background:#%02x%02x%02x"'%c
def card(b):
    i,n,t,v=b
    return f'''
    <li><img{tall(i)} src="assets/studio/{i}.webp" data-still="assets/studio/{i}.webp" data-move="assets/motion/{i}.webp" {size(f"studio/{i}.webp")} loading="lazy" alt="{n}">
      <h3>{n}</h3><p>{t}</p><button type="button" id="see-{i}" aria-pressed="false" data-on="{v}" aria-label="{v}: {n}">{v}</button></li>'''
# hero crowd: file, x, bottom, width (in stage units), shadow
crowd=[
("talon",3.5,11,11,1),("hula",14,11,17,1),("rollo",32.5,11,15,1),("teeter",50,11,15,1),("tiltwhirl",66,11,15,1),("rumble",79.5,10.5,18,1),
("flipcrab",-1.5,1.5,18,1),("scuttle",16,1.5,21,1),("mochi",38,2,11.5,1),("bloom",50,1,17,1),("jab",67.5,1.5,16,1),]
def cr(c):
    i,x,b,w,s=c
    return f'<span class="{"st" if s else "fl"}" style="--x:{x};--b:{b};--w:{w}"><img src="assets/cut/{i}.webp" {size(f"cut/{i}.webp")} alt=""></span>'
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Curio Mechanics</title>
<meta name="description" content="Curio Mechanics. Engineering the unexpected. Original robots designed to be 3D printed and built at home.">
<meta name="theme-color" content="#ffc62b">
<meta property="og:title" content="Curio Mechanics">
<meta property="og:description" content="Engineering the unexpected. Original robots designed to be 3D printed and built at home.">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#scuttle">Skip to the robots</a>
<header>
  <a href="#top" class="brand" aria-label="Curio Mechanics, back to top">{mark()}</a>
  <nav aria-label="Main"><a href="#scuttle">Robots</a><a href="#bench">On the bench</a><a href="#progress">Progress</a></nav>
</header>
<main id="top">
<section class="hero">
  <div class="sky" aria-hidden="true">{"".join(f'<img data-roam="{i}" src="assets/roam/{i}-still.webp" {size(f"roam/{i}-still.webp")} alt="">' for i in ("vesper","tumble","zephyr","wriggle"))}</div>
  <div class="title"><h1><span>Curio</span> <span>Mechanics</span></h1><p>Engineering the unexpected.</p><button type="button" id="motion" hidden>Pause the robots</button></div>
  <div class="crowd" role="img" aria-label="Fifteen robots crowded together: walkers, rollers, a boxer, a bunny, a motorcycle, a raptor, with four flying machines overhead">{"".join(map(cr,crowd))}</div>
</section>
<section class="intro">
  <p>Forty original robots, designed to be 3D printed and built at home. Keep scrolling and the first six come apart in front of you, down to the last screw.</p>
</section>
{track("scuttle","#cfe07a")}
{"".join(robot(k,r) for k,r in enumerate(six))}
{track("loco","#f6b25a")}
<section class="bench" id="bench">
  <h2>On the bench</h2>
  <ul>{"".join(map(card,bench))}
    <li class="arena"><img src="assets/studio/battlebots.webp" data-still="assets/studio/battlebots.webp" data-move="assets/motion/battlebots.webp" {size("studio/battlebots.webp")} loading="lazy" alt="Four small battle robots: yellow, green, red and blue">
      <div><h3>Battle bots</h3><p>Four mini fighters on one shared drive base. Build one, then swap the weapon or start a war.</p>
      <dl><div><dt>Tipper</dt><dd>gets underneath and lifts</dd></div><div><dt>Bonker</dt><dd>brings down the hammer</dd></div><div><dt>Snapper</dt><dd>grabs with crocodile jaws</dd></div><div><dt>Whirl</dt><dd>spins its whole body</dd></div></dl>
      <button type="button" id="see-battlebots" aria-pressed="false" data-on="See them move" aria-label="See them move: Battle bots">See them move</button></div></li>
  </ul>
</section>
{track("mochi","#f3f3f0")}
<section class="fitted" id="fitted">
  <div class="top"><h2>Printed and fitted</h2>
  <p>These are photos, not renders. Before the robots, we upgraded the Ender 3 that prints them. All three parts are our own designs in green PETG, and the test cube afterwards came out spot on.</p></div>
  <div class="photos">
    <figure><img src="assets/photos/fan-mask.webp" {size("photos/fan-mask.webp")} loading="lazy" alt="Photo of a green 3D-printed fan mask with pointed horns and the CM mark in the middle, fitted to a printer"><figcaption><b>Fan hood and mask</b> Cools the hotend and the print, with horns for good measure.</figcaption></figure>
    <figure><img src="assets/photos/x-tensioner.webp" {size("photos/x-tensioner.webp")} loading="lazy" alt="Photo of a green 3D-printed belt tensioner with a ribbed knob on the end of a printer rail"><figcaption><b>X belt tensioner</b> The first one hit a steel plate. Version 0.2 fits.</figcaption></figure>
    <figure><img src="assets/photos/y-tensioner.webp" {size("photos/y-tensioner.webp")} loading="lazy" alt="Photo of a green 3D-printed belt tensioner with the CM mark, holding the belt pulley under the printer bed"><figcaption><b>Y belt tensioner</b> Turn the knob to tighten the belt that moves the bed.</figcaption></figure>
  </div>
</section>
<section class="progress" id="progress">
  <div class="top"><h2>First robot off the printer</h2>
  <p>Scuttle’s first prototype is being printed now, and its first test pieces fit. The other robots are 3D designs that haven’t been built yet. Apart from the printer photos above, every picture is rendered from the 3D models, and the animations show the idea, not a recording.</p></div>
  <ol>
    <li class="now"><b>V0.1</b><h3>First prototype</h3><p>Print every part, do a trial build and write down every misfit.</p><em>Printing now</em></li>
    <li><b>V0.2</b><h3>Mechanical fixes</h3><p>Fix and reprint each misfit until both cranks turn freely.</p></li>
    <li><b>V0.3</b><h3>Power and movement</h3><p>It walks forwards, turns and stops without a motor stalling.</p></li>
    <li><b>V1.0</b><h3>Release candidate</h3><p>The build guide matches the robot, and every test passes again.</p></li>
  </ol>
</section>
{track("rumble","#ffffff")}
<section class="maker">
  <div><h2>Look for the mark</h2><p>A small CM, sunk into the chassis. Every finished robot will carry it, as an original Curio Mechanics design.</p></div>
  <svg class="press" viewBox="0 0 389 306" role="img" aria-label="The CM maker’s mark recessed into black plastic: a chamfered C with two bolt holes, locked into an angular M">
    <defs><path id="cm" clip-rule="evenodd" fill-rule="evenodd" d="{D}"/><clipPath id="cut"><use href="#cm" clip-rule="evenodd"/></clipPath>
    <pattern id="layers" width="8" height="3" patternUnits="userSpaceOnUse"><path d="M0 .5H8" stroke="#fff" stroke-opacity=".055"/></pattern></defs>
    <rect width="389" height="306" rx="26" fill="#2c2e32"/><rect width="389" height="306" rx="26" fill="url(#layers)"/>
    <g transform="translate(60 60)"><use href="#cm" x="1.6" y="1.8" fill="#73767d"/><use href="#cm" fill="#08090a"/><g clip-path="url(#cut)"><use href="#cm" x="4" y="5" fill="#1d1f22"/></g></g></svg>
</section>
</main>
<footer>{mark()}<p><strong>Curio Mechanics</strong><br>Engineering the unexpected.</p><p>© 2026 Curio Mechanics. The flying robots are experimental designs with unguarded propellers. Limpet is experimental too, and needs a safety line.</p></footer>
<script src="script.js"></script>
</body>
</html>
'''
open(P+"index.html","w",encoding="utf-8",newline="\n").write(html)
V='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '
def out(n,t):open(P+"assets/"+n,"w",encoding="utf-8",newline="\n").write(t+"</svg>\n")
out("mark.svg",V+f'360 360"><rect width="360" height="360" rx="72" fill="#ffc62b"/><g transform="translate(38 82) scale(1.056)" fill="#15171a">{MARK}</g>')
out("logo-mark.svg",V+f'269 186" fill="#15171a">{MARK}')
out("logo-mark-white.svg",V+f'269 186" fill="#fff">{MARK}')
