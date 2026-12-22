import sys,re
e=sys.argv[1]; s=open('audio.py').read()
s=s.replace("'time.json'",f"'{e}/time.json'").replace("f'tts/{i}.wav'",f"f'{e}/tts/{{i}}.wav'").replace("'mix.wav'",f"'{e}/mix.wav'")
a=s.index('for k in range(6): add(fx'); b=s.index('# 배경:')
EV={'e2':'''
for i in range(4): add(fx,.17*pop(520+i*70),T[1+i]+.02)
add(fx,.06*scr(.75),T[1]+.5)
for i in range(4): add(fx,.09*scr(.22),T[1+i]+(1.28 if i==0 else .28))
add(fx,.06*scr(1.1),T[5]+D[5]*.62); add(fx,.16*pop(500),T[6]-.05)
for k,x in enumerate((.42,.56,.76)): add(fx,.18*pop(560+k*110),T[7]+D[7]*x)
add(fx,.14*pop(520),T[8]-.1); add(fx,.06*scr(1.5),T[9]+D[9]*.45)
for j,f in enumerate((784,988,1319)): add(fx,.09*tone(f,.9,5),T[10]+.3+j*.07)
''','e3':'''
for i in range(6): add(fx,.13*pop(420+i*50),T[1]-.05+i*.05)
add(fx,.16*pop(480),T[2]-.05); add(fx,.16*pop(560),T[3]-.1)
for i in range(6): add(fx,.055*scr(.26),T[4]+D[4]*.05+i*.34)
add(fx,.17*pop(560),T[5]+D[5]*.36); add(fx,.17*pop(700),T[5]+D[5]*.66); add(fx,.14*pop(520),T[6]-.1)
add(fx,.06*scr(1.5),T[7]+D[7]*.55)
for j,f in enumerate((659,880,1319)): add(fx,.1*tone(f,1.0,4.5),T[8]+.1+j*.08)
'''}[e]
s=s[:a]+EV.strip()+'\n'+s[b:]
if e=='e2': s=s.replace('bpm=96','bpm=108').replace('ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,261.6,349.2,440],[196,246.9,293.7,392]]','ch=[[293.7,370,440,554.4],[246.9,293.7,370,440],[196,293.7,392,493.9],[220,277.2,329.6,440]]')
if e=='e3': s=s.replace('bpm=96','bpm=88').replace('ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,261.6,349.2,440],[196,246.9,293.7,392]]','ch=[[233.1,293.7,349.2,440],[196,233.1,293.7,349.2],[155.6,233.1,311.1,392],[174.6,220,261.6,349.2]]').replace('pat=[0,2,1,3,2,1,3,2]','pat=[0,1,2,3,1,2,3,2]')
exec(s)
