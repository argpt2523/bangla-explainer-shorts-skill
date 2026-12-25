from scenes import T, SCENES, DUR
from sfxlib import add, write

# camera moves between scenes
for (a,_,tr),n in zip(SCENES[1:],['move-zoom-in','swipe-medium-soft','swipe-slow-firm','whoosh-medium-soft','move-zoom-out','swipe-medium-firm','whoosh-slow-medium','reverse-whoosh-medium-soft']):
    add(a+0.18,n,-10)
# 1 hook: cabin, window turns square, cracks
add(0.0,'whoosh-slow-soft',-12,anchor='start'); add(T(1,3),'pop-small-in',-9); add(T(1,5)-0.1,'transform-stretch',-9,anchor='start'); add(T(1,6)+0.05,'click-snap-medium',-6); add(T(1,6)+0.3,'foley-glass-touch',-12)
add(T(1,7)-0.05,'pop-medium-in',-8); add(T(1,9),'click-tap-medium',-7)
# 2 1954 and the Comet
add(4.85,'data-countup-short',-10,anchor='start',fit_dur=1.0); add(5.9,'mechanical-latch-light',-8); add(T(2,3)-0.1,'whoosh-fast-soft',-10); add(T(2,5),'pop-large-in',-9); add(T(2,7)-0.05,'sting-airy-short',-15,anchor='start')
add(T(2,8)-0.05,'foley-paper-slide',-16); add(T(2,8)+0.28,'foley-card-touch',-7); add(T(2,11)-0.1,'transform-deflate',-9,anchor='start'); add(T(2,11),'impact-medium-soft',-14,highpass=240); add(T(2,12)+0.1,'faller-1s-soft',-13,anchor='start',fit_dur=0.9)
add(T(2,13)-0.15,'tone-ding-low',-13,anchor='start'); add(T(2,15)-0.1,'data-number-land',-12)
# 3 balloon
add(T(3,3)-0.1,'transform-fill',-10,anchor='start'); add(T(3,8)-0.1,'riser-2s-soft',-15,anchor='start',fit_dur=1.5); add(T(3,12),'pop-large-bubble',-9); add(T(3,15)-0.1,'transform-inflate',-18,anchor='start'); add(T(3,16)-0.05,'faller-2s-soft',-14,anchor='start',fit_dur=1.0); add(T(3,17),'transform-shrink',-10,anchor='start')
# 4 stress and chips
add(T(4,0)+0.15,'data-progress-short',-11,anchor='start',fit_dur=1.0); add(T(4,3)-0.1,'digital-blip-subtle',-9); add(T(4,5),'tone-ding-mid',-12)
add(T(4,6)-0.1,'foley-plastic-touch',-7); add(T(4,7)+0.1,'foley-plastic-slide',-7); add(T(4,9)-0.05,'click-tap-firm',-7); add(T(4,12)-0.1,'foley-paper-slide',-4,anchor='start'); add(T(4,12)+0.12,'zip-out-medium',-7,anchor='start'); add(T(4,14),'foley-paper-touch',-6)
# 5 quiz
add(T(5,0),'sting-playful-short',-15,anchor='start'); add(T(5,2)-0.1,'foley-wood-slide',-4); add(T(5,6)-0.1,'click-button-medium',-6); add(T(5,9)-0.15,'click-button-firm',-6)
for k,n in zip((13,14,15),('tone-step-1','tone-step-3','tone-step-5')): add(T(5,k)+0.1,n,-11)
add(T(5,13),'time-clock-fast',-14,anchor='start',fit_dur=2.4)
# 6 reveal
add(38.1,'notification-success-clear',-10); add(38.55,'move-zoom-in',-11); add(38.85,'foley-glass-slide',-8,anchor='start'); add(39.0,'click-snap-firm',-7)
add(T(6,2)-0.1,'pop-medium-out',-9); add(T(6,4)-0.1,'pop-small-bubble',-8); add(T(6,6)-0.05,'notification-error-soft',-10); add(T(6,6)+0.3,'writing-marker-draw',-13,anchor='start',fit_dur=0.6)
add(T(6,9)-0.1,'foley-card-touch',-7); add(T(6,9)+0.25,'foley-fabric-slide',-8); add(T(6,12)-0.1,'shimmer-short-soft',-12,anchor='start')
# 7 water tank
add(T(7,3)-0.1,'mechanical-slider-light',-9,anchor='start'); add(T(7,5)-0.3,'transform-fill',-11,anchor='start'); add(T(7,7)-0.1,'props-splash',-9); add(T(7,7)+0.45,'props-drip',-9,anchor='start')
for k in range(3): add(T(7,8)+k*0.56,'mechanical-switch-heavy' if k%2==0 else 'mechanical-switch-light',-9)
add(T(7,11)-0.05,'impact-medium-hard',-8,highpass=180); add(T(7,11)+0.15,'bass-rumble-short',-19,anchor='start',highpass=280); add(T(7,11)+0.45,'props-splash',-12)
add(T(7,14)-0.1,'pop-medium-bubble',-9); add(T(7,14)+0.55,'click-latch-medium',-7)
# 8 square against round
add(54.85,'foley-plastic-slide',-3); add(T(8,3)-0.15,'swish-soft',-8); add(T(8,8)-0.05,'notification-failure-pluck',-11); add(T(8,8)+0.25,'notification-success-soft',-13)
add(T(8,13)-0.05,'whoosh-fast-medium',-11); add(T(8,15),'whoosh-medium-soft',-12); add(T(8,18)-0.15,'pop-large-in',-9); add(T(8,18)+0.25,'notification-success-bubble',-12)
# 9 like, subscribe, thank you
add(T(9,2)-0.15,'pop-small-out',-9); add(T(9,2)+0.25,'click-mouse-soft',-4); add(T(9,4)-0.1,'pop-small-in',-9); add(T(9,4)+0.3,'click-mouse-medium',-4); add(T(9,4)+0.4,'notification-success-ding-ding',-11)
add(T(9,12)-0.1,'shimmer-medium-soft',-18,anchor='start',fit_dur=1.0); add(T(9,15)-0.1,'notification-success-chime',-10)
write(DUR)
