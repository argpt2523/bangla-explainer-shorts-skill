from scenes import T, SCENES, DUR
from sfxlib import add, write

# camera moves between scenes
for (a,_,tr),n in zip(SCENES[1:],['maximize_007','clothBelt','bookFlip3','swish-4','minimize_005','open_001','rollover4','cloth3']):
    add(a+0.18,n,-10)
# 1 hook: cabin, window turns square, cracks
add(0.0,'swish-7',-27,anchor='start'); add(T(1,3),'pluck_001',-9); add(T(1,5)-0.1,'maximize_002',-9,anchor='start'); add(T(1,6)+0.05,'impactGlass_light_000',-9); add(T(1,6)+0.3,'glass_002',-12)
add(T(1,7)-0.05,'drop_001',-8); add(T(1,9),'rollover6',-7)
# 2 1954 and the Comet
add(4.85,'scroll_004',-10,anchor='start'); add(5.9,'metalLatch',-8); add(T(2,3)-0.1,'cloth4',-10); add(T(2,5),'maximize_003',-9); add(T(2,7)-0.05,'glass_005',-15,anchor='start')
add(T(2,8)-0.05,'bookFlip1',-10); add(T(2,8)+0.28,'bookPlace1',-7); add(T(2,11)-0.1,'minimize_004',-9,anchor='start'); add(T(2,11),'impactPunch_medium_000',-14,highpass=240); add(T(2,12)+0.1,'back_002',-13,anchor='start')
add(T(2,13)-0.15,'bong_001',-13,anchor='start'); add(T(2,15)-0.1,'confirmation_004',-23)
# 3 balloon
add(T(3,3)-0.1,'scroll_005',-11,anchor='start'); add(T(3,8)-0.1,'maximize_009',-14,anchor='start'); add(T(3,12),'pluck_002',-9); add(T(3,15)-0.1,'maximize_005',-16,anchor='start'); add(T(3,16)-0.05,'minimize_008',-13,anchor='start'); add(T(3,17),'close_002',-10,anchor='start')
# 4 stress and chips
add(T(4,0)+0.15,'scroll_001',-11,anchor='start'); add(T(4,3)-0.1,'select_001',-9); add(T(4,5),'question_001',-12)
add(T(4,6)-0.1,'impactPlate_light_000',-12,highpass=200); add(T(4,7)+0.1,'impactTin_medium_000',-13,highpass=200); add(T(4,9)-0.05,'toggle_004',-7); add(T(4,12)-0.1,'bookFlip2',-4,anchor='start'); add(T(4,12)+0.12,'minimize_006',-7,anchor='start'); add(T(4,14),'bookPlace3',-6)
# 5 quiz
add(T(5,0),'question_002',-15,anchor='start'); add(T(5,2)-0.1,'impactWood_light_000',-4); add(T(5,6)-0.1,'click1',-6); add(T(5,9)-0.15,'switch14',-6)
for k,n in zip((13,14,15),('tick_001','tick_002','tick_004')): add(T(5,k)+0.1,n,-11)
for k in range(8): add(T(5,13)+k*0.3,'tick_001' if k%2==0 else 'tick_002',-16)
# 6 reveal
add(38.1,'confirmation_001',-10); add(38.55,'open_003',-11); add(38.85,'glass_004',-8,anchor='start'); add(39.0,'switch4',-7)
add(T(6,2)-0.1,'minimize_001',-9); add(T(6,4)-0.1,'back_001',-8); add(T(6,6)-0.05,'error_004',-10); add(T(6,6)+0.3,'scratch_001',-13,anchor='start')
add(T(6,9)-0.1,'bookClose',-9); add(T(6,9)+0.25,'cloth1',-8); add(T(6,12)-0.1,'glass_001',-12,anchor='start')
# 7 water tank
add(T(7,3)-0.1,'switch_003',-9,anchor='start'); add(T(7,5)-0.3,'toggle_001',-11,anchor='start'); add(T(7,7)-0.1,'impactSoft_medium_000',-18,highpass=200); add(T(7,7)+0.45,'drop_003',-9,anchor='start')
for k,n in enumerate(('switch_005','switch_002','metalClick')): add(T(7,8)+k*0.56,n,-9)
add(T(7,11)-0.05,'impactPunch_medium_001',-13,highpass=200); add(T(7,11)+0.45,'impactPlank_medium_000',-18,highpass=200)
add(T(7,14)-0.1,'drop_002',-9); add(T(7,14)+0.55,'switch12',-7)
# 8 square against round
add(54.85,'switch20',-3); add(T(8,3)-0.15,'handleSmallLeather',-8); add(T(8,8)-0.05,'error_006',-11); add(T(8,8)+0.25,'confirmation_003',-13)
add(T(8,13)-0.05,'open_002',-11); add(T(8,15),'rollover2',-12); add(T(8,18)-0.15,'maximize_006',-9); add(T(8,18)+0.25,'confirmation_002',-12)
# 9 like, subscribe, thank you
add(T(9,2)-0.15,'minimize_002',-9); add(T(9,2)+0.25,'mouseclick1',-4); add(T(9,4)-0.1,'drop_004',-9); add(T(9,4)+0.3,'mouserelease1',-4); add(T(9,4)+0.4,'toggle_003',-11)
add(T(9,12)-0.1,'glass_006',-18,anchor='start'); add(T(9,15)-0.1,'select_006',-10)
write(DUR)
