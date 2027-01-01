---
title: "KeenPad V2"
github: "https://github.com/keenwarice/keenpadv2"
description: "KeenPad V2 is a full-sized 75% keyboard running on an orpheus pico. It features 5 configurable macro keys, 2 rotary dials, a 0.91\" OLED screen, hot-swappable keys, and a complete function row. It uses a key matrix similar to my KeenPad V1 macropad (https://github.com/keenwarice/hackpad/tree/main/hackpads/KeenpadV1)."
created_at: "2026-11-30"
total_time: "11h 42m"
---

# November 29, 2026: Designed my layout and made the schematic

I created the layout for my keyboard in keyboard-layout-editor.com, where I included 5 macro keys, and the whole F1-12 function row. I plan to have the macro keys editable/recordable on the fly, if I press something such as Fn + a macro key. I also created a schematic for all 86 keys(and diodes) with the help of copy and paste. I wired them in a matrix similar to my previous macropad, but this time with 7 rows and 13 columns. I included 2 rotary encoders and a 0.91" OLED screen that came with my macropad (but I did not use).

![](https://fabricate.hackclub-assets.com/34b87b0af68ab12a5715195e8eb881578ca1231fcd8dd71cc50891d200dd657d/image-png/Screenshot%202026-11-29%20at%209.52.33%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/9b9606db894dd37b028a4d687475b1029783659bcb58e3f4bf278a6463ab30b5/image-png/Screenshot%202026-11-29%20at%2010.47.59%E2%80%AFPM.png)

**Total time spent: 1h 30m**

# November 30, 2026: Created the PCB layout and placed components inside PCB

Today I created the basic layout for the PCB (and have not yet traced anything). I've placed all of the keys, diodes, the OLED screen, the Pico, and both rotary encoders in spots I thought fit best. The keys were placed according to the layout I made yesterday.

![](https://fabricate.hackclub-assets.com/34b87b0af68ab12a5715195e8eb881578ca1231fcd8dd71cc50891d200dd657d/image-png/Screenshot%202026-11-29%20at%209.52.33%E2%80%AFPM.png)

After a few iterations with the dial, pico, and OLED placement, I settled on what I thought looked the best. I made sure to make the PCB border give me at least 3mm of space on each side. 

![](https://fabricate.hackclub-assets.com/a4db3bd87241abd07fbec8e3fa07ccc9bc23787f6da631d6ce2cf09770cfb7eb/image-png/Screenshot%202026-11-30%20at%206.22.07%E2%80%AFPM.png)

I plan to round the corners on my PCB eventually and add silkscreen art.

After settling on the layout of my PCB, I quickly downloaded and fixed the footprints for the 3D models of each part, and used this to check how everything fit together. (And helped me correct my diode placement, because it collided with the hot-swap slot.)

![](https://fabricate.hackclub-assets.com/716af23caeb23a2b96c14c5c62f3bb313eff18114e201c4732be0ef86cdb6a6e/image-png/Screenshot%202026-11-30%20at%206.24.13%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/381c07f20b30f06d5c64dc8b35c85bab1003e838899fbdba582e7261a624a8f2/image-png/Screenshot%202026-11-30%20at%206.24.21%E2%80%AFPM.png)



Image before I fixed the diodes:
![](https://fabricate.hackclub-assets.com/b535c2147de054426aebd1d1d827187a84be1240ff80d48c496be762faf35134/image-png/Screenshot%202026-11-30%20at%203.44.35%E2%80%AFPM.png)

Image post-fixed diodes:
![](https://fabricate.hackclub-assets.com/734c1f57638ff5641744e9894d007d736f05fe6c37f626a156e4e4051f3d0fc0/image-png/Screenshot%202026-11-30%20at%206.41.01%E2%80%AFPM.png)

**Total time spent: 42m**

# November 30, 2026: Finished routing the PCB and minor changes

Wow, creating this PCB was crazier than I thought. My PCB currently has 21 vias and 184 components. This time, I recorded the process of me routing the PCB: https://lapse.hackclub.com/timelapse/hGOQJLzdjBAl

Before routing the PCB, I added M2 mounting holes so that I could screw the PCB into my case. I cut 6 holes total, close to the corners and the center of the board edges.
![](https://fabricate.hackclub-assets.com/7279e6f551a883dbb86eea008f7ce83e308450a9bbbdac909bf13c5031a9fff5/image-png/Screenshot%202026-11-30%20at%207.17.31%E2%80%AFPM.png)

After doing that, I started routing my PCB. Here is what it looked like when it is finished:
![](https://fabricate.hackclub-assets.com/640e7ec2324b9c893f05121b5579a2a23b7bb1816360cb6603debd192f612ec2/image-png/Screenshot%202026-11-30%20at%2010.11.38%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/7f55700f7bf689a5b7b4e23a229d4fcd574435f5120cb88e99b6491af9032fbc/image-png/Screenshot%202026-11-30%20at%2010.11.31%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/b46c42afd4a57ee1886e6f750c6de3ee049c3c89b06d70cd3a50a2c9a4b64c94/image-png/Screenshot%202026-11-30%20at%2010.11.16%E2%80%AFPM.png)

After ending my lapse recording, I fixed multiple DRC errors, cleaned up the wires around the mounting holes, and fixed a problem with one of my GND wires being too long.
Finally, I created a GND pour on the back layer of my PCB.
![](https://fabricate.hackclub-assets.com/06c31b76cdf58cdd2749d2019bbf35ef2e2cd93c45e82afddfca615ddd3dae0a/image-png/Screenshot%202026-11-30%20at%2010.09.22%E2%80%AFPM.png)

**Total time spent: 3h**

# December 24, 2026: Added keycaps to the 3D models and rounded PCB corners

![](https://fabricate.hackclub-assets.com/94fe71a14db2a8a9ffddb46e0c74512b8e89b24088a5d7a038323cb9fdf6f4ac/image-png/Screenshot%202026-12-24%20at%206.06.01%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/a3c5e239f3345b67cba2564beb5981c2e6798ba3f74afaf49b86a7c9d09ea48c/image-png/Screenshot%202026-12-24%20at%206.06.28%E2%80%AFPM.png)
After finals, I've finally had time to work on this project again. Today, to prepare to create my keyboard case, I've added keycaps to the footprints in KiCad. I also rounded the corners to 3mm in edge.cuts. I've also added a small amount of silkscreen art. I'll eventually add more after making my case.
Credit for the keycaps: https://github.com/hineybush/CherryMX

**Total time spent: 30m**

# December 25, 2026: Created the case in Fusion

Creating the case for my keyboard was fairly difficult, as this was my first time using Fusion. With the help of Google and YouTube tutorials, I was eventually able to get a case out. (This was work from 12/24 - 12/25)

The first thing that I did was to create the borders around the PCB I exported from KiCad. I drew a sketch 5mm off from the PCB, and then extruded it up and down for a total of 9mm.



![](https://fabricate.hackclub-assets.com/a45ee8acfd2969fcaed952be732bbed07f5baf90ec81b673c102b5900229326f/image-png/Screenshot%202026-12-24%20at%209.32.40%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/23308af89a146be1c0a39ceeae6ecf323bdfe25414b406fb64335fdf0b2fcf9c/image-png/Screenshot%202026-12-24%20at%209.45.06%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/4c9308ec1bb29c8c7c60f027651b7fa32ec83b0e32d77292ec76a87006962947/image-png/Screenshot%202026-12-24%20at%209.58.20%E2%80%AFPM.png)

After that, I created the bottom face of the case, extruding the bottom of the PCB into the bottom edge of the case, and extruded screw holes (aka standoffs) to stabilize the PCB.

![](https://fabricate.hackclub-assets.com/492e557bef330a769cd99d3195001784de1124110b179c359df013a262af1624/image-png/image.png)
![](https://fabricate.hackclub-assets.com/20fcf75b216130c94cf51636b99f7589784cfa8688d1137f8e9ea75ac4e65b29/image-png/Screenshot%202026-12-25%20at%201.58.21%E2%80%AFPM.png)
(this screenshot is at the end of the finished case, just showing the screw holes)

After fixing an error where my screw holes were floating because I extruded the wrong distance, I cut out the USB port for the Pico that I will use. This is where I truly learned how to use sketches properly in Fusion, and this was really helpful later in making the case.
![](https://fabricate.hackclub-assets.com/15a1605d17aba30b4191e9f86e4c8aea72c4c300462336c0b09d473a67b7e288/image-png/image.png)
![](https://fabricate.hackclub-assets.com/3d48b221a78cb755670285f31f4e7b8e36d5e80ed98c40d5417ceea4fef130d7/image-png/image.png)
![](https://fabricate.hackclub-assets.com/56a19ca49b73351a7201eece41d0200190da94957afe73c889949715304fe547/image-png/Screenshot%202026-12-24%20at%2010.18.22%E2%80%AFPM.png)
After cutting out the USB hole, I started to make the top cover. I first traced where I wanted holes in the top case so I could reach the keys, the rotary encoders, and the screen.
![](https://fabricate.hackclub-assets.com/3d2b6cd749f91d44e8102c6512d81895fa34fc2bca8f90a63d97b5cd8263217d/image-png/image.png)
![](https://fabricate.hackclub-assets.com/a977331490944dff3acc67d51f491cbd342217d7b206b01a81697907b40c17e6/image-png/image.png)
![](https://fabricate.hackclub-assets.com/089a5bde31f2f7c39706d7bc51d5eabd69142cc3498f2d1ab3ab048457ec8580/image-png/image.png)
After tracing, I extruded the top panel 3mm up.
![](https://fabricate.hackclub-assets.com/67d6ee57ebff5cde598777e2c0827efad32b2409642ed99eb149bb89f69e4a63/image-png/image.png)
Once I extruded the top panel, I realized that the panel was floating and did not contact the bottom part of the case, so I extended the front panel outwards to reach the outer edge of the case, and then added a fillet / rounded the edge with the spacebar to make it look nicer, and hopefully more comfortable to type on.

![](https://fabricate.hackclub-assets.com/5e1c1ab3685898d97dc500d1a596d1be96ed6e00bc068ddcdb4d9f48c0d96e6e/image-png/Screenshot%202026-12-24%20at%2010.42.02%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/e6859154173aa7cbd39f229a8587bc5e514b222ac2646c2efc6a91a354413764/image-png/Screenshot%202026-12-24%20at%2010.52.26%E2%80%AFPM.png)
After that, I finished the final touches. I realised the bottom of the case still had holes carried over from the PCB, and the bottom plate didn't even connect to the walls, so I filled the holes and joined the bottom plate to the wall.
![](https://fabricate.hackclub-assets.com/6095b9c708e18d9704c5d7bfe75a1807da7350bede480dbde344d48a420ad907/image-png/image.png)
![](https://fabricate.hackclub-assets.com/9a5967b3c4cf58b4f77dcafc476e0b90c21d247826352e4540fbd4a60760f277/image-png/Screenshot%202026-12-25%20at%202.13.55%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/5a20477002a15daa1f312148bff0aff18d44c39ca42c14decfdc4c85f448c425/image-png/Screenshot%202026-12-25%20at%202.15.21%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/599954bc730dda717e1db8346858a0065565d427b3ac5126fdb719cbf0110326/image-png/Screenshot%202026-12-25%20at%202.15.38%E2%80%AFPM.png)
Finally, I added the rotary encoder caps, and I was done!
![](https://fabricate.hackclub-assets.com/b99ecca9da108620db11ec63afe8b0119cf488be114f12872074e47c11aa87b0/image-png/Screenshot%202026-12-25%20at%201.35.45%E2%80%AFPM.png)

**Total time spent: 4h 30m**

# December 29, 2026: wrote the firmware with KMK

Today, I wrote the firmware for my keyboard using KMK in Python.
I relied on the really helpful docs (all pages I used linked below) for functions i did not already know how to use. I've also linked a Lapse recording of my coding session (https://lapse.hackclub.com/timelapse/V1FyIiRdDIRv).
![](https://fabricate.hackclub-assets.com/0b30792cac022f773df11f23ea5fb79c1ffd2dc9adee99b3e2a686433e436494/image-png/Screenshot%202026-12-29%20at%202.58.07%E2%80%AFPM.png) 
Right now, the firmware supports all of my keys, with 1 extra layer (the FN key). It changes the behavior of the rotary encoders. I wrote 7 rows and 13 columns, according to my schematic and the keyboard layout.
![](https://fabricate.hackclub-assets.com/b4cfe1e8661ec9e3b391301be92db84e24c0f189b1e82643319fc3a59ecd4e06/image-png/Screenshot%202026-12-29%20at%203.02.45%E2%80%AFPM.png)
![](https://fabricate.hackclub-assets.com/34b87b0af68ab12a5715195e8eb881578ca1231fcd8dd71cc50891d200dd657d/image-png/Screenshot%202026-11-29%20at%209.52.33%E2%80%AFPM.png)
Currently, my rotary encoders support scrolling, volume control, media track controls, and page zooming. All of my macro keys are currently set as F13-F17. I'll build on top of this once I get the physical keyboard.
Lastly, I set up the OLED display to show the name of my keyboard (KeenPadV2), and show the caps lock status.
Here are the docs that I've referenced while making the firmware:
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/keycodes.md
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/media_keys.md
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/mouse_keys.md
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/lock_status.md
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/Display.md
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/layers.md
https://github.com/KMKfw/kmk_firmware/blob/main/docs/en/encoder.md

(additionally, yesterday i spent around 2 hours working on the bill of materials, but i will not journal that.)

**Total time spent: 1h 30m**
