"""Plays full games headlessly with a simple bot and prints the box scores.
Setup: pip install playwright && playwright install chromium
Run:   python tests/sim.py
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

PAGE = (Path(__file__).resolve().parent.parent / "index.html").as_uri()
SIM="""([bot,lv,bd])=>{level=lv;build=bd;newGame();sound=false;const out={};let n=0,stall=0;
 let tgt=null,timer=0;
 while(mode!=='over'&&n<60*60*6){n++;
  // simple human-ish bot
  if(mode==='play'){timer-=1/60;for(const k in keys)keys[k]=false;let tx=0,tz=0;
   if(holder===you){const c=contest(you,cpu),d=dHoop(you);
     if(clear===0){tx=you.x*2;tz=9}else if(you.st==='shot'){if(you.t/METER>=you.aim)aUp()}
     else if(!you.st&&((c<.3&&d<7.6&&timer<=0)||d<2.4||clock<1.5)){you.aim=GREEN+gauss()*bot;aDown();timer=.5}
     else if(dist(you,cpu)<1.6&&Math.random()<.02){const k=['KeyA','KeyD','KeyW','KeyS',''][Math.random()*5|0];if(k)keys[k]=true;bDown();bUp();if(k)keys[k]=false}
     tx=tx||(dist(you,cpu)<1.5&&cpu.z<you.z?you.x+2:0)}
   else if(holder===cpu){const d=dHoop(cpu)||1;tx=cpu.x-cpu.x/d;tz=cpu.z-cpu.z/d;if(cpu.st&&dist(you,cpu)<2&&Math.random()<.06){aDown();aUp()}}
   else if(B.hit&&B.free>.35){const l=landing();tx=l.x;tz=l.z;if(dist(you,l)<1&&B.y<3.2&&B.vy<0&&Math.random()<.1){aDown();aUp()}}  // reads the yellow ring like a person
   else{tx=you.x;tz=you.z}
   const dx=tx-you.x,dz=tz-you.z;if(Math.abs(dx)>.2)keys[dx>0?'KeyD':'KeyA']=true;if(Math.abs(dz)>.2)keys[dz>0?'KeyS':'KeyW']=true;keys.ShiftLeft=you.sta>.3}
  tick(1/60);
  if([you.x,you.z,cpu.x,B.x,B.y].some(v=>!isFinite(v)))return 'NaN'}
 return {min:+(n/3600).toFixed(1),mode,you:{...you.s},cpu:{...cpu.s}}}"""

with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
    g = b.new_page(viewport={"width": 400, "height": 300})
    g.on("pageerror", lambda e: print("PAGE ERROR", e))
    g.add_init_script("window.NOLOOP=1")  # stop the draw loop, the bot steps the clock
    g.goto(PAGE, wait_until="domcontentloaded")
    for lv in (0, 1, 2):
        for bd in ("shooter", "slasher", "stopper", "handler", "big", "allround"):
            print(lv, bd, g.evaluate(SIM, [0.09, lv, bd]))
    b.close()
